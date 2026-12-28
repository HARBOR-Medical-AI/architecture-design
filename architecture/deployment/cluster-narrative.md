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

- A HARBOR site on a cluster needs two things built: an OpenShift cluster, and ChRIS on top of it.
- This piece walks through building both, start to finish.
- By hand: three places (cloud console, Red Hat's installer, the cluster), strict order, long waits; a missed step shows an hour later.
- Small team, many sites: nobody can do each by hand.
- Aim: one uniform build and deploy process for all target public clouds.
- Oracle Cloud is the first cut.
- Before: `harbor-oci`, our earlier harness, proved the build on Oracle Cloud once; `stratus` takes its order and waits from it. [source: mise stratus.adoc, "What exists: harbor-oci"]
- Before: the vendor documents, followed by hand. [source: Red Hat Assisted Installer guide; Oracle OpenShift on OCI guide]
- Before: the usual chain of `terraform`, an installer, `helm`, ordered by `ansible`. [source: deployment chapter, Introduction]
- Closest alternative: OpenShift as a hosted and managed cloud service, from Red Hat and the cloud providers. [source: Red Hat Cloud Services page]
- New: one tool drives the cloud, the installer and the cluster. [source: mise steps.ts]
- New: every step recorded; a failure resumes where it stopped. [source: mise steps.ts]
- New: the whole deployment is one script, replayable. [source: needed, script awaited]
- New: steps written once, a driver per cloud carries that cloud's detail. [source: mise stratus.adoc D1]
- New: operator sees plan and cost, is asked before anything bills. [source: mise steps.ts]

### Methods

- Case followed: one cluster of the basic size (one control-plane machine, two workers) on Oracle Cloud, with one ChRIS. [source: decision 0020]
- Two acts: build the cluster, then install ChRIS; each has its own record and its own question. [source: mise steps.ts; stratus.adoc D18 amendment]
- Group 1, before anything bills: `compartment`, `preflight`, `cluster`, `iso`, `infra-plan`. [source: mise steps.ts]
- Group 2, the question: run stops before `infra-apply` until the operator accepts the cost. [source: mise steps.ts]
- Group 3, machines to installed cluster: `infra-apply`, `files`, `dns`, `manifests`, `hosts`, `run`, `postinstall`. [source: mise steps.ts; stratus.adoc D19]
- Group 4, workers and checks: `workers` joins them after the install and asks again about cost; `verify` runs ten checks, eleven with a file store. [source: mise workers.ts, verify.ts]
- Group 5, ChRIS: `chris deploy <name> --on <cluster>` in three phases, deploy, seed, smoke. [source: mise kube/chris.ts]
- Host needs `helm`, `kubectl`, `uv` for group 5 only. [source: deployment chapter, "Programs the stratus host must have"]
- Close: teardown removes what `stratus` built; the file system is kept. [source: mise teardown.ts; stratus.adoc D19]
- Figure (central): the build in order, 14 steps in five groups, where the run stops to ask, from which step money is spent, then ChRIS's three phases.
- Figure: what runs where, five places (operator, `stratus` host, cloud's stack service, Red Hat's installer, the cluster) with what crosses between.
- Figure: what survives a teardown, the cluster's place removed, the file system beside it kept, the rebuild that mounts it again.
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
- Limits: one cloud, one account, one region, one operator, one cluster size; uniform across clouds is an aim, not a result.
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
