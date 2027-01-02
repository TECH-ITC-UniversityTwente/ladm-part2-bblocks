"""Mapping between the block JSON of the LADM Part 2 building blocks and the tables of a file geodatabase.

One mapping for every agency: each agency's geodatabase has the same tables and uses the ones it needs, as in
the PostGIS example. A geodatabase has no arrays and no nested records, so:

- nested records (Oid, Fraction, amounts) become several fields: rID -> rid_ns, rid_local;
- lists become related tables, one row per item with its position, keyed by the version URI of the parent row
  ({object URI}/v/{version}); in ArcGIS these are one-to-many relationship classes;
- code values stay concept URIs, with a coded-value domain per code list for the labels. A field can carry one
  domain only, so the RRR table has right_type, restriction_type and responsibility_type; in ArcGIS, subtypes
  on feature_type would be the native alternative (GDAL cannot create subtypes);
- times are stored in UTC (geodatabase date fields carry no time zone) and written back with 'Z'.

Each feature type lists its fields as (JSON path, column, kind, code list); kind is str, int, real, bool or date.
"""

VERSIONED = [
    ("beginLifespanVersion", "begin_lifespan", "date", None),
    ("endLifespanVersion", "end_lifespan", "date", None),
    ("beginEvent", "begin_event", "str", None),
    ("endEvent", "end_event", "str", None),
]
DERIVED = ("derivedFrom", "derived_from", [(None, "ref", "str", None)])


def oid(key, prefix):
    return [(f"{key}.namespace", f"{prefix}_ns", "str", None), (f"{key}.localId", f"{prefix}_local", "str", None)]


# table name -> geometry (True for the spatial unit feature class)
TABLES = {"party": False, "baunit": False, "rrr": False, "admin_source": False, "spatial_source": False,
          "spatial_unit": True}

PARTY = {
    "table": "party",
    "fields": oid("pID", "pid") + [
        ("type", "party_type", "str", "LA_PartyType"),
        ("name", "name", "str", None),
    ] + VERSIONED,
    "lists": [
        ("extPID", "ext_pid", [("namespace", "namespace", "str", None), ("localId", "local_id", "str", None)]),
        ("role", "role", [(None, "role", "str", "LA_PartyRoleType")]),
        ("unit", "unit", [(None, "unit", "str", None)]),
    ],
}
GROUP_PARTY = {
    "table": "party",
    "fields": PARTY["fields"] + oid("groupID", "group_id") + [("groupType", "group_type", "str", "LA_GroupPartyType")],
    "lists": PARTY["lists"] + [
        ("parties", "member", [("party", "party", "str", None), ("share.numerator", "share_num", "int", None),
                               ("share.denominator", "share_den", "int", None)]),
    ],
}
BAUNIT = {
    "table": "baunit",
    "fields": oid("uID", "uid") + [
        ("name", "name", "str", None),
        ("type", "baunit_type", "str", "LA_BAUnitType"),
    ] + VERSIONED,
    "lists": [("su", "su", [(None, "su", "str", None)]),
              ("rrr", "rrr", [(None, "rrr", "str", None)]),
              DERIVED],
}
RRR_COMMON = oid("rID", "rid") + [
    ("description", "description", "str", None),
    ("share.numerator", "share_num", "int", None),
    ("share.denominator", "share_den", "int", None),
    ("shareCheck", "share_check", "bool", None),
    ("timeSpec", "time_spec", "str", None),
    ("party", "party", "str", None),
    ("unit", "unit", "str", None),
] + VERSIONED
RRR_LISTS = [("source", "source", [(None, "source", "str", None)]), DERIVED]
RIGHT = {"table": "rrr", "fields": RRR_COMMON + [("type", "right_type", "str", "LA_RightType")], "lists": RRR_LISTS}
RESTRICTION = {"table": "rrr", "lists": RRR_LISTS, "fields": RRR_COMMON + [
    ("type", "restriction_type", "str", "LA_RestrictionType"),
    ("partyRequired", "party_required", "bool", None)]}
MORTGAGE = {"table": "rrr", "fields": RESTRICTION["fields"] + [
    ("amount.value", "amount_value", "real", None),
    ("amount.currency", "amount_currency", "str", None),
    ("interestRate", "interest_rate", "real", None),
    ("ranking", "ranking", "int", None),
    ("mortgageType", "mortgage_type", "str", "LA_MortgageType")],
    "lists": RRR_LISTS + [("right", "right", [(None, "right", "str", None)])]}
