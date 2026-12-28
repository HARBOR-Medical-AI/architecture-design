# Deployment supplement, building a cluster and putting ChRIS on it: narrative

This file is the story of a supplement to the deployment chapter, to be written as `cluster.adoc` in this directory. It is a first spine and Rudolph Pienaar has not approved it. No prose is written until he does. The supplement follows one deployment from an empty cloud account to a ChRIS that answers on an OpenShift cluster, step by step, with figures, and ends with the complete `mise` script that does it.

## Spine

The chapter says that a cluster is built by one tool in a fixed order of steps and that ChRIS is then installed on it by a separate command. It says so in two paragraphs. This supplement shows the whole of it. A reader sees each step, what it asks of the cloud and of Red Hat's installer, where money starts to be spent and what the operator is asked before it does, how long each part took on a real cloud, what is left standing after a teardown, and the script that repeats the deployment. The claim is narrow: the process is written down completely enough that someone else could run it and know what to expect at each step.

## Reader

An operator who is about to stand up a Trusted Domain on a cluster and wants to know what will happen before pressing the key that starts it. A second reader is the engineer who has installed OpenShift by hand or with another harness and wants to compare the order of work. Neither is assumed to know `stratus`. Both are assumed to have read the chapter, or to be willing to.

## Words

Cluster: an OpenShift cluster, the foundation this supplement builds. Control plane: the machines that run the cluster itself. Worker: a machine that runs what is deployed on the cluster. Day-2 worker: a worker added after the cluster is installed. Stack: a set of cloud resources planned, applied and destroyed together by the cloud's own service. Installer: Red Hat's Assisted Installer, a hosted service that installs OpenShift on machines that boot its discovery image. Step: one named unit of the build, recorded as done or not. Phase: one of the three parts of installing ChRIS: deploy, seed and smoke. Tier: the level of permission a command runs under; the steps that write need a higher one than the steps that read. Kept: left standing on purpose by a teardown.

## Arc

### What is deployed

1. The thing built. One OpenShift cluster on Oracle Cloud, of the basic size from decision 0020 (one control-plane machine and two workers), with a file store that many nodes can mount at once (decision 0021), and one ChRIS on it from the ChRIS chart. The supplement states the versions the run used: OpenShift, the chart, CUBE and pfcon. Sources: decisions 0020 and 0021; `mise` `docs/stratus.adoc` D19; the run record (awaited).

2. Two acts, not one. Building the cluster ends at a checked cluster. Installing ChRIS is a second command with its own record, its own name and its own question. A failure in either resumes where it stopped and repeats nothing the cloud already holds. Sources: `mise` `packages/stratus/src/cluster/steps.ts` (`BUILD_STEPS`, the file header); `docs/stratus.adoc`, D18 amendment.

3. What the host needs before it starts. The programs of the chapter's section "Programs the `stratus` host must have", stated again here in one sentence with a pointer, because this is where an operator will look.

### Where each part runs

4. Five places. The operator's browser or terminal; the host where `stratus` runs, which holds the record, the credentials and the cluster's secrets; the cloud's own service that plans and applies a stack; Red Hat's installer; and the cluster itself once it exists. Figure 1 draws them and labels each arrow with what crosses it. The point for a reader who cares about security: the kubeconfig and the administrator's password are saved on the `stratus` host and nowhere else, and the link to the discovery image is treated as a secret because it opens the image to anyone who holds it. Sources: `steps.ts` (`iso` and `run` steps); `docs/stratus.adoc` D8 and D19 ("What the tenancy keeps of a cluster").

### The build, step by step

5. The fourteen steps in order, as a table and as Figure 2: `compartment`, `preflight`, `cluster`, `iso`, `infra-plan`, `infra-apply`, `files`, `dns`, `manifests`, `hosts`, `run`, `postinstall`, `workers`, `verify`. For each: what it does in one sentence, which of the five places does the work, what it records for later steps, and whether it bills. Source: `steps.ts`, `STEP_WORK`.

