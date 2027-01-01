"""Storage for the file geodatabase example: one geodatabase per agency.

GdalStore writes a real file geodatabase (.gdb) with GDAL's OpenFileGDB driver (GDAL 3.6 or later; no ArcGIS
needed), with coded-value domains for the code lists and, where GDAL supports it, relationship classes for the
related tables.

StandInStore keeps the same tables in SQLite and imitates what a file geodatabase does to the data, so that the
mapping and the export can be tested without GDAL: dates are stored as days since 1899-12-30 without a time zone,
and polygons come back as multipolygons with the exterior ring clockwise (ESRI's order) and coordinates on a
0.1 mm grid. It is a stand-in for development only; the real test uses GdalStore.

Both return rows as dictionaries with dates as ISO 8601 strings in UTC and geometry as GeoJSON.
"""
import datetime as dt, json, math, sqlite3

EPOCH = dt.datetime(1899, 12, 30)       # day 0 of geodatabase date fields
XY_RESOLUTION = 0.0001                  # metres; the default grid of a projected file geodatabase


def parse_time(s):
    """'2027-03-15T10:00:00Z' -> naive datetime in UTC."""
    t = dt.datetime.fromisoformat(s.replace("Z", "+00:00"))
    return t.astimezone(dt.timezone.utc).replace(tzinfo=None) if t.tzinfo else t