RESPONSIBILITY = {"table": "rrr", "fields": RRR_COMMON + [("type", "responsibility_type", "str", "LA_ResponsibilityType")],
                  "lists": RRR_LISTS}
SOURCE_COMMON = oid("sID", "sid") + [
    ("availabilityStatus", "availability_status", "str", "LA_AvailabilityStatusType"),
    ("submission", "submission", "date", None),
    ("acceptance", "acceptance", "date", None),
    ("recordation", "recordation", "date", None),
    ("lifeSpanStamp", "life_span_stamp", "date", None),
    ("maintype", "maintype", "str", None),
    ("extArchiveID", "ext_archive_id", "str", None),
]
ADMIN_SOURCE = {"table": "admin_source", "fields": SOURCE_COMMON + [
    ("type", "source_type", "str", "LA_AdministrativeSourceType"),
    ("text", "text_uri", "str", None),
    ("rootOfTitle", "root_of_title", "bool", None)],
    "lists": [("conveyancer", "conveyancer", [(None, "conveyancer", "str", None)])]}
SPATIAL_SOURCE = {"table": "spatial_source", "fields": SOURCE_COMMON + [
    ("type", "source_type", "str", "LA_SpatialSourceType")], "lists": []}
SU_COMMON = oid("suID", "suid") + [
    ("label", "label", "str", None),
    ("dimension", "dimension", "str", "LA_DimensionType"),
    ("surfaceRelation", "surface_relation", "str", "LA_SurfaceRelationType"),
    ("level", "level", "str", None),
] + VERSIONED
SU_LISTS = [("area", "area", [("areaSize", "area_size", "real", None), ("type", "area_type", "str", "LA_AreaType")]),
            ("extAddressID", "ext_address", [(None, "address", "str", None)]),
            DERIVED]
SPATIAL_UNIT = {"table": "spatial_unit", "fields": SU_COMMON, "lists": SU_LISTS}
PARCEL = {"table": "spatial_unit", "fields": SU_COMMON,
          "lists": SU_LISTS + [("type", "use_type", [(None, "use_type", "str", "LA_ParcelUseType")])]}
BUILDING_UNIT = {"table": "spatial_unit", "lists": SU_LISTS, "fields": SU_COMMON + [
    ("type", "bu_type", "str", "LA_BuildingUnitType"),
    ("extPhysicalBuildingUnitID", "ext_physical_bu", "str", None)]}

FEATURE_TYPES = {
    "LA_Party": PARTY, "LA_GroupParty": GROUP_PARTY, "LA_BAUnit": BAUNIT,
    "LA_Right": RIGHT, "LA_Restriction": RESTRICTION, "LA_Mortgage": MORTGAGE, "LA_Responsibility": RESPONSIBILITY,
    "LA_AdministrativeSource": ADMIN_SOURCE, "LA_SpatialSource": SPATIAL_SOURCE,
    "LA_SpatialUnit": SPATIAL_UNIT, "LA_LegalSpaceParcel": PARCEL, "LA_LegalSpaceBuildingUnit": BUILDING_UNIT,
}
VERSIONED_TABLES = {"party", "baunit", "rrr", "spatial_unit"}   # sources are not versioned objects
KEY_FIELDS = [("object_uri", "str"), ("version", "int"), ("version_uri", "str"), ("feature_type", "str")]


def table_fields(table):
    """All fields of a table: the union of the fields of the feature types stored in it."""
    out, seen = list(KEY_FIELDS), {k for k, _ in KEY_FIELDS}
    if TABLES[table]:
        out.append(("coord_ref_sys", "str")), seen.add("coord_ref_sys")
    for spec in FEATURE_TYPES.values():
        if spec["table"] != table:
            continue
        for _, col, kind, _ in spec["fields"]:
            if col not in seen:
                out.append((col, kind)), seen.add(col)
    return out


def child_tables():
    """Related tables: name -> (parent table, fields). Keyed by the parent's version URI and a position."""
    out = {}
    for spec in FEATURE_TYPES.values():
        for _, name, cols in spec["lists"]:
            t = f"{spec['table']}_{name}"
            fields = out.get(t, (spec["table"], [("parent", "str"), ("position", "int")]))[1]
            for _, col, kind, _ in cols:
                if col not in [c for c, _ in fields]:
                    fields.append((col, kind))
            out[t] = (spec["table"], fields)
    return out