6. Before anything bills. `compartment` finds or makes a place in the account for the cluster. `preflight` runs the cloud's checks and stops the build if any fails. `cluster` registers the cluster with the installer and fixes its version and the size of its control plane. `iso` fetches the installer's discovery image and stores it in the cloud behind a link. `infra-plan` asks the cloud what it would create and refuses to go on if the plan would change or destroy anything that exists. Nothing has been charged at this point. Source: `steps.ts`.

7. The question. The run stops by itself before `infra-apply`, the first step that bills, until the operator has accepted the cost, and only a build started in the foreground can ask. It stops a second time before `workers`, which bills for the added machines. The supplement shows the question as the operator sees it. Source: `steps.ts` (`FIRST_BILLING_STEP`, `WORKERS_STEP`). A screenshot or transcript of the question is awaited from the run.

8. From machines to an installed cluster. `infra-apply` creates the network, the load balancers and the control-plane machines, which boot the discovery image. `files` makes the file store in two stacks with two lifetimes. `dns` writes the cluster's names. `manifests` sends the installer the cloud's own manifests. `hosts` waits, for up to 45 minutes, until every machine has registered with the installer and passed its checks. `run` starts the install once, follows it for up to 120 minutes, and saves the cluster's credentials on the host when it finishes. `postinstall` makes the storage class for the file store. Sources: `steps.ts`; `docs/stratus.adoc` D19.

9. Why the workers come afterwards. The installer refuses workers beside a single control-plane machine at install time, so the workers of a cluster with one control-plane machine join an installed cluster. The same path adds workers to any cluster later. A joining machine asks the cluster for two certificates and nothing in the cluster approves them, so the step approves them itself, for its own machines by name and for no others. A reader who has added a node by hand will recognize the two approvals. Sources: `mise` `packages/stratus/src/cluster/workers.ts` (file header, with Red Hat's and Oracle's documents it cites).

10. The checks. `verify` runs ten checks on a cluster and an eleventh where there is a file store. Nine only read. Two write a small claim and delete it again, to prove that storage works. A new cluster is given 30 minutes to settle, because its own services go on starting after the installer reports that it is done. The supplement lists the checks by name. Source: `mise` `packages/stratus/src/cluster/verify.ts`.

### ChRIS on the cluster

11. Three phases. `chris deploy <name> --on <cluster>` runs deploy, seed and smoke, each recorded, so a failure resumes at its phase. Deploy installs the chart with `helm`, onto a volume made ahead of time over the kept file system. Seed makes the users. Smoke installs a set of tests on the host and runs them against the new ChRIS. The first deploy asks before it starts. Sources: `mise` `packages/stratus/src/kube/chris.ts`; `docs/stratus.adoc` D18 amendment and D19.

12. Where the pods run. Because the file store can be mounted from any node, nothing is pinned: the ChRIS server, the service that runs analyses and every analysis land on any worker. On a cluster without such storage everything that touches the files is held to one node. The supplement states this as the reason decision 0021 requires the storage. Source: `docs/stratus.adoc` D19.

13. The address, and what is not yet right. At the cited revision the deploy gives the ChRIS server a public route of its own and can fetch a certificate for it. Decision 0022 rules that the server has no public route and that a site is reached through its entry service, which does not yet run on a cluster. The supplement says what the run did and that it is not the decided design. Sources: `docs/stratus.adoc` D20 and its note of 2026-12-13; decision 0022.

### What a teardown leaves

14. Removed and kept. A teardown removes what this `stratus` built and nothing else: the workers' stacks first, then the cluster's stack, its names, the discovery image, the volumes the cluster made for its claims, and the installer's record. The file system is kept on purpose, in a place of its own beside the cluster's, so a rebuild of the same name mounts the same files again. It goes only when the teardown is asked for all of it. Figure 3 draws the two lifetimes. Sources: `mise` `packages/stratus/src/cluster/teardown.ts`; `docs/stratus.adoc` D19 ("What a teardown keeps").

