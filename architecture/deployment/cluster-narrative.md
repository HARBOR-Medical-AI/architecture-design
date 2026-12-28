# Building a cluster and putting ChRIS on it: narrative

Status: not approved. Template: paper.

## Spine

- One tool builds an OpenShift cluster on a cloud and puts ChRIS on it, in a fixed order of recorded steps.
- The whole process is written down, with one script.
- Another operator can repeat it and know what to expect at each step.

## Reader

- An operator about to stand up a Trusted Domain on a cluster: wants to know what happens, what is asked of them, where money starts, what to expect at each step.
- An engineer who has installed OpenShift by hand or with another harness: wants to compare the order of work.

## Words

- Trusted Domain: a ChRIS with what it stands on.
- Foundation: what is built for a ChRIS to stand on.
- Cluster: an OpenShift cluster, the foundation built here.
- Control plane: the machines that run the cluster itself.
- Worker: a machine that runs what is deployed on the cluster.
- Day-2 worker: a worker added after the cluster is installed.
- Stack: cloud resources planned, applied and destroyed together.
- Installer: Red Hat's Assisted Installer.
- Step: one recorded unit of the build.
- Phase: deploy, seed or smoke, the three parts of installing ChRIS.
- Kept: left standing on purpose by a teardown.

## Arc

### Abstract

- A HARBOR site on a cluster needs an OpenShift cluster and ChRIS on it; by hand that is three places, strict order, long waits.
- One tool builds both from one script, in recorded steps, asking before it bills.
- Shown on Oracle Cloud, the first cut of a uniform process for all target clouds.
- Results from one clean run; other clouds not yet.

### Introduction

- Task: a HARBOR site on a cluster needs an OpenShift cluster and ChRIS on it; this piece walks through both, start to finish.
- Why: by hand it is three places, strict order, long waits, and a small team with many sites cannot do each one.
- Aim: one uniform build and deploy process for all target public clouds; Oracle Cloud is the first cut. [source: mise stratus.adoc D1]
- Before: our harness `harbor-oci`, which proved the build once; the vendor guides followed by hand; the usual chain of `terraform`, installer, `helm`, `ansible`. [source: mise stratus.adoc, "What exists: harbor-oci"; Red Hat Assisted Installer guide; Oracle OpenShift on OCI guide; deployment chapter]
- Closest alternative: OpenShift as a hosted and managed cloud service, from Red Hat and the cloud providers. [source: Red Hat Cloud Services page]
- New: one tool, steps written once with a driver per cloud, every step recorded, one replayable script, asks before it bills. [source: mise steps.ts; stratus.adoc D1; script awaited]

### Methods

- Case: one basic cluster (one control-plane machine, two workers) on Oracle Cloud with one ChRIS, in two acts, build then install. [source: decision 0020; mise steps.ts; stratus.adoc D18 amendment]
- Before anything bills: `compartment`, `preflight`, `cluster`, `iso`, `infra-plan`; then the run stops and asks the operator to accept the cost. [source: mise steps.ts]
- Machines to installed cluster: `infra-apply`, `files`, `dns`, `manifests`, `hosts`, `run`, `postinstall`. [source: mise steps.ts; stratus.adoc D19]
- Workers and checks: `workers` joins them after the install and asks about cost again; `verify` runs ten checks, eleven with a file store. [source: mise workers.ts, verify.ts]
- ChRIS: `chris deploy <name> --on <cluster>` in three phases, deploy, seed, smoke; the host needs `helm`, `kubectl`, `uv` for this act only. [source: mise kube/chris.ts; deployment chapter]
- Teardown removes what `stratus` built and keeps the file system. [source: mise teardown.ts; stratus.adoc D19]
- Figure (central): the build in order, 14 steps in groups, where it stops to ask, from which step money is spent, then ChRIS's three phases.
- Figure: what runs where, five places (operator, `stratus` host, cloud's stack service, Red Hat's installer, the cluster) and what crosses between.
- Figure: what survives a teardown, and the rebuild that mounts the kept file system again.
- Figure: console screenshots of the build, an exception to the house form.

### Results

- Reports one clean run only: start to finish from the script, no intervention.
- Not run: no clean run exists yet; until it does, Results says what will be shown and nothing else.
- Listing: the complete `mise` script as it ran, with its revision, read line by line. [source: needed, awaited from mise]
- Table: time per step and phase, and the total to a ChRIS that passes its smoke tests. [source: needed, run record awaited]
- Session: the plan and cost question, the install finishing, `verify`'s checks, the smoke tests passing. [source: needed, run record awaited]
- Cost of the run is not reported.

### Discussion

- Did it achieve its aim: answered from the clean run. [source: needed]
- What broke on the way to a clean run, and what each failure taught. [source: needed, run record awaited]
- Not the decided design yet: the run gives the ChRIS server a public route; decision 0022 says none, through the entry service, which does not run on a cluster. [source: mise stratus.adoc D20; decision 0022]
- Limits: one cloud, one account, one region, one operator, one cluster size; uniform across clouds is an aim, not a result, and no second driver is written until a second cloud is real. [source: mise stratus.adoc D1]
- Secrets and trust: credentials stay on the `stratus` host; what crosses to Red Hat's hosted installer; what a site must accept. [source: mise steps.ts; stratus.adoc D8]

### Conclusion

- A cluster and a ChRIS on it are built by one tool from one script, in recorded steps, asking before it bills.
- Shown on one cloud.
- Next: the same script on a second cloud.

## Outside

- Cluster sizes and their cost → sizing supplement.
- The target contract → contract supplement.
- State of each feature → status supplement.
- ChRIS on a virtual machine → deployment chapter, Listing 2.
- Why `stratus` exists, and how it sits beside `terraform`, `helm`, `ansible` → deployment chapter.
- Upgrade, backup, recovery, registering the site with the Hub → not covered anywhere yet.

## Voice and length

- A walkthrough, plain and exact; a step is said by what it does to the cloud, not by function names.
- Measured times with their date, or none.
- As long as needed; no page limit.

## Sources

- mise steps.ts, workers.ts, verify.ts, teardown.ts: HARBOR-Medical-AI/mise, `packages/stratus/src/cluster/`, at `09338da`. To add.
- mise kube/chris.ts: HARBOR-Medical-AI/mise, `packages/stratus/src/kube/chris.ts`. To add (in PR 32 as `miseChrisOnCluster`).
- mise stratus.adoc (D1, D8, D18 amendment, D19, D20, "What exists: harbor-oci"): `docs/stratus.adoc`. In bibliography as `miseStratus`, at an older revision.
- Decisions 0020, 0021, 0022: this repository.
- Deployment chapter: this repository.
- Red Hat Assisted Installer guide, "Expanding the cluster". To add.
- Oracle, OpenShift on OCI, "Adding nodes". To add.
- Red Hat Cloud Services page: https://www.redhat.com/en/technologies/cloud-computing/openshift/cloud-services. To add.
- Run record of the clean run. Awaited from mise.
- The complete script. Awaited from mise.
