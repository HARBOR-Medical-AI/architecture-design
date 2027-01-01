# Deployment: narrative

This file is the story of the deployment chapter. `README.adoc` in this directory carries the detail, the figures and the references; this file says what the chapter argues and in what order. A paragraph in `README.adoc` that serves no line here is cut. A change of argument is made here first, then in the chapter.

## Spine

The HARBOR team is small and stands up Trusted Domains on clouds that differ from one another. No one on that team can hold the detail of every cloud. So a Trusted Domain is stood up by code, not by hand, and the code is written at one uniform level that shields the deployer from each cloud's detail. The code is layered. A substrate layer knows the place and delivers a foundation. A ChRIS layer builds the same ChRIS on any foundation. The seam between them is where knowledge of the place stops. One tool, `stratus`, serves both layers with the same commands, whether they are typed, run from a script or pressed in the web console. `ansible` is the automation that Red Hat's tooling is built on and that the engineers HARBOR works with already use, and the design does not ask them to give it up: every `stratus` step can be fired from an `ansible` playbook, and a design that could not be driven that way would have failed.

## Reader

Two readers, served by the same text. The first is an engineer who has used `terraform`, `helm` or `ansible` and has never seen ChRIS; they want to know what was built, how it sits beside what they already use, and whether the layering holds. The second is new to the subject and wants to understand how infrastructure as code is designed in HARBOR; for them the chapter explains each idea before it uses it.

## Words

Trusted Domain: what a deployment produces, in three layers an institution controls: a place to run, what is built there to stand on, and a ChRIS on top. Substrate: the place `stratus` reaches through a driver, such as a cloud tenancy with its networks, storage, names and machines. Foundation: what is built in a substrate for a ChRIS to stand on, one of a virtual machine, an OpenShift cluster, or a host on the metal (decision 0004). Target contract: the facts a foundation states about itself, and the seam between the two layers. Decision 0004 gave seven; decisions 0018, 0020 and 0021 added to them. Each word is defined in the chapter where the reader first needs it, and nowhere earlier.

## Arc

### Introduction

1. What infrastructure as code is, and why it matters. A deployment that is written down can be repeated, reviewed and destroyed; one done by hand cannot. Sources: `pahl2025iac`, `rahman2019iacmapping`.

2. How deployment is typically automated. The common practice is a playbook: an ordered list of tasks, kept in version control, run by an automation engine against an inventory of machines, with each task written so that running it twice does no harm. `ansible` is the usual engine, and Red Hat builds its automation tooling on it, so it is what an engineer arriving from that world expects to see. The chapter shows a short, real playbook so that a new reader knows the form. A tool of our own that ignored this practice would be a surprise to that engineer and a cost to every site. Sources: `ansiblePlaybooks`, `redhatAnsiblePlatform`.

3. What the tools cover and what they leave. Each layer has its own good tool: `terraform` for the cloud, an installer for the cluster, `helm` for the application, and `ansible` to run the steps in order. These tools stay; this design uses them. What they leave to the team is the knowledge of each cloud and the joining of the layers, and on several clouds that knowledge multiplies. Our own earlier harness, `harbor-oci`, is the worked example: it proved a build on one cloud, and most of its code was bound to that cloud. Other projects have sought a uniform level above the clouds, and the chapter names them and says how this design differs. Sources: `terraformIntro`, `helmIntro`, `assistedService`, `crossplaneDocs`, `miseStratus` (section "What exists: `harbor-oci`").

4. What this design adds. It does not replace those tools and it does not replace the playbook. It supplies what a playbook's tasks call: one set of commands and one order of steps for every cloud, with a driver for each cloud carrying that cloud's detail. The steps are written once. `ansible` stays the front that an operator's organization already knows; `stratus` is what it fires. The same commands can also be typed or pressed in the web console, which is the command line running under a terminal on the same host, so all forms are one path to build and one path to test. Sources: `miseStratus` (sections "The bastion, and chell as the surface" and D1).

### Methods

5. Two layers, one tool. There are two kinds of knowledge in a deployment. Knowledge of the place differs on every cloud: its tenancy, network, names, storage, machines and how a cluster is installed there. Knowledge of ChRIS is the same everywhere. The design puts each kind in its own layer. The substrate layer holds the first, behind three kinds of driver (cloud, installer and cluster), and ends by delivering a foundation that states its target contract. The ChRIS layer holds the second and reads only that contract. The contract is named and its parts are listed once; the file `contract.adoc` holds it in full as later decisions leave it. The layers are not two tools: the deployer uses the same commands, scripts and console for both, and the seam is only the line that knowledge of the place does not cross. Central figure: the deployer and the one tool at the top, two layers below, the contract between them, three foundations at the base. Sources: `miseStratus` (D1, D3, D16, D18), decisions 0004, 0005, 0018 and 0021.

6. How an operator works. The operator starts on their own machine, with the credential of the place and no ChRIS anywhere: the tool runs outside any ChRIS, so the first ChRIS needs no earlier one (decisions 0019, 0023). Then describe, plan, build, verify, tear down. Nothing changes before a plan is shown, and nothing is spent before the cost is shown and the spending tier is on. Sources: `miseStratus` (D6, D7, D10), decisions 0019 and 0023.

7. What a script is. One real `stratus` script, verbatim, from first line to a running ChRIS, with each line explained once. The script is the record of the deployment. Beside it, the same steps as an `ansible` playbook, and what a command needs for that to work: it runs without a person present, it reports success or failure in its exit status, and running it twice does no harm. Sources: `miseStratus` (D16, D17), decision 0011, `ansiblePlaybooks`, `ansibleCommand`.