### What the run showed

15. Left open until the run ends. A table of each step with its measured time and outcome, the total from the first step to a ChRIS that passes its smoke tests, what was charged, and what failed on the way and how it was put right. Known on 2026-12-27, from the session working on `mise`, and not yet in a record that can be cited: the steps from `compartment` to `postinstall` have run on a real cloud; OpenShift 4.22.25 installed with one control-plane machine, and the install itself took about 27 minutes; the first run of `workers` failed at its plan and a fix is built and not yet run; `verify` and all of ChRIS on the cluster have not run. None of this goes into the supplement until it is in a committed record with a revision.

16. What the run does not show. One account, one region, one operator, one size of cluster. No second cloud. No cluster of the compact or standard size. No `complete` profile. No entry service on the cluster.

### The script

17. The complete script, as a listing, exactly as it ran from start to finish, with its revision, and a line-by-line reading in the manner of the chapter's Listing 2. It does not exist yet in a form that has run from start to finish. The supplement does not carry a script written by hand for the purpose.

## Figures

All three in the house form: HTML source and PNG in `architecture/deployment/figures/`, solid outlines for what has run on a real cloud, dashed for what is built and not yet run. The outlines of the `workers`, `verify` and ChRIS parts stay dashed until the run reports them.

Figure 1, what runs where. Five boxes for the five places of point 4, with labeled arrows: commands in, plans and applies to the cloud's service, the discovery image from the installer to the cloud, machines registering with the installer, credentials back to the host, and `helm`, `kubectl` and the smoke tests from the host to the cluster.

Figure 2, the build in order. The fourteen steps left to right in a band, grouped as in points 6, 8, 9 and 10. Two marks on the band where the run stops to ask. A line under the band showing from which step money is spent. The three phases of the ChRIS deploy follow as a second, shorter band with its own question.

Figure 3, what survives a teardown. Two regions: the cluster's own place, removed, and the place beside it that holds the file system, kept. An arrow for the rebuild that mounts the kept file system again.

Whether screenshots of the web console are wanted here, as in the `pf_build` chapter, is not decided.

## Outside this supplement

Sizes and their costs: the sizing supplement. The target contract: the contract supplement. The state of each feature: the status supplement. A ChRIS on a virtual machine: the chapter's Listing 2. Why `stratus` exists and how it sits beside `terraform`, `helm` and `ansible`: the chapter. Upgrading, backup and recovery of a running ChRIS: not covered anywhere yet.

## Not decided

Whether this is a supplement of the deployment chapter, as drafted here, or a section of the chapter itself. A supplement keeps the chapter at the length of a paper; a section puts the account where a first reader will meet it.

Whether Oracle's and Red Hat's services are named in the figures. The chapter names both in its text.

Whether the measured cost of the run is published.

## Voice

Plain and exact. A step is described by what it does to the cloud, not by the name of the function that does it. Times are measured times with their date, or they are absent. Anything that has not run on a real cloud is said to be not run.

## Sources

`mise` (HARBOR-Medical-AI/mise) at `09338daa3e283a541fc44c308ba267e990609d41`: `packages/stratus/src/cluster/steps.ts`, `packages/stratus/src/cluster/workers.ts`, `packages/stratus/src/cluster/verify.ts`, `packages/stratus/src/cluster/teardown.ts`, `packages/stratus/src/kube/chris.ts`, and `docs/stratus.adoc` sections D8, D10, D16, D18 with its amendment, D19 and D20. Read for this narrative: the four cluster files' headers and the body of `steps.ts`, D18's amendment, D19 and D20. Not yet read: D10, D16, the body of `workers.ts`, `cluster/files.ts`.

Decisions 0004, 0020, 0021 and 0022 in this repository.

Awaited from the `mise` side: the run record with a revision (times, outcome, cost, failures), the cost question as shown, and the complete script.