def domains_of_fields():
    """(table, column) -> code list name, for coded-value domains."""
    out = {}
    for spec in FEATURE_TYPES.values():
        for _, col, _, cl in spec["fields"]:
            if cl:
                out[(spec["table"], col)] = cl
        for _, name, cols in spec["lists"]:
            for _, col, _, cl in cols:
                if cl:
                    out[(f"{spec['table']}_{name}", col)] = cl
    return out


# ------------------------------------------------------------------ JSON <-> rows
def _get(obj, path):
    for k in path.split("."):
        if not isinstance(obj, dict) or k not in obj:
            return None
        obj = obj[k]
    return obj


def _put(obj, path, value):
    keys = path.split(".")
    for k in keys[:-1]:
        obj = obj.setdefault(k, {})
    obj[keys[-1]] = value


def to_rows(feature, version):
    """A block feature -> (table, row, geometry, {child table: [rows]})."""
    ft = feature["featureType"]
    spec = FEATURE_TYPES[ft]
    props = feature.get("properties") or {}
    vuri = f"{feature['id']}/v/{version}"
    row = {"object_uri": feature["id"], "version": version, "version_uri": vuri, "feature_type": ft}
    for path, col, kind, _ in spec["fields"]:
        v = _get(props, path)
        if v is not None:
            row[col] = v
    geom = None
    if TABLES[spec["table"]]:
        row["coord_ref_sys"] = feature.get("coordRefSys")
        geom = feature.get("place")
    children = {}
    for path, name, cols in spec["lists"]:
        items = _get(props, path)
        if items is None:
            continue
        rows = []
        for i, item in enumerate(items):
            r = {"parent": vuri, "position": i}
            for sub, col, kind, _ in cols:
                v = item if sub is None else _get(item, sub)
                if v is not None:
                    r[col] = v
            rows.append(r)
        children[f"{spec['table']}_{name}"] = rows
    return spec["table"], row, geom, children


def from_rows(row, geom, children):
    """Rows of one object version -> the block feature. Fields without a value are left out, as in the blocks."""
    ft = row["feature_type"]
    spec = FEATURE_TYPES[ft]
    props = {}
    for path, col, kind, _ in spec["fields"]:
        v = row.get(col)
        if v is not None:
            _put(props, path, convert(v, kind))
    for path, name, cols in spec["lists"]:
        rows = sorted(children.get(f"{spec['table']}_{name}", []), key=lambda r: r["position"])
        if not rows:
            continue
        items = []
        for r in rows:
            if cols[0][0] is None:
                items.append(convert(r[cols[0][1]], cols[0][2]))
            else:
                item = {}
                for sub, col, kind, _ in cols:
                    if r.get(col) is not None:
                        _put(item, sub, convert(r[col], kind))
                items.append(item)
        _put(props, path, items)
    f = {"type": "Feature", "featureType": ft, "id": row["object_uri"]}
    if spec["table"] in VERSIONED_TABLES:
        f["versionId"] = row["version_uri"]
    if TABLES[spec["table"]]:
        if row.get("coord_ref_sys"):
            f["coordRefSys"] = row["coord_ref_sys"]
        f["geometry"], f["place"] = None, geom
    else:
        f["geometry"], f["place"] = None, None
    f["time"] = None
    f["properties"] = props
    return f


def convert(v, kind):
    if kind == "bool":
        return bool(v)
    if kind == "int":
        return int(v)
    if kind == "real":
        v = float(v)
        return int(v) if v.is_integer() else v       # JSON has one number type; 250000.0 is written 250000
    return v                                          # str; dates are formatted by the store


REF_FIELDS = ("party", "unit", "beginEvent", "endEvent")                                   # single references
REF_LISTS = ("source", "conveyancer", "unit", "su", "rrr", "right", "derivedFrom")         # lists of references


def references(feature):
    """The URIs a feature refers to, the same ones the PostGIS example checks in its dangling_reference view."""
    props = feature.get("properties") or {}
    refs = [v for k, v in props.items() if k in REF_FIELDS and isinstance(v, str)]
    refs += [x for k, v in props.items() if k in REF_LISTS and isinstance(v, list) for x in v if isinstance(x, str)]
    return refs