8. What a deployment needs at least. One table: the floor of the `minimal` profile on a host, the three sizes of cluster, and what the `helm` chart reserves on a cluster. One lesson: on a cluster the floor is what the chart reserves, because a cluster does not start what it cannot reserve. The figures behind the table, the arithmetic and the prices are in `sizing.adoc` and not in the chapter. Sources: `miseProfileFloor`, `chrisChart`, `k8sResources`, `etcdFaq`, decisions 0020 and 0021.

### Results

9. Oracle Cloud first. A cluster built live on 2026-10-23, from applying infrastructure to installed in 51 minutes, with ten of ten verification checks passing; the ChRIS steps built the same day. How the driver meets Oracle Cloud: the SDK for reads and writes, Resource Manager to run `terraform`, an API-key profile for identity. What has been decided and tested since is said in one paragraph and listed in `status.adoc`; that paragraph also reports the cluster of the basic size built on 2026-12-27 and 28 with ChRIS on it, in more than one attempt. Sources: `miseStratus` (D14, "Order of work"), `ociResourceManager`.

10. The layering holds. The same ChRIS layer on a second foundation, a virtual machine, and on a third, a host on the metal. The measure is the number of lines changed in the ChRIS layer for each new foundation, with a target of zero. Each foundation is reported as run or as planned, never blended. Sources: `miseStratus` (D16, D18), the run records themselves.

11. Driven from `ansible`. One playbook that runs the steps of point 7 unattended, and what it showed. Reported as run or as planned.

### Discussion

12. Security. Whose credential acts, where it lives, and what the browser can never read. Two sign-ins that do not unlock each other: the ChRIS sign-in for people and data, and the credential of the place for operators and foundations, used locally (decision 0023). What stands today differs, and the chapter says so. Spending is a launch-time gate, off by default. Sources: `miseStratus` (D8, "Security"), decision 0023.

13. State. Where the record of a build lives, how drift between the record and the tenancy is counted, and what teardown removes and leaves: what is kept on purpose, what is left by accident, and when a Trusted Domain is retired. Sources: `miseStratus` (D6, D15), decisions 0017 and 0021.

14. Limits. One cloud driver, one region, one tenancy. One cluster of the present sizes, the basic size, has been built on a real cloud, not in one clean run; the other two sizes have not. The claim of shielding the deployer from each cloud is tested only when a second cloud driver exists; the chapter says what that test would be and does not claim its result.

### Conclusion

15. The spine restated as a result, in three sentences. No new material.

### Abstract

Written last, from the finished chapter: problem, design, present status, in one paragraph that reads alone.

## Outside this chapter

Accounts, the one door, the public name of a site and identity providers belong to the identity chapter (decisions 0007, 0012, 0022). Receiving DICOM and Orthanc ingress belong to the data chapter (decision 0010). Berth user identifiers and security constraints stay in decisions 0008 and 0009. Profiles get one sentence here and their detail in decision 0006. Hub registration and the Hub's own deployment are not covered.

## Supplements

A supplement is a file beside `README.adoc` that holds reference material the chapter points to and does not carry. It has no narrative of its own. The chapter stays an argument of about six pages; a supplement may change whenever the code or a price changes.

- `sizing.adoc`: the figures behind the table of minima, what the chart reserves container by container, the three sizes of cluster and the room they leave, and what they cost. Serves point 8.
- `contract.adoc`: the target contract as decisions 0004, 0018, 0020 and 0021 leave it. Serves point 5.
- `status.adoc`: a ledger of what has run on a real cloud, what is only tested, and what is decided and not built. Serves points 9 to 11 and 14.

Considered and not written. A supplement on operating a site after it stands (growing, tearing down, keeping, renaming) waits until one of those acts has been carried out on a real cloud. A guide to the first ChRIS on a local machine belongs to the `ChRIS-tug` repository, which the chapter cites.

## Voice

One operator is followed from the first command to teardown. Built and proposed are stated once per section, at its head, not sentence by sentence. Each section makes one claim and gives its evidence. No hedges that a citation already covers. The name of a tool is set in code type and in the lowercase form a person types, as `stratus`, `ansible`, `terraform`, `helm` and `mise` are here; the rule holds in this file and in `README.adoc`. Target length is six pages.

## Sources

Every source is opened and checked before it enters `bibliography/references.bib`. Documents from the `mise` repository are cited at a pinned commit. In the bibliography and checked: `miseStratus`, `pahl2025iac`, `rahman2019iacmapping`, `ansiblePlaybooks`, `ansibleCommand`, `redhatAnsiblePlatform`, `terraformIntro`, `helmIntro`, `assistedService`, `ociResourceManager`, `crossplaneDocs`, `miseProfileFloor`, `miseClusterSpec`, `chrisChart`, `chrisTug`, `etcdFaq`, `k8sResources`, `k8sReserve`, `k8sPersistentVolumes`, `openshiftSnoWorkers`, `openshiftSnoRequirements`, `openshiftSchedulable`, `ociAddNodes`, `ociFileStorage`, `ociPriceList`, `miseClusterTiers`, `miseOciPrices`, `dockerPostinstall`, `podmanRootless`, `podmanSystemService`. The OpenShift entries cite the source files of Red Hat's documentation, because the published pages could not be opened. Removed: `bitnamiPresets`, since the chart is now rendered and read directly. Wanted and not yet cited, because the source could not be opened: Red Hat's published pages on the cert-manager Operator, and Oracle's compute pricing page; Morris, Infrastructure as Code, third edition (O'Reilly, 2025), as the standard text on the practice. Considered and set aside: the arXiv report 2205.10676 on `terraform`, whose abstract does not support a claim about several clouds.
