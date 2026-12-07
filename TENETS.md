# HARBOR Tenets

HARBOR is a federated registry for medical imaging: a network of Trusted Domains in which health systems keep their radiology and pathology data where it lives, and researchers, developers, and clinicians discover, compute on, and learn from it through a central Hub. These nine tenets are the standing rules we apply when a design, scope, or partnership decision is not settled by the Milestone Payment Schedule. When two good options conflict, the lower-numbered tenet wins.

## The tenets

### 1. Data stays where it lives

Patient data is held and processed in the institution's Spoke Trusted Domain. The Hub holds metadata, counts, prices, run records and provenance, never studies. Compute travels to the data; results, model updates and aggregates travel back.

### 2. Privacy is enforced by construction, not by policy alone

Every study is de-identified, checked for burned-in PHI and face-anonymized before it is usable. Egress is default-deny, outputs are sanitised and quota-limited, and small-group query results are suppressed. A rule we cannot enforce in software is not a rule we rely on.

### 3. Open standards and open source first

Data rests as DICOM, DICOM-WSI and FHIR; viewers speak DICOMweb; applications are containers listed in the Marketplace and use standard OCI specifications. Ingestion, de-identification, search and cohort pipelines are released as runnable open source, and federated-training weights are released open-weight **(decision needed here)**.

### 4. Every service is an API first; a UI exists where a persona needs one

Every capability — search, cohorts, dispatch, credits, grants, telemetry — is a documented, versioned API with client libraries, a CLI and an agent (MCP) interface, and the UIs are built on those same APIs. Web interfaces are added for a named persona (researcher, administrator, provider, developer), never as the only way in, so anything a person can do can also be scripted or automated.

### 5. Evidence over claims

Every capability ships with a named test set, expected and actual results, and logs. Baselines are measured early and re-measured later on named hardware; a milestone is met when its exit criteria are demonstrated, not described.

### 6. Everything is versioned and reproducible

Datasets, pipelines, apps and cohorts carry versions; every output traces to its source objects, software versions and checksums. A lost output can be regenerated from its provenance record, and a saved cohort reruns to the same answer or says exactly what changed.

### 7. One standard package, stood up by automation

Hub and Spokes run the same Trusted Domain software package, deployed and upgraded entirely from versioned infrastructure-as-code: a new site is brought from zero to federated by following published steps, with the site's own staff doing the work and each site faster than the last. The Hub runs the same package plus the fleet role — it registers Spokes, rolls releases out in stages with rollback, and monitors every environment through one interface. The package runs unchanged on public cloud, sovereign neocloud, hospital on-premises and HPC; technologies are reference implementations, the interfaces are the commitments.

### 8. Researchers and developers never touch infrastructure

A researcher searches, builds a cohort, submits a run and views results from a browser, a terminal or a plain-language request; the platform chooses where compute runs, stages the data and returns the answer. Clusters, namespaces, storage and placement are the platform's concern, never the user's.

### 9. Built to outlast the contract as a public benefit

HARBOR is operated by a Public Benefit Corporation with an Advisory Board of market participants, a credit economy that pays providers, and at least 20 percent of data free. Decisions favour the long-term health of the federation over any single institution, vendor or funder.
