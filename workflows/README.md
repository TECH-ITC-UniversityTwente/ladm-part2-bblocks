# Workflows

How the six events of the Tellaria scenario run through the agencies, and which LADM data each step produces.
**Informative**: an example for LADM Part 6, not part of ISO 19152.

Each event is a BPMN 2.0 collaboration in `bpmn/`, with one pool per agency or professional. Documents travel as
messages between pools; after recording, every agency publishes a **change set** (the versions it started or ended)
and a **change event** (CloudEvents 1.0) that tells subscribers to read the new versions from it. Every task that
records data names, in its documentation, the objects it creates or ends and the source that records it. The
models are generated from the same scenario data as `scenario/tellaria`, so they match the datasets exactly.

The `.bpmn` files open in BPMN tools such as [bpmn.io](https://demo.bpmn.io) or Camunda Modeler. The diagrams
below are simplified views that GitHub displays directly: solid arrows are the flow within an organisation,
dashed arrows are messages between organisations.

| Event | Date | Organisations | Model |
| --- | --- | --- | --- |
| E1 Transfer of A-101 | 15 March 2027 | Notary (P-12), Registry | [bpmn/E1-transfer.bpmn](bpmn/E1-transfer.bpmn) |
| E2 Mortgage on A-101 | 15 March 2027 | Notary (P-12), Registry | [bpmn/E2-mortgage.bpmn](bpmn/E2-mortgage.bpmn) |
| E3 Subdivision of A-104 | 10 May to 1 July 2027 | Owner: Harbor Developments (P-06), Municipality, Licensed surveyor (P-13), Cadastre, Notary (P-12), Registry | [bpmn/E3-subdivision.bpmn](bpmn/E3-subdivision.bpmn) |
| E4 Discharge of the Okafor mortgage | 1 September 2027 | Notary (P-12), Registry | [bpmn/E4-discharge.bpmn](bpmn/E4-discharge.bpmn) |
| E5 Heritage zone | 1 November 2027 | Municipality | [bpmn/E5-heritage-zone.bpmn](bpmn/E5-heritage-zone.bpmn) |
| E6 Boundary correction of the garden of 7 Mill Lane | 6 to 8 December 2027 | Owner: Lena Novak (P-07), Licensed surveyor (P-13), Cadastre, Registry | [bpmn/E6-boundary-correction.bpmn](bpmn/E6-boundary-correction.bpmn) |

## E1 Transfer of A-101

```mermaid
flowchart LR
    subgraph notary["Notary (P-12)"]
        n_start(("Sale agreed"))
        n_deed["Draw up deed of sale D-2027-0101"]
        n_submit[/"Submit deed to the Registry"/]
        n_end((("Deed submitted")))
    end
    subgraph registry["Registry"]
        r_start(("Deed received"))
        r_check["Check deed"]
        r_gw{"Acceptable?"}
        r_return[/"Return deed to the notary"/]
        r_rejected((("Deed returned")))
        r_record["Record D-2027-0101; end R-0001; create P-14, R-0012"]
        r_publish[/"Publish change set and change event"/]
        r_end((("Transfer registered")))
    end
    subgraph others["Cadastre and Municipality"]
        others_box["Cadastre and Municipality"]
    end
    n_start --> n_deed
    n_deed --> n_submit
    n_submit --> n_end
    r_start --> r_check
    r_check --> r_gw
    r_gw -->|yes| r_record
    r_gw -->|no| r_return
    r_return --> r_rejected
    r_record --> r_publish
    r_publish --> r_end
    n_submit -. deed .-> r_start
    r_return -. returned deed .-> notary
    r_publish -. change event .-> others_box
```

| Recording step | LADM data |
| --- | --- |
| Record D-2027-0101; end R-0001; create P-14, R-0012 | Records source D-2027-0101 (acceptance and recordation dates). Ends the current versions of R-0001 (endLifespanVersion, endEvent = D-2027-0101). Creates P-14, R-0012 (beginLifespanVersion, beginEvent = D-2027-0101). Data: scenario/tellaria/events/E1/registry.json |

## E2 Mortgage on A-101

```mermaid
flowchart LR
    subgraph notary["Notary (P-12)"]
        n_start(("Loan agreed"))
        n_deed["Draw up mortgage deed M-2027-0102"]
        n_submit[/"Submit deed to the Registry"/]
        n_end((("Deed submitted")))
    end
    subgraph registry["Registry"]
        r_start(("Deed received"))
        r_check["Check deed"]
        r_gw{"Acceptable?"}
        r_return[/"Return deed to the notary"/]
        r_rejected((("Deed returned")))
        r_record["Record M-2027-0102; create R-0013"]
        r_publish[/"Publish change set and change event"/]
        r_end((("Mortgage registered")))
    end
    subgraph others["Cadastre and Municipality"]
        others_box["Cadastre and Municipality"]
    end
    n_start --> n_deed
    n_deed --> n_submit
    n_submit --> n_end
    r_start --> r_check
    r_check --> r_gw
    r_gw -->|yes| r_record
    r_gw -->|no| r_return
    r_return --> r_rejected
    r_record --> r_publish
    r_publish --> r_end
    n_submit -. deed .-> r_start
    r_return -. returned deed .-> notary
    r_publish -. change event .-> others_box
```

| Recording step | LADM data |
| --- | --- |
| Record M-2027-0102; create R-0013 | Records source M-2027-0102 (acceptance and recordation dates). Creates R-0013 (beginLifespanVersion, beginEvent = M-2027-0102). Data: scenario/tellaria/events/E2/registry.json |

## E3 Subdivision of A-104

```mermaid
flowchart LR
    subgraph owner["Owner: Harbor Developments (P-06)"]
        o_start(("Decides to subdivide A-104"))
        o_apply[/"Apply for a subdivision permit"/]
        o_permit(("Permit received"))
        o_order[/"Commission the survey"/]
        o_end((("Survey commissioned")))
    end
    subgraph municipality["Municipality"]
        m_start(("Application received"))
        m_decide["Decide and record permit SUB-2027-03"]
        m_publish[/"Issue permit; publish change event"/]
        m_end((("Permit issued")))
    end
    subgraph surveyor["Licensed surveyor (P-13)"]
        s_start(("Survey commissioned"))
        s_survey["Survey the new boundaries"]
        s_submit[/"Submit survey S-2027-0007"/]
        s_end((("Survey submitted")))
    end
    subgraph cadastre["Cadastre"]
        c_start(("Survey received"))
        c_check["Check survey against the permit"]
        c_gw{"Accepted?"}
        c_return[/"Return survey to the surveyor"/]
        c_rejected((("Survey returned")))
        c_record["Record S-2027-0007; end A-104; create A-107, A-108"]
        c_publish[/"Publish change set and change event"/]
        c_end((("Parcels updated")))
    end
    subgraph notary["Notary (P-12)"]
        n_start(("New parcels published"))
        n_deed["Draw up deed of division D-2027-0240"]
        n_submit[/"Submit deed to the Registry"/]
        n_end((("Deed submitted")))
    end
    subgraph registry["Registry"]
        r_start(("Cadastral change event received"))
        r_deed(("Deed received"))
        r_check["Check deed against the new parcels"]
        r_record["Record D-2027-0240; end B-104, R-0005, R-0006; create B-107, B-108, R-0014, R-0015, R-0016"]
        r_publish[/"Publish change set and change event"/]
        r_end((("Subdivision registered")))
    end
    o_start --> o_apply
    o_apply --> o_permit
    o_permit --> o_order
    o_order --> o_end
    m_start --> m_decide
    m_decide --> m_publish
    m_publish --> m_end
    s_start --> s_survey
    s_survey --> s_submit
    s_submit --> s_end
    c_start --> c_check
    c_check --> c_gw
    c_gw -->|yes| c_record
    c_gw -->|no| c_return
    c_return --> c_rejected
    c_record --> c_publish
    c_publish --> c_end
    n_start --> n_deed
    n_deed --> n_submit
    n_submit --> n_end
    r_start --> r_deed
    r_deed --> r_check
    r_check --> r_record
    r_record --> r_publish
    r_publish --> r_end
    o_apply -. application .-> m_start
    m_publish -. permit .-> o_permit
    o_order -. order .-> s_start
    s_submit -. survey .-> c_start
    c_return -. returned survey .-> surveyor
    c_publish -. change event .-> n_start
    c_publish -. change event .-> r_start
    n_submit -. deed .-> r_deed
    r_publish -. change event .-> cadastre
    r_publish -. change event .-> municipality
```

| Recording step | LADM data |
| --- | --- |
| Decide and record permit SUB-2027-03 | Records source SUB-2027-03 (acceptance and recordation dates). Data: scenario/tellaria/events/E3/municipality.json |
| Record S-2027-0007; end A-104; create A-107, A-108 | Records source S-2027-0007 (acceptance and recordation dates). Ends the current versions of A-104 (endLifespanVersion, endEvent = S-2027-0007). Creates A-107, A-108 (beginLifespanVersion, beginEvent = S-2027-0007). The new parcels record derivedFrom A-104/v/1. Data: scenario/tellaria/events/E3/cadastre.json |
| Record D-2027-0240; end B-104, R-0005, R-0006; create B-107, B-108, R-0014, R-0015, R-0016 | Records source D-2027-0240 (acceptance and recordation dates). Ends the current versions of B-104, R-0005, R-0006 (endLifespanVersion, endEvent = D-2027-0240). Creates B-107, B-108, R-0014, R-0015, R-0016 (beginLifespanVersion, beginEvent = D-2027-0240). The right of way continues only on B-108, where the footpath lies. Data: scenario/tellaria/events/E3/registry.json |

## E4 Discharge of the Okafor mortgage

```mermaid
flowchart LR
    subgraph notary["Notary (P-12)"]
        n_start(("Loan repaid"))
        n_deed["Draw up discharge deed M-2027-0305"]
        n_submit[/"Submit deed to the Registry"/]
        n_end((("Deed submitted")))
    end
    subgraph registry["Registry"]
        r_start(("Deed received"))
        r_check["Check deed"]
        r_gw{"Acceptable?"}
        r_return[/"Return deed to the notary"/]
        r_rejected((("Deed returned")))
        r_record["Record M-2027-0305; end R-0003"]
        r_publish[/"Publish change set and change event"/]
        r_end((("Mortgage discharged")))
    end
    subgraph others["Cadastre and Municipality"]
        others_box["Cadastre and Municipality"]
    end
    n_start --> n_deed
    n_deed --> n_submit
    n_submit --> n_end
    r_start --> r_check
    r_check --> r_gw
    r_gw -->|yes| r_record
    r_gw -->|no| r_return
    r_return --> r_rejected
    r_record --> r_publish
    r_publish --> r_end
    n_submit -. deed .-> r_start
    r_return -. returned deed .-> notary
    r_publish -. change event .-> others_box
```

| Recording step | LADM data |
| --- | --- |
| Record M-2027-0305; end R-0003 | Records source M-2027-0305 (acceptance and recordation dates). Ends the current versions of R-0003 (endLifespanVersion, endEvent = M-2027-0305). Data: scenario/tellaria/events/E4/registry.json |

## E5 Heritage zone

```mermaid
flowchart LR
    subgraph municipality["Municipality"]
        m_start(("Council designates a heritage zone"))
        m_record["Record DEC-2027-11; create zone HZ-01, baunit HZ-01, restriction HZ-01"]
        m_publish[/"Publish change set and change event"/]
        m_end((("Heritage zone in force")))
    end
    subgraph others["Registry and Cadastre"]
        others_box["Registry and Cadastre"]
    end
    m_start --> m_record
    m_record --> m_publish
    m_publish --> m_end
    m_publish -. change event .-> others_box
```

| Recording step | LADM data |
| --- | --- |
| Record DEC-2027-11; create zone HZ-01, baunit HZ-01, restriction HZ-01 | Records source DEC-2027-11 (acceptance and recordation dates). Creates zone HZ-01, baunit HZ-01, restriction HZ-01 (beginLifespanVersion, beginEvent = DEC-2027-11). The zone is the Municipality's own spatial unit and BAUnit; the restriction is a public-law LA_Restriction held by the Municipality. Data: scenario/tellaria/events/E5/municipality.json |

## E6 Boundary correction of the garden of 7 Mill Lane

```mermaid
flowchart LR
    subgraph owner["Owner: Lena Novak (P-07)"]
        o_start(("Fence and boundary of the garden disagree"))
        o_order[/"Commission a boundary survey"/]
        o_end((("Survey commissioned")))
    end
    subgraph surveyor["Licensed surveyor (P-13)"]
        s_start(("Survey commissioned"))
        s_survey["Survey the garden parcel A-109"]
        s_submit[/"Submit survey S-2027-0012"/]
        s_end((("Survey submitted")))
    end
    subgraph cadastre["Cadastre"]
        c_start(("Survey received"))
        c_check["Check the correction"]
        c_gw{"Accepted?"}
        c_return[/"Return survey to the surveyor"/]
        c_rejected((("Survey returned")))
        c_record["Record S-2027-0012; end A-109/v/1; create A-109/v/2"]
        c_publish[/"Publish change set and change event"/]
        c_end((("Parcel corrected")))
    end
    subgraph registry["Registry"]
        r_start(("Cadastral change event received"))
        r_check["Check that the correction changes no right"]
        r_record["Follow S-2027-0012; end B-105/v/1; create B-105/v/2"]
        r_publish[/"Publish change set and change event"/]
        r_end((("BAUnit updated")))
    end
    subgraph others["Municipality"]
        others_box["Municipality"]
    end
    o_start --> o_order
    o_order --> o_end
    s_start --> s_survey
    s_survey --> s_submit
    s_submit --> s_end
    c_start --> c_check
    c_check --> c_gw
    c_gw -->|yes| c_record
    c_gw -->|no| c_return
    c_return --> c_rejected
    c_record --> c_publish
    c_publish --> c_end
    r_start --> r_check
    r_check --> r_record
    r_record --> r_publish
    r_publish --> r_end
    o_order -. order .-> s_start
    s_submit -. survey .-> c_start
    c_return -. returned survey .-> surveyor
    c_publish -. change event .-> r_start
    c_publish -. change event .-> others_box
    r_publish -. change event .-> others_box
```

| Recording step | LADM data |
| --- | --- |
| Record S-2027-0012; end A-109/v/1; create A-109/v/2 | Records source S-2027-0012 (acceptance and recordation dates). Ends the current versions of A-109/v/1 (endLifespanVersion, endEvent = S-2027-0012). Creates A-109/v/2 (beginLifespanVersion, beginEvent = S-2027-0012). A correction keeps the identifier: A-109 gets version 2, with the new geometry and area; no derivedFrom. Data: scenario/tellaria/events/E6/cadastre.json |
| Follow S-2027-0012; end B-105/v/1; create B-105/v/2 | Records no source of its own: the versions begin and end with the other agency's source S-2027-0012. Ends the current versions of B-105/v/1 (endLifespanVersion, endEvent = S-2027-0012). Creates B-105/v/2 (beginLifespanVersion, beginEvent = S-2027-0012). B-105 version 2 refers to A-105/v/1 and A-109/v/2. The RRRs name B-105 by its object URI, so they need no new version. Data: scenario/tellaria/events/E6/registry.json |

## Life cycles

### LA_Source (administrative or spatial)

```mermaid
stateDiagram-v2
    [*] --> Drafted : notary or surveyor prepares the document
    Drafted --> Submitted : submit (sets submission)
    Submitted --> Accepted : agency accepts (sets acceptance)
    Submitted --> Returned : agency returns it
    Returned --> Submitted : corrected and resubmitted
    Accepted --> Recorded : agency records it (sets recordation)
    Recorded --> [*]
    note right of Returned : not visible in LADM data - LA_Source has no status or rejection date
```

The dates `submission`, `acceptance` and `recordation` of LA_Source are the only process states LADM keeps. A drafted or returned document leaves no trace in the data.

### Versioned object (LA_BAUnit, LA_RRR, LA_SpatialUnit, LA_Party)

```mermaid
stateDiagram-v2
    [*] --> Current : created (beginLifespanVersion, beginEvent)
    Current --> Current : new version - same identifier (correction or change of attributes)
    Current --> Ended : ended (endLifespanVersion, endEvent)
    Ended --> [*]
    note right of Ended : successors refer to it with derivedFrom
```

A change that keeps the identifier closes the current version and opens the next one at the same moment, with the same source. A change that replaces the object ends it, and the new objects record where they came from in `derivedFrom`.

### LA_RRR in the Tellaria events

```mermaid
stateDiagram-v2
    [*] --> Current : deed recorded
    Current --> Ended : transfer (E1 R-0001)
    Current --> Ended : discharge (E4 R-0003)
    Current --> Ended : subdivision of its BAUnit (E3 R-0005, R-0006)
    Ended --> [*]
```

In E3 the right of way R-0006 ends with B-104 and continues as R-0016 on B-108 only, with `derivedFrom` R-0006.

### LA_SpatialUnit and LA_BAUnit in a boundary correction (E6)

```mermaid
stateDiagram-v2
    state "A-109 v1 / B-105 v1 refers to A-109/v/1" as P
    state "A-109 v2 / B-105 v1 still refers to A-109/v/1" as G
    state "A-109 v2 / B-105 v2 refers to A-109/v/2" as C
    [*] --> P
    P --> G : survey S-2027-0012 recorded (Cadastre, 6 December)
    G --> C : Registry records a new version of B-105 (8 December)
    C --> [*]
```

A correction keeps the identifier, so each object gets a new version instead of a successor. Because B-105 refers to a specific version of each of its spatial units, a new version of one of them leads to a new version of B-105. Its RRRs name B-105 by its object URI and stay as they are.

### LA_SpatialUnit and LA_BAUnit in a subdivision

```mermaid
stateDiagram-v2
    state "A-104 / B-104 current" as P
    state "A-104 / B-104 ended" as E
    state "A-107, A-108 / B-107, B-108 current" as C
    [*] --> P
    P --> E : survey S-2027-0007 recorded (Cadastre), deed D-2027-0240 recorded (Registry)
    E --> C : successors created in the same transaction, derivedFrom the parent
    C --> [*]
```

The Cadastre ends the parcel first; the BAUnit follows when the Registry records the deed of division. Between the two, the Registry's B-104 still refers to A-104/v/1, a version that has ended - which is correct, because the reference is legal evidence of what was registered.

## What the models show

- **Recording is always done by the steward.** No agency writes into another's data; the subdivision touches
  three agencies and produces three change sets, each in its own transaction.
- **Change events replace synchronisation.** The Registry learns of the new parcels from the Cadastre's change
  event and reads them by URI; it keeps only references.
- **The process state of a document lives in LA_Source:** `submission`, `acceptance` and `recordation`. A
  returned (rejected) submission cannot be expressed in LADM data.
- **Order across agencies matters.** Between the Cadastre's and the Registry's recording in E3, the Registry still
  refers to a parcel version that has ended. References to versions keep this consistent.
- **A version reference has a cost.** In E6 the Cadastre corrects the garden of 7 Mill Lane. Nothing about the
  rights changes, but B-105 refers to A-109/v/1, so the Registry records a new version of B-105 that refers to
  A-109/v/2. It records no source of its own: both versions of B-105 name the Cadastre's survey as their event.