def format_time(t):
    """Naive UTC datetime -> '2027-03-15T10:00:00Z', to the millisecond where there is one."""
    t = t + dt.timedelta(microseconds=500)
    t = t.replace(microsecond=(t.microsecond // 1000) * 1000)
    s = t.strftime("%Y-%m-%dT%H:%M:%S")
    return s + (f".{t.microsecond // 1000:03d}" if t.microsecond else "") + "Z"


class Store:
    """Interface: create tables, insert rows, update one row by version URI, read all rows."""
    def __init__(self):
        self.kinds = {}                                  # table -> {column: kind}

    def create_table(self, name, fields, geometry=False, domains=None):
        raise NotImplementedError

    def insert(self, table, row, geometry=None):
        raise NotImplementedError

    def update(self, table, version_uri, changes):
        raise NotImplementedError

    def rows(self, table):
        """-> list of (row, geometry as GeoJSON or None)."""
        raise NotImplementedError

    def add_domains(self, codelists):
        pass

    def relate(self, parent, child):
        return False

    def commit(self):
        """End of a transaction: write everything to disk before anything is read back."""
        pass

    def close(self):
        pass


# ---------------------------------------------------------------------------------------------- GDAL
class GdalStore(Store):
    name = "file geodatabase (GDAL OpenFileGDB)"

    def __init__(self, path):
        super().__init__()
        from osgeo import gdal, ogr, osr
        for m in (gdal, ogr, osr):
            m.UseExceptions()
        self.gdal, self.ogr, self.osr = gdal, ogr, osr
        drv = gdal.GetDriverByName("OpenFileGDB")
        if drv is None or drv.GetMetadataItem("DCAP_CREATE") != "YES":
            raise SystemExit(f"GDAL {gdal.__version__} cannot write file geodatabases (GDAL 3.6 or later needed)")
        self.path = str(path)
        self.ds = drv.Create(self.path, 0, 0, 0, gdal.GDT_Unknown)
        self.names = {}                                  # (table, column) -> field name as written
        self.domain_names = set()
        self.version = gdal.__version__

    def add_domains(self, codelists):
        for name, values in codelists.items():
            dom = self.ogr.CreateCodedFieldDomain(name, f"{name} (concept URI -> English label)",
                                                  self.ogr.OFTString, self.ogr.OFSTNone, values)
            if self.ds.AddFieldDomain(dom):
                self.domain_names.add(name)

    def create_table(self, name, fields, geometry=False, domains=None):
        ogr = self.ogr
        srs = None
        if geometry:
            srs = self.osr.SpatialReference()
            srs.ImportFromEPSG(25832)
        lyr = self.ds.CreateLayer(name, srs, ogr.wkbPolygon if geometry else ogr.wkbNone)
        types = {"str": ogr.OFTString, "int": ogr.OFTInteger, "real": ogr.OFTReal, "bool": ogr.OFTInteger,
                 "date": ogr.OFTDateTime}
        for col, kind in fields:
            fd = ogr.FieldDefn(col, types[kind])
            if kind == "str":
                fd.SetWidth(255)
            if kind == "bool":
                fd.SetSubType(ogr.OFSTInt16)             # geodatabases have no boolean field: 0 or 1
            dom = (domains or {}).get(col)
            if dom in self.domain_names:
                fd.SetDomainName(dom)
            lyr.CreateField(fd)
            defn = lyr.GetLayerDefn()
            self.names[(name, col)] = defn.GetFieldDefn(defn.GetFieldCount() - 1).GetName()  # after any laundering
        self.kinds[name] = dict(fields)

    def _layer(self, table):
        return self.ds.GetLayerByName(table)

    def _set(self, feat, table, col, value):
        kind = self.kinds[table][col]
        idx = feat.GetFieldIndex(self.names[(table, col)])
        if value is None:
            feat.SetFieldNull(idx)
        elif kind == "date":
            t = parse_time(value)
            feat.SetField(idx, t.year, t.month, t.day, t.hour, t.minute, t.second + t.microsecond / 1e6, 100)
        elif kind == "bool":
            feat.SetField(idx, 1 if value else 0)
        else:
            feat.SetField(idx, value)

    def insert(self, table, row, geometry=None):
        lyr = self._layer(table)
        feat = self.ogr.Feature(lyr.GetLayerDefn())
        for col, v in row.items():
            self._set(feat, table, col, v)
        if geometry is not None:
            feat.SetGeometry(self.ogr.CreateGeometryFromJson(json.dumps(geometry)))
        lyr.CreateFeature(feat)

    def update(self, table, version_uri, changes):
        lyr = self._layer(table)
        lyr.SetAttributeFilter(f"{self.names[(table, 'version_uri')]} = '{version_uri.replace(chr(39), chr(39) * 2)}'")
        feats = list(lyr)
        lyr.SetAttributeFilter(None)
        if len(feats) != 1:
            raise RuntimeError(f"{table}: {len(feats)} rows for {version_uri}")
        feat = feats[0]
        for col, v in changes.items():
            self._set(feat, table, col, v)
        lyr.SetFeature(feat)

    def rows(self, table):
        lyr = self._layer(table)
        lyr.ResetReading()
        out = []
        for feat in lyr:
            row = {}
            for col, kind in self.kinds[table].items():
                idx = feat.GetFieldIndex(self.names[(table, col)])
                if not feat.IsFieldSetAndNotNull(idx):
                    continue
                if kind == "date":
                    y, mo, d, h, mi, s, _tz = feat.GetFieldAsDateTime(idx)
                    row[col] = format_time(dt.datetime(y, mo, d, h, mi) + dt.timedelta(seconds=s))
                elif kind in ("int", "bool"):
                    row[col] = feat.GetFieldAsInteger(idx)
                elif kind == "real":
                    row[col] = feat.GetFieldAsDouble(idx)
                else:
                    row[col] = feat.GetFieldAsString(idx)
            g = feat.GetGeometryRef()
            out.append((row, json.loads(g.ExportToJson()) if g is not None else None))
        return out

    def relate(self, parent, child):
        """A composite one-to-many relationship class, parent.version_uri -> child.parent (GDAL 3.6+)."""
        gdal = self.gdal
        if not hasattr(gdal, "Relationship"):
            return False
        try:
            rel = gdal.Relationship(f"{child}_rel", parent, child, gdal.GRC_ONE_TO_MANY)
            rel.SetLeftTableFields([self.names[(parent, "version_uri")]])
            rel.SetRightTableFields([self.names[(child, "parent")]])
            rel.SetType(gdal.GRT_COMPOSITE)
            rel.SetForwardPathLabel(child)
            rel.SetBackwardPathLabel(parent)
            return bool(self.ds.AddRelationship(rel))
        except Exception:
            return False

    def commit(self):
        """Close and reopen the geodatabase, as a system commits a transaction."""
        self.ds.FlushCache()
        self.ds = None
        self.ds = self.gdal.OpenEx(self.path, self.gdal.OF_VECTOR | self.gdal.OF_UPDATE)

    def close(self):
        self.ds.FlushCache()
        self.ds = None


# ---------------------------------------------------------------------------------------------- stand-in
class StandInStore(Store):
    name = "stand-in (SQLite imitating a file geodatabase)"

    def __init__(self, path=":memory:"):
        super().__init__()
        self.db = sqlite3.connect(str(path))
        self.geom = {}
        self.version = "none"

    def create_table(self, name, fields, geometry=False, domains=None):
        cols = ", ".join(f'"{c}"' for c, _ in fields) + (', "shape"' if geometry else "")
        self.db.execute(f'CREATE TABLE "{name}" (objectid INTEGER PRIMARY KEY, {cols})')
        self.kinds[name] = dict(fields)
        self.geom[name] = geometry

    def _in(self, table, col, v):
        kind = self.kinds[table][col]
        if v is None:
            return None
        if kind == "date":                               # days since 1899-12-30, no time zone
            return (parse_time(v) - EPOCH).total_seconds() / 86400.0
        if kind == "bool":
            return 1 if v else 0
        return v

    @staticmethod
    def _esri(geom):
        """What a geodatabase gives back: a multipolygon, exterior clockwise, coordinates on the XY grid."""
        def snap(c):
            return [round(round(x / XY_RESOLUTION) * XY_RESOLUTION + 1e-9 * (i == 0), 10) for i, x in enumerate(c)]
        def cw(ring, outer):
            a = sum(ring[i][0] * ring[i + 1][1] - ring[i + 1][0] * ring[i][1] for i in range(len(ring) - 1))
            return list(reversed(ring)) if (a > 0) == outer else ring
        polys = [geom["coordinates"]] if geom["type"] == "Polygon" else geom["coordinates"]
        return {"type": "MultiPolygon",
                "coordinates": [[cw([snap(c) for c in r], i == 0) for i, r in enumerate(p)] for p in polys]}

    def insert(self, table, row, geometry=None):
        cols = list(row)
        vals = [self._in(table, c, row[c]) for c in cols]
        if self.geom[table]:
            cols.append("shape")
            vals.append(json.dumps(self._esri(geometry)) if geometry else None)
        self.db.execute(f'INSERT INTO "{table}" ({", ".join(chr(34) + c + chr(34) for c in cols)}) '
                        f'VALUES ({", ".join("?" * len(vals))})', vals)

    def update(self, table, version_uri, changes):
        sets = ", ".join(f'"{c}" = ?' for c in changes)
        n = self.db.execute(f'UPDATE "{table}" SET {sets} WHERE version_uri = ?',
                            [self._in(table, c, v) for c, v in changes.items()] + [version_uri]).rowcount
        if n != 1:
            raise RuntimeError(f"{table}: {n} rows for {version_uri}")

    def rows(self, table):
        cols = list(self.kinds[table]) + (["shape"] if self.geom[table] else [])
        out = []
        for rec in self.db.execute(f'SELECT {", ".join(chr(34) + c + chr(34) for c in cols)} FROM "{table}"'):
            row = {}
            for c, v in zip(cols, rec):
                if v is None or c == "shape":
                    continue
                kind = self.kinds[table][c]
                if kind == "date":
                    v = format_time(EPOCH + dt.timedelta(days=v))
                row[c] = v
            geom = json.loads(rec[-1]) if self.geom[table] and rec[-1] else None
            out.append((row, geom))
        return out

    def commit(self):
        self.db.commit()
