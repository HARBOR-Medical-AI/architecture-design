# Standards, provenance and FDA tooling: a review of the architecture

Reviewed on 2026-12-22 against `main` at `ed90bc4`. Paths are relative to the repository root, and `path:N` gives a line number at that commit.

This note is offered under `contrib/` as input to the design, in particular to the provenance narrative and to the open decisions [0001](../decisions/0001-adopt-tenets.adoc) and [0002](../decisions/0002-open-weight-release.adoc). It proposes; it rules nothing. It was prepared for Yaroslav Halchenko with an AI assistant (Claude Code), which ran the research and the checks described under "How this review was made". Contestable claims carry a mark saying how they were checked. The listing of the sections that bear on these subjects is [appendix A](#appendix-a-sections-that-bear-on-these-subjects).

## Summary

The architecture is furthest along on standing a site up. Data, execution, federation and provenance are still stated as questions. That makes this a good moment to settle a small number of things that cost little now and a great deal once the `complete` profile, the provenance chapter and the catalog are built, or once a first model has been trained.

Six findings matter most.

1. **FDA does not appear in the architecture, although FDA is a partner in the program.** No text file in this repository mentions FDA, a regulatory submission or an evaluation tool [R]. FDA's Office of Science and Engineering Laboratories (OSEL) publishes an index of fourteen "Regulatory Science Toolkits" for HARBOR, in three phases, whose first phase includes checks at data intake [R: <https://github.com/DIDSR/HARBOR>]. ARPA-H's award page says HARBOR works directly with OSEL [R: <https://arpa-h.gov/explore-funding/awards/4790>].
2. **The record of a federated training run is not yet assigned to any chapter.** Federation defers it to execution (`architecture/federation/README.adoc:21`), execution gives it one sentence (`architecture/execution/README.adoc:19`), and the provenance narrative "does not claim to supply it" (`architecture/provenance/narrative.md:69`). Milestone M155 releases a foundation model in month 18 (`decisions/0002-open-weight-release.adoc:16`).
3. **No chapter, tenet or cohort manifest gives a case a role: training, tuning or testing.** A manifest lists items at a point in time (`docs/glossary.adoc:25`). Nothing keeps test data apart from development, or records which model has seen which data. That record cannot be reliably reconstructed after training starts.
4. **The lineage proposed for a result has no root and no stable identifiers.** Tenet 3 makes ingestion an application; the decided path for studies from outside is a chain of services that leaves no run record. De-identification has no place in that path and no rule for identifiers. Applications are named by a tag that can move, not by a digest.
5. **The provenance narrative chooses a way to capture the record and no way to exchange it.** DataLad run records are a sound capture layer. W3C PROV is cited for a definition only (`architecture/provenance/narrative.md:21`). No standard form is chosen in which a record leaves a site, is validated, or is signed. Several of the narrative's statements about DataLad also need correcting (section 3).
6. **Formats are "open" in the data chapter while the MVPs already work with particular ones**, and BIDS is mentioned once, as the reason a dataset is NIfTI (`mvps/0001-public-td/datasets-and-apps.adoc:133`). BIDS cannot be the store for clinical radiology or pathology. It can describe datasets and package results, and with BIDS-Prov it can carry provenance. BIDS-Prov is not yet merged into BIDS.

Section 5 turns these into decisions to open, in two groups by deadline. Section 6 plans the work in BIDS, DataLad and ChRIS that would close gaps in the standards and tools themselves. The listing of relevant sections is appendix A.

## How this review was made

Five independent research passes by AI agents ran in parallel: an audit of this repository; the provenance design against DataLad, W3C PROV and BIDS-Prov; the FDA tools and guidance; BIDS and DICOM; and the remaining standards and licensing. Their findings were merged into a draft. Five further independent passes then checked the draft: every citation of this repository, the DataLad claims by re-running the tests, the regulatory claims against FDA's pages, the BIDS claims against the specification, and an overall critical read. The draft was rewritten to take in their corrections, and the same five checked the rewrite. This text takes in that second round too. No person has yet reviewed every claim.

Marks:

- **[R]** read in this repository, or in a cited source that was opened.
- **[T]** tested by running the software (DataLad 1.8.0, git-annex 10.20261215, small synthetic data).
- **[M]** from memory or from a search summary. Check before relying on it.
- **[P]** a proposal of this review.

Statements about this repository with a `path:N` are [R] without saying so.

Limits. GitHub pull request and issue pages were read as summaries, so no comment is quoted. No ChRIS plugin was run; statements about plugins come from their code and READMEs. **Nothing here is legal or regulatory advice.** Where a point depends on counsel or on FDA, it says so.

Terms used: appendix D.

## 1. Disconnects to address first

Each is a mismatch between documents already in the repository, or between them and the aim, assumed by this review, of supporting a regulatory filing.

MVP 0002 describes applications that are suggested and not yet built (`mvps/0002-basic-prototype/in-detail.adoc:170`). Statements below about what its applications do are about that description.

### Critical

**C1. FDA and regulatory use are missing from the design.** No chapter names a regulator or a sponsor among its readers, and the risk assessment has no entries yet (`management/risk/README.adoc:7`). One of FDA's first-phase toolkits, DCard-d, assesses a provider's data "at ingest time" [R: `DIDSR/HARBOR` README], and ingestion is among the first things HARBOR must specify.

**C2. Federated training has no record** (summary point 2). The ChRIS catalog already holds a wrapper for the Flower framework, `pl-superlink` and `pl-supernode`. Its summary records a run identifier, round count, client count and metrics, and no site, dataset digest, image digest or weight hash [R: code read, not run]. No HARBOR document mentions it or names a framework. Among NVIDIA FLARE, Flower, OpenFL and MedPerf, a limited search found none that exports W3C PROV. A draft Federated Learning RO-Crate profile exists, with a tool, `flwrcrate`, that writes it from Flower runs [R: <https://esciencelab.org.uk/federated-learning-ro-crate-profile/>]. It describes a training run as a whole, not each round at each site, beyond a log of per-round metrics. HARBOR would have to extend it [P].

**C3. No partition role, no sequestration, no ledger** (summary point 3). One suggested application in MVP 0002 does record a split within a run: `pl-probe` "sets aside part of the cohort with a fixed seed that it records" (`mvps/0002-basic-prototype/in-detail.adoc:175`). Nothing above the level of one run carries it. FDA's draft guidance on AI-enabled devices generally recommends that test data come from sites other than those used in development (section 2). If every Spoke trains, no such site remains.

**C4. Ingestion is promised as an application and decided as services.** Tenet 3 makes ingestion an application (`TENETS.adoc:20`), and the narrative says "The first record is ingestion" (`architecture/provenance/narrative.md:47`). The decided path for studies from outside is porter, Orthanc, oxidicom, CUBE (`decisions/0010-orthanc-ingress.adoc:29`), and the narrative's mapping covers only ChRIS runs (`architecture/provenance/narrative.md:45`). So the first step for a study that arrives this way has no record.

**C5. De-identification has no place and no identifier policy.**

- The data chapter says it locates the steps (`architecture/data/README.adoc:23`) but does not yet do so. The security chapter points back to data (`architecture/security/README.adoc:19`).
- "Original" is defined as the study after de-identification (`architecture/visualization/narrative.md:15`), while the same narrative has the site's DICOM server hold "originals for the site's own people" (`:51`), apparently before it.
- Three routes exist. MVP 0002 uses Google's service (`mvps/0002-basic-prototype/in-detail.adoc:104`), which departs from `contrib/value-prop.adoc:74`; that file allows an MVP to depart (`contrib/value-prop.adoc:72`), but it is not a route for the architecture. Milestone 5.3.1 treats de-identification as a HARBOR application (quoted at `mvps/0002-basic-prototype/review.adoc:39`). And the ChRIS catalog already holds `pl-dicom_anonymize`, `pl-dicom_pixel_redact` and `pl-dicom_audit`, which no HARBOR document names.
- `pl-dicom_anonymize` would need changes first. This review found no code in it that sets the attributes DICOM requires in a de-identified file, and its README says the same study gets different identifiers on each run [R: code read, not run]. That breaks lineage and any separation of patients between training and test.
- No document adopts a profile of DICOM PS3.15 Annex E or chooses its options. The choice is scientific as well as legal: the basic profile removes or replaces age, sex, dates and device identity, which are the subgroup variables an evaluation needs.

**C6. Applications are identified by tag.** Raised at `decisions/0001-adopt-tenets.adoc:47`, `architecture/provenance/narrative.md:25`, `architecture/execution/README.adoc:25` and `architecture/marketplace/README.adoc:25`, and ruled nowhere. MVP 0001 plans to pin by digest (`mvps/0001-public-td/gaps.adoc:46`). In the ChRIS plugin catalog 173 of 176 entries name their image by tag [R]. A rule of digests also has to be reconciled with decision 0019, under which the bootstrap "carries current versions" (`decisions/0019-bootstrap.adoc:65`).

**C7. No exchange form for provenance** (summary point 5). A reviewer cannot be assumed to read a `git` history [P].

**C8. The Hub is promised provenance it may not have.** Tenet 1 gives the Hub "run records, and provenance" (`TENETS.adoc:12`). The narrative gives it a join and leaves the Spoke's history "the provider's choice" (`architecture/provenance/narrative.md:49`). A minimum record that every Spoke exports when a run completes would need to be a condition of taking part.

### High

**H1. Records can be lost with a run.** Deleting a ChRIS run deletes the runs that followed and their records (`architecture/provenance/narrative.md:25`). Decision 0021 keeps the file tree when a cluster is removed and says of the database that holds job records only that it "stays on a block volume" (`decisions/0021-cluster-file-store.adoc:32`, `:38`). Whether that volume is kept needs checking in `stratus`.

**H2. Formats are open while work proceeds.** MVP 0001 requires "DICOM as published" (`mvps/0001-public-td/datasets-and-apps.adoc:17`), shortlists NIfTI collections and NIfTI-only applications, and asks for a ruling (`mvps/0001-public-td/README.adoc:211`). MVP 0002 uses DICOM whole-slide images. Visualization adds three more forms (`architecture/visualization/narrative.md:47`). No document states a source form, a working form and a result form.

**H3. Pathology is treated as an exception.** The current tenets dropped "DICOM-WSI" (compare `contrib/original-tenets.adoc:23` with `TENETS.adoc:16`). The data chapter never mentions slides. The visualization narrative treats a slide as "a case of its own" (`architecture/visualization/narrative.md:81`). A slide file can carry a photograph of its paper label (`mvps/0002-basic-prototype/in-detail.adoc:373`), which needs a rule.

**H4. Results do not return in a standard form.** The published pipelines end in overlay images and reports (`mvps/0001-public-td/datasets-and-apps.adoc:145`). The survey found no application described as writing DICOM SEG (`mvps/0001-public-td/gaps.adoc:42`). Without SEG or SR, a result has no standard reference to the images it describes.

**H5. Suppression against subgroup reporting.** Small-group suppression (`TENETS.adoc:28`) can blank the subgroups a filing is likely to be asked to report. A rule is needed that marks "suppressed" apart from "none" and says how protected detail can reach a regulator.

**H6. Models are not Marketplace objects**, yet M155 tests released weights "through the Marketplace" (`decisions/0002-open-weight-release.adoc:16`; `architecture/marketplace/README.adoc:9`).

**H7. License and use terms are free text and may conflict with plans.** MIDRC-RICORD-1c is CC BY-NC 4.0 (`mvps/0001-public-td/datasets-and-apps.adoc:85`) and is listed among collections that meet the license requirement (`:41`), while the MVP expects to charge (`mvps/0001-public-td/README.adoc:112`). The model MVP 0002 uses carries terms of use that pass restrictions on [R: <https://developers.google.com/health-ai-developer-foundations/terms>]. Decision 0002 does not ask under which license weights are released, or whether the terms of the training data allow it. These points need counsel.

**H8. In MVP 0002 the de-identified slides are recorded only as a list.** Other steps write data into the feed, and a copy of the results stays there (`mvps/0002-basic-prototype/in-detail.adoc:184`). The de-identified slides themselves sit in an external store, and the feed holds "The list of slides now in the de-identified store" (`:142`). The input of the next step is then a store whose contents can change, with no version or hash. The classifier that `pl-probe` fits is not among its listed outputs (`:162`).

**H9. A saved cohort at the Hub against "patient-level data are not persisted"** (`architecture/provenance/narrative.md:49`; `mvps/0001-public-td/mechanics.adoc:52`). A split would resolve it: the item list stays at the Spoke, and its digest and counts go to the Hub [P].

**H10. Traceability wording changed when the tenets were redrafted.** The earlier tenet 6 said every output traces to "source objects, software versions and checksums" and that a lost output can be regenerated from its record (`contrib/original-tenets.adoc:35`). The current tenet 7 has neither. Decision 0001's account of the change says the draft "describes what to record when a run cannot be repeated" (`decisions/0001-adopt-tenets.adoc:72`) and does not mention these two points. The property the DataLad proposal rests on is no longer asked for by the tenet that motivates it.

**H11. No control covers a model update leaving a site.** Tenet 1 puts "model updates" under the provider's control (`TENETS.adoc:12`), and decision 0002 says weights "can reveal information about the training data" (`decisions/0002-open-weight-release.adoc:14`). The security chapter lists identifying detail, quotas and small counts, and nothing for weights or gradients.

**H12. Human annotation falls outside the run model.** Marks are written by the viewer (`architecture/visualization/narrative.md:59`), and the provenance mapping covers only ChRIS runs. Each mark is to say whether a person or an application made it (`architecture/visualization/narrative.md:61`), but the reference standard of an evaluation has no provenance record. MVP 0001 proposes a Reading record with assignment and adjudication (`mvps/0001-public-td/mechanics.adoc:202-207`); the chapters do not use it, and it keeps no per-reader labels before consensus.

**H13. Logging and audit are placed inconsistently.** The provenance narrative assigns the audit log to security (`architecture/provenance/narrative.md:81`), and the security chapter lists "how activity is logged" among its questions (`architecture/security/README.adoc:23`). The security narrative says "Logging and audit are not designed" (`architecture/security/narrative.md:59`), and the overview says they have no chapter (`architecture/README.adoc:112`).

**H14. The affected chapters have no lead yet.** Execution, federation, security and marketplace have no lead institution or lead, and provenance and visualization have narratives only.

## 2. The FDA side

Nothing in this section is regulatory advice. Guidance documents are recommendations, and they address the organization that submits a device, not HARBOR.

### What is public

OSEL states its role as developing "regulatory science toolkits (RSTks) for a mixed-federated data broker" [R: `DIDSR/HARBOR` at `ee8a6f3`, 2026-12-17]. The toolkits serve data providers and model developers: checking data at intake, building and comparing cohorts, choosing metrics, and evaluating models. This review found no public source saying that FDA staff will review or approve models inside HARBOR. **The role FDA staff are to have in HARBOR should be confirmed with FDA's HARBOR team before the architecture assumes one.**

FDA's catalog says of its tools that they "have not been qualified as Medical Device Development Tools and the FDA has not evaluated the suitability of these tools within any specific context of use" [R: <https://www.fda.gov/medical-devices/science-and-research-medical-devices/rst-catalog>]. A result from a toolkit should therefore be treated as supporting evidence, to be discussed with FDA by whoever files.

The index describes the linked repositories as "early-stage research prototypes" that should not be "integrated into the HARBOR platform without explicit coordination". The deliverable promised for each toolkit is a developer guide of inputs and outputs and a "tested, containerized codebase". So the interfaces are not fixed. This is the time to offer DICOM, BIDS and PROV inputs and outputs. The fourteen toolkits are listed in appendix B.

Observations from reading the prototypes, offered with FDA's own caveat that they are prototypes [R]:

- **Metadata by label.** `m3c` carries dictionaries of 43 mammography entries and 197 slide entries (125 distinct names), matched to a site's columns by exact, partial or fuzzy name matching. None carries a DICOM tag, though one section lists DICOM attributes by name. A mapping from each field to a DICOM attribute, a BIDS column and a coded term would make the match more reliable. It is the most useful first contribution HARBOR could offer [P].
- **Interfaces.** The prototypes read CSV, PNG and spreadsheets, several through notebooks or a browser, and at least one can fetch model weights from the network at run time. A HARBOR application maps files to files and by default "runs without network calls" (`TENETS.adoc:20`).
- **Splitting needs a patient key.** The dataset splitter in `DataPath` samples table rows and has no option to group by patient or slide. HARBOR has to supply the key and require grouping by it, whichever tool does the split.
- **Licensing.** Code written by FDA employees as part of their official duties is generally not subject to US copyright, and the repositories carry CC0. Some bundle third-party code under other licenses, so each needs a file-level check. An open pull request on `DataPath` (#3), not yet reviewed, does this with REUSE and could serve as a pattern for the rest. Its author is the person for whom this review was prepared.

### What the guidance recommends to those who file

| Source | Status | Recommends or requires |
|---|---|---|
| *Artificial Intelligence-Enabled Device Software Functions: Lifecycle Management and Marketing Submission Recommendations* | Draft, January 2025 [R] | Test data kept apart from development data and, in general, from other sites; sites identified; version control of datasets; how the reference standard was made; the training method, with federated learning named; any pre-trained model and its data; results by subgroup, site and equipment |
| *Marketing Submission Recommendations for a Predetermined Change Control Plan for Artificial Intelligence-Enabled Device Software Functions* | Final, December 2024; current version August 2025 [R] | How data relate across model versions; how test data are kept apart and reused |
| *Use of Real-World Evidence to Support Regulatory Decision-Making for Medical Devices* | Final, December 2025 [R] | Where data came from, each transformation including privacy changes, versions, and an audit trail as applicable. Relevant if HARBOR data are used as real-world evidence |
| *Cybersecurity in Medical Devices: Quality Management System Considerations and Content of Premarket Submissions*; section 524B of the FD&C Act | Final, February 2026; statute [R] | A machine-readable software bill of materials, for "cyber devices" |
| 21 CFR 11.10(e) | In force [R]. Whether it applies to a HARBOR record is for counsel | A time-stamped audit trail in which a change does not hide what came before, kept as long as the record and available for FDA review and copying |
| *Good Machine Learning Practice* guiding principles | 2021; IMDRF version January 2025 [R] | Training and test sets appropriately independent, with patient, acquisition and site considered |

This review found no FDA guidance specific to federated learning or federated evaluation. OSEL does list a research project on federated evaluation for monitoring deployed models [R: <https://www.fda.gov/medical-devices/medical-device-regulatory-science-research-programs-conducted-osel/methods-and-tools-effective-postmarket-monitoring-artificial-intelligence-ai-enabled-medical-devices>], which is a natural point of contact. The absence of guidance argues for an early pre-submission meeting by whoever will file.

The Medical Imaging and Data Resource Center (MIDRC) is a close precedent: it sequesters about a fifth of its studies for testing, by a published method with FDA co-authors [R: <https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10704184/>]. It should be studied as a design, not only as a source of images. MedPerf is a running precedent for evaluation that travels to the data: datasets and model containers are registered by hash, results are registered against them, and data do not move [R: MedPerf server code].

### Evidence a filing is likely to be asked for, and the HARBOR record that would supply it

This list is this review's reading of the sources above, not a requirement set by FDA. Items 13 and 14 are HARBOR's own needs and are not drawn from that guidance. "Absent" means no document commits to it. "Part" means it is raised as a question, proposed in an MVP, or promised in a tenet.

| # | Evidence | Record that would supply it | Today |
|---|---|---|---|
| 1 | Identity and version of each site's dataset | Dataset register with a manifest hash | Part |
| 2 | Role of every case (train, tune, test), fixed before first use | Signed partition manifest | Absent above a single run |
| 3 | That test data were not used in development | Ledger of model digest × manifest hash × purpose × time | Absent |
| 4 | Federated training: sites, rounds, aggregation, settings, dropouts | Record per round and per site | Absent |
| 5 | Software identity: commit, image digest | Run record | Part: raised, tag only in practice |
| 6 | Audit trail and retention | Audit log | Part: raised, not designed |
| 7 | De-identification method and version | Run record of the step; codes in the DICOM header | Part |
| 8 | Reference standard: who, how, disagreement | Record per reader, kept before consensus | Part: a Reading record is proposed in MVP 0001 |
| 9 | Characteristics of each site's data, without identifying anyone | Output of the intake toolkits, small cells marked as suppressed | Absent |
| 10 | Pre-trained model and its training data | Catalog entry for the base model | Part |
| 11 | Performance with intervals, by subgroup, site and scanner | Output of an evaluation run | Part |
| 12 | Software bill of materials | Marketplace entry | Part: "may include" |
| 13 | Licenses and data-use terms of code, data and model | Register and Marketplace | Part: free text |
| 14 | Withdrawal of consent and what it invalidates | Withdrawal record | Part: raised |

**Items 1 to 6 are hard or impossible to reconstruct credibly afterwards.** They should exist before the first training round that will ever be cited.

### How the toolkits could fit [P]

The principle: an FDA toolkit is an ordinary HARBOR application, and an evaluation is an ordinary federated job under a stricter policy. The placement of each toolkit, including the use of DPath to prepare data for evaluation, is this review's proposal, not FDA's statement.

| Stage | Toolkits | Runs | Leaves the Spoke |
|---|---|---|---|
| Intake | DCard-q, DCard-d | Spoke, on ingest | Counts of passed and flagged items; completeness by field |
| Cohort saved | DCard-c, DRep-b | Spoke. Comparing datasets at two Spokes on binned summaries would need a change to the tool, agreed with its authors | A table with small cells suppressed |
| Before training | COMPASS, MIC-MET Tree | Hub, no patient data | Recommendations that inform a protocol, which people then fix |
| Training | DRep-r | Spoke | Summary of subgroups at risk |
| Evaluation | DPath, the model, then ValidPath, iMRMC, DRep-g | Spokes that hold sequestered data | Metrics or sufficient statistics, with intervals; the hash of the record. Pooling reader studies across sites, and any request for case-level data, need their own rule |
| Update | Re3D | Hub, on the ledger of test-set use | Advice |
| Deployment | DDrift | Spoke | Drift statistics |

Subject to coordination with FDA's team, each released toolkit that runs unattended could be wrapped, unmodified, as a ChRIS plugin: image pinned by digest, weights inside it and hashed, no network, no prompts, DICOM or a BIDS-style table in, and out a machine-readable report, a readable one and a provenance file. A small synthetic test set with expected results would meet tenet 6 (`TENETS.adoc:32`).

An evaluation as a federated job:

1. The evaluator fixes the protocol, the model digest, the tool's image digest and the cohort definition.
2. Each test Spoke resolves the cohort locally, compares patient-level tokens with its own training manifests, and signs the manifest hash. Detecting the same patient at another site needs a separate method, still to be designed.
3. The model runs without network. Case-level outputs stay in the Spoke.
4. The output check applies suppression, and the site's steward releases the aggregates.
5. The Hub joins the results and names every Spoke that did not answer (`TENETS.adoc:36`).
6. The ledger of test-set use is updated.

Who signs: the Spoke's steward for the cohort hash, sequestration, de-identification and release; the trainer for the model digest and training record; an evaluator independent of the trainer for the protocol and the report (a proposal of this review; the guidance asks for independent data, not for a separate evaluator); the Hub for the completeness of the join. This proposal assumes no signing role for FDA, and that any package reaches FDA through whoever files. FDA's role is for FDA to state.

The package is one directory, readable by people and by programs: dataset descriptions, the provenance graph, manifests as hashes only, a model card, the bill of materials, license texts, the reports, and an index from each file to the section of guidance it relates to.

## 3. The provenance narrative in detail

The central choice is sound: name content by its hash, keep the history apart from the content, record each run, and keep a join at the Hub. The points below should be settled before anyone builds on it.

### Statements to correct

In this section a bare `:N` refers to `architecture/provenance/narrative.md`.

| Narrative | Correction | Basis |
|---|---|---|
| A key is "by default a SHA-256 hash" (`:33`) | True of `git-annex` alone. `datalad create` sets the backend to MD5E. Require SHA-256 explicitly, for example `datalad -c datalad.repo.backend=SHA256 create`, and run `git annex config --set annex.securehashesonly true`, which new clones inherit and which refuses MD5 and SHA-1 keys. | [R] `datalad/interface/common_cfg.py:540-544`; [T] |
| A key is "by default a hash of its bytes" (`:15`) | A key is backend, size, hash and, for the `E` backends, the file's extension. The extension comes from the file name: a file named `DOE.JANE` gets a key ending `.JANE`. The backend without `E` avoids this; check first that the tools in use accept keys without extensions. | [T] |
| A run that joins several is "a commit with a parent for each" (`:45`) | DataLad already gives a two-parent run commit another meaning: the command made commits of its own, and the first parent is the state before it. `rerun` therefore drops the other inputs. It fails if they are declared, and can silently give a wrong result if they are not. A run record on three or more parents is skipped with a warning, and `rerun` can still exit 0. A plain merge followed by a one-parent run commit that lists every input works. | [T]; `datalad/local/rerun.py:331-339` |
| "Every command that changes a dataset is recorded" (`:7`) | A failing command is not saved by default; `--on-cmd-failure save` saves it. A command that changes nothing leaves no record either way. | [T] |
| The run record holds inputs and outputs (`:35`) | Inputs are declared paths or patterns, not hashes and not observed reads; a hash is found by resolving the path in the parent commit. The record itself has no start time, host, requester or image digest. The commit adds an author and dates, which are those of whoever wrote the commit. | [R], [T] |
| Whether the image is held by content is unsettled (`:37`, `:89`) | Settled: `containers-add` saves the image in the dataset (a file, or a directory of files for one source type), so it has keys. Those are of local files and are not the registry digest. Record both. | [R] `datalad_container` source |
| `rerun` judges success by exit status (`:41`) | Success is an exit code that matches the recorded one, or 0. | [R] |
| A rerun is tested by "the same keys" (`:59`) | The narrative adds "whether the record names the cause" when keys differ, which is right. Identical keys are still too strict a first test: "FAIRly big" reports more than half of output files identical on recomputation, with one output type excepted. Compare at three levels: bytes, pixel or array data, and a stated numeric tolerance. | [R] |
| Dropping content "closes the third break" (`:39`) | The history then says no copy is known, not why. A withdrawal record is needed. | [T] |
| A `git` history is hard to alter unnoticed (`:65`) | Only for someone who holds an independent copy of the head. `git` also still uses SHA-1 by default. | reasoning |
| The chapter states the conflict of integrity and erasure "and how the design answers it" (`:65`) | The answer is promised and not yet given. One is proposed below. | [R] |
| "FAIRly big" could not be opened (`:89`) | It is open at <https://pmc.ncbi.nlm.nih.gov/articles/PMC8917149/>. | [R] |

### Questions of feasibility

- **Patient identifiers are in ChRIS's default paths.** `oxidicom` writes the patient's ID, name and birth date into the path of every DICOM file [R: `pacs_file.rs` at `728448d`]. A dataset laid over that tree holds identifiers in its history from the first commit. The narrative's check before a record leaves (`:51`) comes too late. Nothing should enter `git` until it has an opaque name [P].
- **Other places identifiers hide.** The `git-annex` branch records each repository's description, by default user, host and path. A run record written to a sidecar file is annexed by default, so dropping content can drop the record [T].
- **A hash is an identifier too.** Whoever holds an original file can confirm from its hash that it is in a dataset. Hashes of files that still identify a patient should stay at the site [P]. How such a hash is treated under HIPAA is for counsel.
- **Who writes the record.** ChRIS runs the job, so `datalad run` cannot wrap it. DataLad can write a record for work done elsewhere through an internal interface that ReproMan already uses [R]. It should become a public one, and HARBOR must decide what the recorded command is, so that `rerun` has something to execute.
- **Storage.** Decision 0021 puts files on a shared file tree, which gives DataLad ordinary files to work with; its behavior on NFS needs testing. Turning that tree into a dataset in place would move files under a running ChRIS. The alternative, registering keys against files that stay where they are, needs a prototype.
- **Scale.** One dataset for a site will not work. "FAIRly big" used one dataset per participant under a parent, with outputs in archives [R]. What granularity suits a clinical site (per participant, per study, per cohort) is a hypothesis to benchmark on NFS with real series. For DICOM, the choice between tracking each slice, one archive per series, or one manifest per series trades `git-annex`'s per-file retrieval against the number of files `git` must carry.
- **Erasure.** A workable answer [P]: the history holds only opaque tokens and hashes of de-identified objects; the table from token to patient lives outside `git` and can be deleted; a signed record states the withdrawal, its date and its authority.

### A minimum first, then layers [P]

The minimum is small: one JSON document per run holding the image digest, the hash of a manifest of inputs, the parameters, the start and end times, the site, the requester's federation identifier, the Hub's request identifier, the exit status and the hash of a manifest of outputs. Everything else can be built on it later.

| Layer | Holds | Proposed |
|---|---|---|
| Capture | What happened, at the site | `git-annex` keys with SHA-256; a run record per ChRIS run carrying the minimum above |
| Exchange | The same facts in standard terms | W3C PROV as JSON-LD, generated from the capture layer. Later: BIDS-Prov inside datasets laid out as BIDS; a Workflow Run RO-Crate as the package handed to others |
| Attestation | Who vouches for it, and when | Later: a statement per run signed by the site, with a trusted time stamp; the head hash of each Spoke's history lodged at the Hub |

The exchange layer is always generated and never written by hand. Workflow Run RO-Crate uses schema.org terms and publishes a mapping to PROV. The Five Safes RO-Crate profile models a request to a trusted environment through checking, sign-off, execution and disclosure review; it fits a Trusted Domain closely and is worth evaluating, though its current release is 0.4 with 1.0 in draft [R: <https://w3id.org/5s-crate/>].

How the terms line up:

| ChRIS | DataLad | W3C PROV | BIDS-Prov (proposal) |
|---|---|---|---|
| Plugin instance | Commit with a run record | Activity | An entry in `Activities` |
| The run it followed | Not recorded as such; the parent commit only if the history is laid out that way. Needs an added field | `wasInformedBy` | none |
| Input files | `inputs`, resolved to keys | `used` | `Used` |
| Output files | The files changed in the commit, resolved to keys (`outputs` holds only what was declared) | `wasGeneratedBy` | `GeneratedBy` in the sidecar |
| Plugin and version | Inside the command | Software agent, `wasAssociatedWith` | `Software`, `AssociatedWith` |
| Image, with digest (missing today) | `extra_inputs`, plus an added field | Entity, `used` | `Environments`, named in `Used`; digest by convention |
| Parameters | Inside the command | Entity, `used` | Inside `Command` |
| Owner | Needs an added field | Person; the software agent `actedOnBehalfOf` the person | none |
| Site | Needs an added field. The dataset identifier is shared by every clone, and the `git-annex` repository identifier names a clone, not an institution | Organization, `wasAssociatedWith` | none |
| Deletion or withdrawal | Dropping content changes only the `git-annex` branch; removing a file is a commit that leaves the content in the annex. Neither records a reason | `wasInvalidatedBy` | none |

The record should not assert that each output derives from each input. The run record does not know that.

Two further precedents: the Common Provenance Model, described by its authors as a foundation for part 2 of the ISO 23494 series, links each organization's provenance by shared "connector" objects much as the narrative's join does [R: <https://pmc.ncbi.nlm.nih.gov/articles/PMC9383664/>]; and FHIR separates Provenance (how something was made) from AuditEvent (who used it), the same line the narrative draws at `:81`.

### Lineage on the DICOM side [P]

- DICOM has places of its own to record what was done to an object: Contributing Equipment Sequence for each application that changed it, Source Image Sequence and Derivation Description for what it came from, and Patient Identity Removed with De-identification Method Code Sequence for the de-identification applied. The basic de-identification profile replaces identifiers and removes several of these, so they have to be written after de-identification.
- Identifiers should be remapped by a keyed function, so the same study gets the same new identifier on every run. The table from old to new stays at the site, outside `git`.
- Two hashes are worth keeping: of the file, which changes with any header edit, and of the decoded pixels in a stated form, which survives header changes and so links an object across them. The pixel hash of an identified image is sensitive and stays at the site.
- One manifest per series (opaque token, new identifiers, both hashes, size) gives DICOM, BIDS and PROV one thing to point at. The run record names the manifest's hash.

### The record of federated training [P]

Once per experiment, at the Hub: the protocol and who approved it; the starting weights and their origin; code commit and image digest; the aggregation method; the sites; the privacy settings; and the test sets by manifest hash, with a statement that they are separate from training data.

Per round and per site, at the Spoke: the hash of the model received; the version and hash of the local cohort manifest; the image digest that ran; settings and seeds; the number of cases, subject to suppression; start, end and outcome; and the hash of the update sent.

Per round, at the Hub: which sites were asked, answered or dropped; the weight given to each; the hash of the new model.

Two limits should be stated plainly. Secure aggregation hides individual updates from the Hub, so each Spoke would sign a commitment instead [P]. And a federated run is not usually reproducible bit for bit; the honest claim is that it is traceable and can be repeated within a stated tolerance.

In PROV terms each local training and each aggregation is an activity, each model version an entity derived from the one before, each site an organization, and the protocol a plan. The draft Federated Learning RO-Crate profile is the nearest existing form and should be the starting point. Whichever framework is chosen, its ability to export this record should be a criterion of the choice.

## 4. BIDS, DICOM and the other standards

### What role BIDS can take

BIDS has no datatype for CT, radiography, mammography, clinical ultrasound or nuclear medicine, no convention for reports or lesion labels, and no DICOM image format. Its microscopy part accepts OME-TIFF, OME-Zarr, PNG and TIFF, not DICOM whole-slide images [R: `bids-specification` at `f9d3b8a`]. BEP025 (MIDS), a clinical-imaging extension, was dropped from consideration. BEP019 (DICOM metadata) was closed in favor of possible direct DICOM support, that is, issue #1552 and PR #1551. BEP024 (CT) has been a draft document since 2018, with no pull request [R: the BIDS website's lists of extension proposals]. This review found nothing saying that FDA expects or accepts BIDS, and this note does not imply it.

| Option | Verdict |
|---|---|
| DICOM is the store; BIDS is a derived view for the modalities BIDS defines (brain MR, PET) | Adopt |
| BIDS conventions for describing a dataset and packaging the outputs of a run, with BIDS-Prov for the record | Adopt, noting that BIDS-Prov is not merged |
| DICOM files inside a BIDS layout (PR #1551) | Worth pursuing in BIDS; HARBOR should not wait on it |

A sentence the data chapter could adopt [P]:

> Images that arrive as DICOM rest as DICOM. An application may derive a view in another layout, such as BIDS for brain MR and PET. A view is an output: it has a run record, names its source by identifier and digest, and can be deleted and made again. A collection published only in a research format, such as NIfTI in BIDS, is kept as published, with its source recorded. Slides in a vendor's format are converted to DICOM by a recorded run, and the hash of the original is kept. The outputs of a run are packaged as a dataset whose description and provenance follow BIDS and BIDS-Prov where those apply. We do not claim BIDS conformance for modalities BIDS does not define.

The fourth sentence is one possible answer to the ruling MVP 0001 asks for (`mvps/0001-public-td/README.adoc:211`); the search and the viewer would then need a path for such data.

`DatasetType: "study"`, in BIDS since 1.10.1, gives a wrapper with `sourcedata/`, raw BIDS and `derivatives/`, and DICOM under `sourcedata/` is conformant today [R].

One practical warning: by default `dcm2niix` leaves the study and series identifiers out of the files it writes beside each image. Its option `-ba o` keeps the identifiers, and also keeps time stamps [R: `dcm2niix` documentation and source]. A default conversion therefore breaks the line back to DICOM. HARBOR must set this explicitly, after de-identification has dealt with identifiers and dates.

"Harmonization" (`TENETS.adoc:20`) needs a definition. At least four things share the word: conversion of format, mapping of metadata terms, normalization of intensity or stain, and correction of scanner effects. The last two change pixels and are part of any pipeline that is evaluated. BIDS addresses only the first two.

### State of the BIDS proposals

- **PR #1551, a sketch of DICOM "file-format" support as a BEP** [R: branch read]. One file of about sixty lines from July 2023: a design note with motivation, pros and cons. It names ChRIS among prior work. It has no schema, no mapping of entities, and no rule for when a header and a sidecar disagree. It is an open draft with no BEP number. Reactions are mixed, and commenters raised concerns about vendor-specific tags, tool support and duplicating DICOM's own process [M]. A 2026 policy discussion (#2536) covers a draft guideline that would mark device-oriented formats, with DICOM as the example, "use with caution" [M].
- **Issue #1552** is a pointer to #1551 and carries no content of its own [M].
- **BEP028, BIDS-Prov.** The working repository's README says it is merged. It is not in the specification: the text is pull request #2099, an open draft, which had community review from 20 April to 1 May 2026 and was reported "down to steering" on 1 October 2026 [R: BIDS announcement and community call notes]. I could not confirm any later decision. The text in the working repository is out of date. HARBOR should cite BIDS-Prov as a proposal under review, at a pinned commit.

### Gaps in BIDS-Prov that matter here

Read from the branch of #2099 at `4045880` [R]; the first two were checked by converting a sample record to RDF [T].

1. The JSON-LD context spells `Atlocation` where the field is `AtLocation`, so the location is lost on conversion.
2. `Command`, the software `Version`, `OperatingSystem` and `AlternativeIdentifier` are not in the context, so the RDF graph loses the command line and the version.
3. No dedicated field holds a container digest. `AlternativeIdentifier` accepts any URI and could carry one by convention.
4. Only software can be an agent. There is no person, institution or site.
5. The usual identifier form, `bids::`, means "this dataset", and dataset names resolve only locally. Graphs from two Spokes would need rewriting to global identifiers before the Hub merges them. Other IRIs are permitted for activities and software, not for files and datasets.
6. No structured parameters (only the command string), no plan, and no record of invalidation.
7. Provenance "SHOULD not" include identifying data. HARBOR needs MUST NOT, and can say so in its own profile now.

### BIDS and other vocabularies

What exists [R, except as marked]:

- A dataset's own tables can link columns and levels to terms today, with `TermURL`. This is the working route for coded subgroup attributes now.
- The BIDS schema carries no identifier (IRI) or mapping on any term. About fifty metadata terms name their DICOM tag in prose ("Corresponds to DICOM Tag …"). Issue #1759 proposes holding that relation as data.
- PR #2350 models the structure of the schema in LinkML. It adds no mappings yet; LinkML has a natural place for them.
- Issue #2289 proposes a BEP on controlled vocabularies (sex, age, species and the like). Issue #1370 proposes JSON-LD for the dataset description. PR #1939 proposes a `ContextURI` that links identifiers such as a subject's to a naming authority, which is useful across sites; one maintainer worries about making BIDS too machine-oriented [M].
- NIDM-Terms holds hand-made JSON-LD copies of BIDS terms and looks stale [M]. neurobagel annotates `participants.tsv` with coded terms for cohort queries across sites, the closest existing analogue of HARBOR's search, and worth evaluating [M].
- BEP036 (PR #2123, open, changes requested) covers demographic and phenotypic tables. Its example has a `race` column; This review found no ethnicity or site column.

What to do [P]:

1. Give each term a stable identifier and typed relations to other vocabularies (exact, close, derived, with a unit conversion where units differ: BIDS `EchoTime` is in seconds and the DICOM attribute in milliseconds).
2. Generate everything from that one source: the DICOM-to-BIDS table, a JSON-LD context per release, LinkML mappings, a table `dcm2niix` can be tested against.
3. Keep JSON-LD out of users' files; publish the context and apply it from outside, as BIDS-Prov does.
4. Map only dataset-level terms to schema.org and Croissant.
5. Do not copy SNOMED or DICOM code lists into BIDS. Carry code, scheme and version, as `DeidentificationMethodCodeSequence` already does.

This is also the route by which the field names in FDA's `m3c` dictionaries could be tied to DICOM attributes and coded terms.

### Other standards, by where they fit [P]

| Concern | Recommended | In the repository today |
|---|---|---|
| Ingest | DICOMweb STOW-RS; a conformance statement for every Spoke; a content hash at arrival | STOW named; a load checksum proposed in MVP 0001 (`mvps/0001-public-td/mechanics.adoc:195`) |
| De-identification | DICOM PS3.15 Annex E with named options; the standard's own attributes set in each file; keyed mapping of identifiers kept at the site; the MIDI-B benchmark as a test set [M] | Cited for two options only |
| Results that return to images | DICOM SEG, and SR by template TID 1500; the `highdicom` library | `argus` writes SR; SEG deferred |
| Pathology | DICOM whole-slide imaging at rest; a rule for label images | In MVP 0002 only |
| Identifiers | DICOM UIDs after de-identification; SHA-256 for content; OCI digests for images and models; DOI for releases; ORCID and ROR for people and institutions | Proposed in MVP 0001 (`mvps/0001-public-td/mechanics.adoc:192-211`) and in the narrative; ORCID is a candidate in the identity chapter; no decision |
| Run record as exchanged | PROV; Workflow Run RO-Crate | PROV cited for a definition |
| Dataset description | BIDS `dataset_description.json`; Croissant for listings | Absent |
| Model | A model card; MONAI Bundle; signed weights in a format that does not execute code on loading | Absent |
| Evaluation | The MedPerf pattern | Absent |
| Audit log | FHIR AuditEvent, with the patterns of IHE's Basic Audit Log Patterns profile | Raised, not designed |
| Software supply chain | CycloneDX or SPDX bill of materials; signed images; digests only | "May include" |
| License and data use | Two fields: below | Free text |
| Federated search | Compare Beacon v2 (built for genomics), OHDSI and SHRINE in the M14 evaluation; look at neurobagel | Absent |

MVP 0001's own release, membership, reading and prediction records (`mvps/0001-public-td/mechanics.adoc:182-214`) are the best traceability text in the repository and should be mapped to these standards before they are built.

### License and data-use terms on HARBOR's objects [P]

Two separate fields. A *copyright license*, as an SPDX expression, says what may be copied. A *data-use condition* says what use the patients, the review board and the provider allow, as Data Use Ontology (DUO) codes with a reference to the agreement. A CC0 dataset can still carry limits from consent. Access is decided on the second.

| Object | Carrier | Rule |
|---|---|---|
| Application | SPDX expression in the image's `org.opencontainers.image.licenses` label and in the ChRIS descriptor; detail in the bill of materials; `REUSE.toml` in the source | The label covers everything in the image. Weights bundled in it are listed separately |
| Dataset | `REUSE.toml` and `LICENSES/` in the dataset; BIDS `License`; DUO codes; the agreement's identifier and expiry | Terms that are not SPDX get a `LicenseRef-` with the text. The REUSE tool skips symbolic links, and so locked annexed files: a blanket rule states their license, and `reuse lint` does not check them |
| Weights | A license file with the weights; the model card | Two facts are recorded: the license of the weights, and the set of terms of every training input and base model. Release needs a person's sign-off on that set |
| Results | Inherited through the provenance graph | The most restrictive input applies until reviewed |

DUO has no term specific to training a model or releasing its weights; its nearest, DUO:0000015, forbids methods development, such as developing software or algorithms [R: DUO term list]. HARBOR would need a small set of its own (may train, may release weights, may charge, may export derived images) and should offer it upstream.

Notes on this repository's own REUSE declarations are in appendix C.

## 5. Decisions to open

All of these should be *opened* in time for the architecture book, milestone M11, due in month 3, February 2027 (`management/schedule/README.adoc:11`, `:17`). They fall into two groups by when they must be *settled*. The next free number is 0024.

### Group A: before the `complete` profile and the catalog are built

Cheap now, because nothing depends on the answer yet.

| # | Decision or change | Where | Answers |
|---|---|---|---|
| A1 | Restore checksums, as content digests, to tenet 7; name PROV and BIDS beside DICOM in tenet 2; define "harmonization" | open decision [0001](../decisions/0001-adopt-tenets.adoc); glossary | H10 |
| A2 | Everything is identified by digest, and a tag is for display. The record of a run is exported when the run completes and survives deletion of the run; a withdrawal leaves a record of itself | new decision; execution, marketplace; reconcile with [0019](../decisions/0019-bootstrap.adoc) | C6, H1 |
| A3 | Where de-identification sits, which profile and options, how identifiers are mapped, what is done with slide label images, and the record written at ingest for a study that does not arrive through a run | new decision, extending [0010](../decisions/0010-orthanc-ingress.adoc) | C4, C5, H3 |
| A4 | Which standards carry data, results and provenance: DICOM at rest including slides, SEG and SR for results, BIDS as a derived view and as packaging, PROV for exchange with DataLad as the store; and what is done with data published only in another format | new decision; data chapter | C7, H2, H3, H4 |
| A5 | Which chapter owns logging and audit | security, or a new chapter | H13 |
| A6 | Leads for execution, federation, security and marketplace; chapters for provenance and visualization | project plan | H14 |
| A7 | A named contact at FDA's HARBOR team, and agreement on what HARBOR may offer to the toolkits | project plan | C1 |

### Group B: before the first training round that will be cited

Cheaper before training, and hard or impossible to recover after.

| # | Decision or change | Where | Answers |
|---|---|---|---|
| B1 | The register of each site's datasets with manifest hashes; partition roles; sequestered test data held at named Spokes; a ledger of what each model has seen; how the same patient at two sites is detected, or the limit stated | new decision; search | C3 |
| B2 | The record of a federated training run; its export as a criterion for choosing a framework; a complete record as a condition of release; control of model updates leaving a site | new decision; amend [0002](../decisions/0002-open-weight-release.adoc); replace `architecture/provenance/narrative.md:69`; security | C2, H11 |
| B3 | A minimum record every Spoke exports to the Hub; the cohort manifest split between Spoke and Hub | provenance, federation, search | C8, H9 |
| B4 | A chapter on validation and evidence: FDA's toolkits as ordinary applications; intake checks that flag and never silently drop; the record of a reference standard; suppression against subgroup reporting | new chapter, linked from `architecture/README.adoc:112`; add a regulatory risk to the risk assessment | C1, H5, H12 |
| B5 | Models as a listing type; license and data-use terms as two machine-readable fields; the license of released weights | marketplace; amend 0002 | H6, H7 |
| B6 | The audit log designed and running | the chapter named in A5 | H13 |

H8 concerns one MVP and is for its authors: record a version or hash of the external store's contents, and keep the fitted classifier.

The provenance narrative itself should take in the corrections of section 3 and add three parts: the record in standard terms, the record of federated training, and who vouches for the record.

## 6. Work in the standards and tools

Effort is working time for someone who knows the project, not calendar time, and no owners are assigned. Acceptance by a community adds to it. A new BIDS extension needs a statement of intent approved by the steering group before it gets a number, an example dataset, a schema change, public review, and final approval.

### Within three months

| # | Where | Deliverable | Effort | Depends on | Why |
|---|---|---|---|---|---|
| 1 | BIDS, PR #2099 | Help it merge: resolve outstanding change requests; send the `AtLocation` spelling as an erratum; offer the missing context terms without blocking on them | days | none | Everything else cites BIDS-Prov |
| 2 | BIDS, follow-up to #2099 | Person and organization agents; guidance on global identifiers; a digest for containers; MUST NOT for identifying data. With an example dataset | 1 to 2 weeks to draft | 1 | "For whom, at which site"; the Hub join. Filed separately so as not to reopen a reviewed text |
| 3 | BIDS, issue #1759 | DICOM tags as data in the schema, starting from the terms that already name their tag, with unit conversions and a generated table | 2 to 3 weeks of code; needs maintainers' agreement to a schema change first | none | Basis for any DICOM mapping and for #1551 |
| 4 | BIDS, PR #2576 | REUSE support in datasets | days | reviews | Machine-readable terms per dataset |
| 5 | BIDS, issue #2078 | A proposal for DUO terms on a dataset | about a week to draft | none | Data-use conditions |
| 6 | BIDS, PR #2123 and issue #2289 | Comment soon: ethnicity and site as coded columns, with how each was obtained | days | none | Subgroup reporting |
| 7 | New small tool | DataLad run record to PROV JSON-LD, then to BIDS-Prov, including inputs, container and times | 2 to 3 weeks | 1 as draft | Avoids a private HARBOR format. The extractor in `datalad-metalad` is dormant and omits inputs |
| 8 | ChRIS plugin | DICOM to BIDS for brain MR with lineage kept: remapped identifiers, a manifest, a provenance file | 2 to 3 weeks | A3; 1 as draft; preferably 7 | The first real view |
| 9 | HARBOR profile | A convention for a trained model, an evaluation result and a split, checked with the BIDS validator's `--schema` option, used in one prototype | 2 weeks | 1 as draft; B1 for the split | Needed for toolkit testing now; BIDS will want evidence before a proposal |
| 10 | BIDS, PR #1551 | State HARBOR's case in #2536; then rewrite the sketch around a normative DICOM-to-BIDS mapping, with DICOM admissible where it is the native format | 1 to 2 weeks | The comment: none, and best made while that discussion is open. The rewrite: 3 | Keeps the option open |
| 11 | DataLad | A public interface for records of work done elsewhere; `rerun` to report a skipped multi-parent run commit even when other commits were re-executed; discuss the MD5E default | small to medium | none | HARBOR depends on the first |
| 12 | ChRIS: `pfcon`, backend, `oxidicom` | Capture the image digest; paths without patient identifiers; deletion that keeps the record | medium | A2 | C6, H1 |
| 13 | ChRIS plugins | De-identification that sets the standard's attributes and maps identifiers stably; a per-round record from the Flower wrapper, starting from the Federated Learning RO-Crate profile | medium | A3, B2 | C2, C5 |
| 14 | FDA toolkits, by agreement with their authors | A coded metadata dictionary for `m3c` | medium | A7 | C1 |
| 15 | FDA toolkits, by agreement with their authors | A common result format; grouping by patient in splitting; REUSE on the pattern of `DataPath` PR #3 | medium | A7, B4 | C1 |

If only three can be done: for HARBOR's own needs, 12, 7 and 9, with 13 required before any real patient data are used; within BIDS, 1, 2 and 3.

### Longer

| Deliverable | Effort | Note |
|---|---|---|
| A DICOM format and mapping BEP, with examples and an external validator | 4 to 8 months part time | Success is uncertain |
| CT in BIDS (BEP024) | 3 to 6 months | Needs a lead; the most tractable clinical modality |
| DICOM whole-slide images and a specimen hierarchy in BIDS microscopy | 4 to 8 months | Needs pathologists |
| A BIDS proposal for models and evaluation results | 6 to 12 months | After item 9 has been used |
| Linked-data outputs of each BIDS release: a JSON-LD context, LinkML mappings, a Croissant export | 2 to 3 months | Builds on item 3; could build on the LinkML work begun in PR #2350 |
| DUO terms for training and for release of weights | small | Offered upstream |
| Per-round, per-site records in the Federated Learning RO-Crate profile | medium | Offered upstream |

### How to represent things now [P]

BIDS defines no file name for weights, model cards, splits or metric tables. Until a profile exists these are derivatives that do not conform, which BIDS permits under `derivatives/`.

- **A trained model:** a derivative dataset holding the weights as the framework wrote them, a model card, the split, and a provenance file. Its `dataset_description.json` sets `DatasetType` to `derivative`, names the sources and their versions in `SourceDatasets`, and fills `GeneratedBy`, which BIDS then requires.
- **An evaluation:** one derivative per tool version, model version and test set, holding the tool's output unchanged, a table of metrics with intervals and subgroups, and one activity record naming the three digests. Case-level outputs stay at the Spoke.
- **A split:** a table keyed by participant with the role, the site, the method, the seed and the date it was frozen. Always by patient.
- **Sequestered data:** a separate dataset with its own access control, never a column in a shared file. Only the digest of its manifest is published, dated before training.
- **Sites:** one dataset per site. The Hub holds a dataset of type `study` that names each by `DatasetLinks`. `DatasetLinks` has no version, so each is pinned through `SourceDatasets` with a `Version`, or as a DataLad subdataset.

## 7. Open questions for the team and for FDA

1. Will FDA staff evaluate models inside HARBOR, or do the toolkits serve providers and developers who then file in the ordinary way? Who is expected to file?
2. When are the first-phase toolkits due, and in what form will their inputs and outputs be specified?
3. Which Spokes, if any, can be reserved for testing only?
4. May a Spoke provide protected detail directly to FDA when suppression would otherwise hide a subgroup?
5. Which federated learning framework is intended, and does the Flower wrapper in the ChRIS catalog reflect a choice?
6. Does the database of job records survive the removal of a cluster?
7. Under which license will the month-18 foundation model be released, and do the terms of its training data and of any base model allow that?

## Appendix A. Sections that bear on these subjects

Standing: *ruled* (a decided record), *proposed*, *open*, *narrative* (argument only), *built*, *not built*, *context* (a remark or survey), *milestone* (from the payment schedule), *superseded*.

### DICOM and data handling

| Where | What it says | Standing |
|---|---|---|
| `TENETS.adoc:16` | The team "favors open standards such as DICOM and DICOMweb for imaging, FHIR for clinical data exchange, and OCI". | proposed (0001 open) |
| `TENETS.adoc:20` | Ingestion, de-identification and harmonization are applications. | proposed |
| `contrib/original-tenets.adoc:23` | Earlier wording: "Data rests as DICOM, DICOM-WSI and FHIR". | superseded |
| `decisions/0006-chris-profiles.adoc:30` | The `complete` profile adds Orthanc, pfdcm and oxidicom. | ruled, not built |
| `decisions/0010-orthanc-ingress.adoc:29` | Studies from outside enter over HTTPS through porter, then Orthanc, oxidicom and CUBE. | ruled, not built |
| `architecture/data/README.adoc:23`, `:35-37` | Storage formats, consistent representation, recognizing a study held elsewhere, and what may be cached are to be specified. | open |
| `architecture/security/README.adoc:19`; `architecture/security/narrative.md:41` | De-identification conditions; "No mechanism is designed". | open |
| `architecture/visualization/narrative.md:15`, `:35`, `:47`, `:59` | "Original" is the study after de-identification; reduced DICOM copies get new identifiers; marks are written as DICOM SR. | narrative |
| `mvps/0001-public-td/gaps.adoc:42` | The survey found no application described as writing DICOM SEG. | context |
| `mvps/0002-basic-prototype/in-detail.adoc:103-104` | Slides are converted to DICOM by a suggested plugin and de-identified by Google's Healthcare API. | proposed in an MVP |

### BIDS, NIfTI and conversion

| Where | What it says | Standing |
|---|---|---|
| `mvps/0001-public-td/datasets-and-apps.adoc:133` | The only mention of BIDS: OpenNeuro accepts only BIDS, which is why some brain sets are NIfTI. | context |
| `mvps/0001-public-td/datasets-and-apps.adoc:17` | Requirement: "DICOM as published". | proposed in an MVP |
| `mvps/0001-public-td/datasets-and-apps.adoc:173`; `mvps/0001-public-td/README.adoc:211` | The brain pairing asks for a ruling on the DICOM requirement. | open, no decision record |
| `mvps/0001-public-td/datasets-and-apps.adoc:145`, `:160` | A published pipeline runs DICOM through `pl-dcm2niix`; `pl-monai_spleenseg` takes NIfTI. | context |

### DataLad and provenance

| Where | What it says | Standing |
|---|---|---|
| `TENETS.adoc:12` | The Hub keeps "run records, and provenance". | proposed |
| `TENETS.adoc:36` | Tenet 7: each output traces to inputs, software and parameters. | proposed |
| `contrib/original-tenets.adoc:35` | Earlier wording included "checksums" and regeneration of a lost output. | superseded |
| `architecture/README.adoc:40` | "Every result has a record." | proposed |
| `architecture/execution/README.adoc:21`, `:25-27` | What a run records; digest or tag; what remains after withdrawal; how the Hub records a Spoke's failure. | open |
| `architecture/provenance/narrative.md` | The whole file. Key lines: `:7` spine, `:33` keys, `:45` the mapping from ChRIS to DataLad, `:49` the Hub join, `:51` what must not leave, `:65` integrity against erasure, `:69` model provenance left out, `:81` audit assigned to security. | narrative |
| `decisions/0021-cluster-file-store.adoc:32-34` | Files on a shared NFS tree, linked and not copied. | ruled, not yet run on a real cloud |
| `architecture/security/narrative.md:59`; `architecture/README.adoc:112` | "Logging and audit are not designed"; no chapter. | open |

### Federated training, models and evidence

| Where | What it says | Standing |
|---|---|---|
| `architecture/execution/README.adoc:19`; `architecture/federation/README.adoc:21` | One sentence each on a federated training job. | open |
| `decisions/0002-open-weight-release.adoc:14-22` | Weights can reveal training data; three release options; M155 at month 18. | open |
| `mvps/0001-public-td/mechanics.adoc:182-214` | Release, membership, reading and prediction records; the prediction names image, conversion, container and checkpoint by digest. | proposed in an MVP |
| `mvps/0002-basic-prototype/in-detail.adoc:162`, `:175` | `pl-probe` records its split and seed. | proposed in an MVP |
| `TENETS.adoc:32` | Tenet 6: every capability ships with a named test set, expected and actual results. | proposed |
| `architecture/marketplace/README.adoc:9`, `:19`, `:25` | A listing is an application or a dataset; an SBOM "may" be evidence; tag or digest is open. | open |
| `mvps/0001-public-td/mechanics.adoc:66` | Milestone 6.4.2 asks for a "full app software bill of materials". | milestone |

### Licensing

| Where | What it says | Standing |
|---|---|---|
| `REUSE.toml`, `.github/workflows/reuse.yml` | This repository follows REUSE: CC BY 4.0 for documents, MIT for code. | built |
| `mvps/0001-public-td/datasets-and-apps.adoc:23`, `:41-87` | A collection's license must permit redistribution; licenses are listed as text, not as SPDX identifiers. | proposed in an MVP |
| `mvps/0001-public-td/mechanics.adoc:168`, `:193` | Terms are shown on every exported result; license is a field of a release. | proposed in an MVP |

## Appendix B. FDA's toolkits for HARBOR

From the index at <https://github.com/DIDSR/HARBOR> (`ee8a6f3`) and a reading of each prototype [R]. The last column describes the prototype today, not the eventual deliverable.

| Phase | Toolkit | Prototype | FDA's description, shortened | Reads today |
|---|---|---|---|---|
| 1 | DCard-q | `histoart`, `mammoqc` | Detects image artifacts in mammography and slides | PNG patches; folders of DICOM or PNG |
| 1 | DCard-d | `m3c` | Completeness, coverage and consistency of a provider's data at ingest | A metadata table and a dictionary of field names |
| 1 | DRep-b | `dart` | Similarity of metadata distributions between datasets | Row-level metadata of two datasets |
| 2 | COMPASS | coming | Recommends data characteristics and testing protocols | (planned) |
| 2 | MIC-MET Tree | `MIC_MET_Tree` | Guides the choice of performance metrics | Answers to questions |
| 2 | DCard-c | `datacard` | Structured reports of dataset and cohort characteristics | No code published yet |
| 2 | SynAPSE | `histogen` | Generates synthetic images | A mask file |
| 2 | DPath | `DataPath` | Prepares slides: normalization, registration, patches | SVS and TIFF slides, CSV |
| 3 | ValidPath | `validpath` | ROC, AUC and binary metrics with intervals | A spreadsheet of truth and scores; slides |
| 3 | iMRMC | `iMRMC` | Analysis of multi-reader, multi-case studies | A table of reader, case, modality, score |
| 3 | DRep-r | in progress | Finds subgroups at risk of biased performance | (planned) |
| 3 | DRep-g | `DRAGen` | Assesses generalizability of a model | Images and a model |
| 3 | Re3D | coming | Advises on reuse of test datasets across versions | (planned) |
| 3 | DDrift | coming | Monitors deployed models for data drift | (planned) |

`LCD_CT` (low-contrast detectability on CT phantom scans) and `ScoreCard` (scoring of synthetic datasets) are DIDSR tools that are not on this list.

## Appendix C. REUSE declarations in this repository

`reuse lint` passes [T]. Three points would make the declarations correct as well as complete [R]:

1. `templates/html/latex-paper.css` embeds four CMU Serif fonts, whose name tables state the SIL Open Font License 1.1, and is declared MIT.
2. `mvps/0002-basic-prototype/figures/harbor-components.png` shows Red Hat, OpenShift and ChRIS logos and is declared CC BY 4.0.
3. The catch-all `path = "**"` (`REUSE.toml:8`) means a new third-party file passes without a label. Listing the known directories in its place would let the check notice a new top-level path.

## Appendix D. Terms

- **BEP**: BIDS Extension Proposal, the route by which BIDS grows.
- **BIDS-Prov**: BEP028, a proposal to record provenance in BIDS datasets using W3C PROV.
- **Croissant**: a format from MLCommons for describing machine-learning datasets.
- **CUBE, porter, stratus**: parts of ChRIS and of the HARBOR deployment; see `docs/glossary.adoc`. **oxidicom** receives DICOM into ChRIS (`decisions/0006-chris-profiles.adoc:30`); **pfcon** is the ChRIS service that starts an application's container.
- **Beacon, OHDSI, SHRINE**: existing systems for asking several sites how many records match a query.
- **CycloneDX**: a format for a software bill of materials.
- **FHIR**: a standard for exchanging clinical data.
- **HIPAA**: the US law whose privacy rule governs de-identification of health data.
- **MedPerf**: an MLCommons platform for evaluating models at the sites that hold the data.
- **MIDI-B**: a public benchmark for DICOM de-identification.
- **PS3.15 Annex E**: the part of the DICOM standard that defines de-identification profiles and options.
- **ReproMan**: a tool from the ReproNim project that runs analyses on remote resources and records them with DataLad.
- **SNOMED**: a coded clinical terminology.
- **Digest**: a hash that identifies exact content, such as a container image.
- **DUO**: the Data Use Ontology, coded terms for permitted uses of data.
- **IRI**: a global identifier in the form of a web address.
- **JSON-LD, RDF**: ways to write linked data; **LinkML**: a language for describing data schemas with links to vocabularies.
- **M11, M14, M155**: payment milestones of the project schedule.
- **MONAI Bundle**: a packaging convention for trained imaging models.
- **OSEL, DIDSR**: FDA's Office of Science and Engineering Laboratories and its Division of Imaging, Diagnostics and Software Reliability.
- **PROV**: the W3C model of provenance: entities, activities, agents.
- **REUSE, SPDX**: a convention for declaring licenses file by file, and the standard identifiers it uses.
- **RO-Crate**: a way to package research outputs with a metadata file; Workflow Run RO-Crate describes runs.
- **RSTk**: Regulatory Science Toolkit, FDA's name for its HARBOR tools.
- **SBOM**: software bill of materials.
- **SEG, SR, TID 1500**: DICOM objects for segmentations and structured reports, and the template for measurement reports.
- **STOW-RS**: the DICOMweb service for storing studies.
- **UID**: a DICOM unique identifier of a study, series or image.
- **WSI**: whole-slide image, in pathology.

## Sources opened

HARBOR repository at `ed90bc4`. `DIDSR/HARBOR` at `ee8a6f3` and the prototype repositories it links. `bids-standard/bids-specification` at `f9d3b8a`, with the branches of PR #1551 and PR #2099 (`4045880`). `bids-standard/BEP028_BIDSprov` at `162bea5`. DataLad at `2a0fecc`, `datalad-container` at `60852e9`, ReproMan. ChRIS backend at `2d76ecc`, `pfcon` at `ff16163`, `oxidicom` at `728448d`. `FNNDSC/chris-plugins` at `177e77e9`. MedPerf, Flower, NVIDIA FLARE and OpenFL sources. FDA guidance documents and catalog pages on fda.gov. DICOM PS3.15 Annex E. REUSE specification 3.3. Wagner and others, "FAIRly big", Scientific Data, 2022.
