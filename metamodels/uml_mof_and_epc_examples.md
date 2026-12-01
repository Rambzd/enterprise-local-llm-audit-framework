# Standardized Enterprise Metamodels (MOF M0–M3 & Event-Driven Process Chains)

Representative English-standardized artifacts from the digitization and translation of **100+ formal UML and EPC enterprise models** at Landshut University of Applied Sciences.

## 1. OMG MOF Four-Layer Metamodel Hierarchy (`M3` → `M0`)
```mermaid
flowchart TD
    M3["M3: Meta-Metamodel (MOF)<br/>Defines Class, Attribute, Association"] -->|instantiates| M2["M2: Metamodel (UML 2.5)<br/>Defines UML::Class, UML::Property, Multiplicity"]
    M2 -->|instantiates| M1["M1: Domain Model (Enterprise Master Data)<br/>Defines Customer, Contract, SLAClause"]
    M1 -->|instantiates| M0["M0: Runtime Instances<br/>Contract #DE-2026-8841 ('Meyer & Schneider GmbH')"]
```

## 2. Event-Driven Process Chain (EPC / EPK): On-Premise LLM Contract & Master-Data Audit
```mermaid
flowchart TD
    E1(["Event: Multi-Region Master Data & Contracts Received"]) --> F1["Function: Ingest into Local AnythingLLM Vector Store (GDPR On-Prem)"]
    F1 --> E2(["Event: Context Indexed Locally"])
    E2 --> F2["Function: Execute Cross-Document Contradiction & Risk Extraction"]
    F2 --> XOR{"XOR: Numeric / Clause Discrepancy Detected?"}
    XOR -->|Yes| F3["Function: Trigger Deterministic Soll-Ist Reconciliation Script"]
    XOR -->|No| F4["Function: Approve Consolidated Executive Report"]
    F3 --> E3(["Event: Hallucination / Contract Conflict Flagged for Governance Review"])
    F4 --> E4(["Event: Audited Report Released"])
```
