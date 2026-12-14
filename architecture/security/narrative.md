# Security: narrative

This file is the story of the security chapter. `README.adoc` in this directory carries the detail, the figures and the references; this file says what the chapter argues and in what order. A paragraph in `README.adoc` that serves no line here is cut. A change of argument is made here first, then in the chapter. This is a first spine. It fixes the argument and its order and marks what is decided, what is fact and what is open. It is not the chapter.

## Spine

A Trusted Domain holds medical images that an institution is answerable for, and it runs software written by people the institution has never met. The security of a Trusted Domain is therefore two questions, and the chapter keeps them apart. The first is who may act: who may reach a site, who may change or destroy what it stands on, and what each may do once inside. The second is what may leave: which data an application may read, which services it may call, and which results may go out. HARBOR answers the first with a small number of entries, each with one kind of credential, arranged so that losing one does not lose the others. A person reaches a ChRIS through one public entry. An operator reaches the infrastructure through a separate, local entry with the credential of the place itself. Neither unlocks the other. The second question is answered so far by intent and not by mechanism: outbound calls are to be denied by default and results reviewed before they leave, and no control that does this is built. The chapter says plainly which controls exist in software, which are decided and not built, and which weaknesses are known and set aside.

## Reader

Two readers, served by the same text. The first is a security officer or an auditor at an institution that is asked to host a Trusted Domain; they want to know what is exposed, who holds which credential, and what evidence shows a control is in force. They have never seen ChRIS. The second is an engineer who builds or operates a site and needs to know which entry does what and which behaviour they may rely on.

## Words

Trusted Domain: a ChRIS with what it stands on, under one institution's control. Plane: one of two sets of things a person can act on. The ChRIS plane holds people, data and analyses. The ground plane holds the foundations a ChRIS stands on: an account with a cloud, a cluster, a host. Entry: a service through which a plane is reached. Substrate credential: the credential of the place itself, such as a cloud key or an SSH key. Tier: within one session, the difference between reading and being able to change and bill. Control: a mechanism that enforces a rule, with a place where it is enforced and a way to check it. Each word is defined in the chapter where the reader first needs it.

## Arc

### Introduction

1. What is at stake. Medical images identify people, in their metadata, in text burned into the pixels and in the anatomy itself, and an institution that shares them carelessly answers for it. A federation multiplies the places where that can go wrong. Sources: DICOM PS3.15 Annex E (opened for the visualization narrative); wanted, the HIPAA de-identification standard.

2. How such systems are usually secured, and where that falls short here. The usual pattern is one identity provider, one sign-in and roles within it. It is convenient and it joins every risk: whoever takes over an account in the application holds whatever that account can reach. In HARBOR the application runs code from outside the institution, so the pattern is weaker than usual. Sources: wanted, a standard reference on separation of duties and on zero-trust architecture.

3. What this design does. Two planes with two sign-ins, one public entry, nothing self-registered, changes that cost money asked for twice, and a default of denying what leaves. The chapter's contribution is the separation and an honest ledger of what enforces it. Sources: decisions 0007, 0012, 0022, 0023.

### Methods

4. Two planes, two sign-ins. The central figure: the ChRIS plane above, the ground plane below, one entry into each, the credentials each entry accepts, and no arrow from one to the other. Reasons: the tool that builds and recovers a ChRIS must outlive it; a ChRIS taken over must not be a cloud account taken over; operator and researcher are different roles; one operator manages many sites and belongs to none. Source: decision 0023.

5. The public entry. One name per site, answered by `porter`, with the ChRIS server not exposed to the internet. This is ruled and is not yet how a cluster is deployed. Programs reach its interface through `porter`, which carries the client's token unchanged for the server to check. `porter` limits failed sign-ins at its own entry today. Extending those limits to requests for a server token is the target of decision 0022 and is not built, and the server itself has a public route on a cluster until that decision is carried out. The certificate comes from a public authority. Sources: decisions 0012, 0022; `mise` `apps/porter/src/routes/login.ts` (limits of ten failures a minute for an address, read); `letsEncryptChallenges`.

6. Accounts. No one registers themselves. An operator makes each account and removes it, and removal lists what the account owns, asks, refuses an administrator and deletes in one transaction. Accounts are local to a site. Sources: decision 0007; `mise` pull requests 1661 and 1663 (reported by the `mise` session, not read).

7. The operator's entry. `tug` listens only on the machine it runs on. It issues a pass that works once and lapses in ten minutes, kept only as a hash, and exchanges it for a cookie. It refuses any request that does not name the local machine as its host, which defeats a page elsewhere that has pointed its own name at the local address. An operator elsewhere uses an SSH tunnel, so the SSH key is the credential. There is no password and no account store. Sources: decision 0023; `mise` `apps/porter/src/tug/pass.ts` and `guard.ts` (read).

8. Reading and changing. Every session starts able only to read. The tier that changes and bills is a separate, deliberate act. Each step that bills or destroys shows its cost and asks, a teardown asks for the name typed back, and a cluster is protected from teardown when it is made. Sources: `miseStratus` (D6, "Security"); decision 0023.

9. Where credentials rest. The cloud key, the cluster's administrator credential and the key for an outside DNS registrar stay on the operator's host. Secrets pass to containers on standard input and never on a command line. Nothing secret is served to a browser. On a virtual machine the account `stratus` uses is equal to the administrator of that machine, and so is the service that starts a container for each person, because both can drive Docker. Sources: `miseStratus` ("Security"); `dockerPostinstall`; facts on the virtual machine as reported by the `mise` session, not read.

10. What an application may reach, and what may leave. Outbound calls denied by default, with an exception granted for one application, one destination and one purpose. Results reviewed before release: identifying detail removed, quotas applied, small counts suppressed. Protections before use: metadata removed, identifiers in pixels detected, faces obscured. This point is intent. No mechanism is designed, and the chapter says so at the head of the section. Sources: tenet 5; decision 0001; the data chapter for where processing runs.

11. Policy. A site's policies are shown for each Trusted Domain. Where a policy is enforced varies: some by ChRIS, some by the foundation. Source: decision 0016.

### Results

12. The controls, as a table. One row for each control: the threat it answers, where it is enforced, its state (run, tested, decided, proposed) and its source. This table is the result the chapter can report today. It is built from points 4 to 11 and from the deployment chapter's status supplement.

13. What has been checked. Three kinds of evidence, kept apart: a test in the code that a control refuses what it should, a run on a real site, and an evaluation by someone trying to defeat it. `tug` has tests of the first kind: it refuses to listen on an address that is not local, refuses a pass used twice or after ten minutes, and refuses a request that names another host or comes from another page. Nothing has evidence of the third kind. The chapter says what such an evaluation would be for each control: a request to `tug` from another host, a ChRIS token presented to the ground plane, an application calling out. Source: `mise` `apps/porter/tests/unit/tug.test.ts` (test names read).

### Discussion

14. Known weaknesses that are set aside. The ChRIS server gives every analysis the permanent token of the person who started it. Its tokens do not expire. It accepts a password on every request. It has no limit on attempts of its own. Hiding the server behind `porter` keeps these from the internet and corrects none of them: an analysis can still act as its user. Stated as open, with the owner's decision to set them aside. Sources: ChRIS server at commit eb828a2, `pluginjobs.py` and `settings/common.py` (read); decision 0022.

15. The gap during the change. Until `tug` is in use, a person signed in to a ChRIS can switch to the cloud on that sign-in alone, including to the tier that bills, on a cloud key filed under their ChRIS identity. A stolen `porter` session is then a way in to the cloud account. The decision closes it; the date is not set. One route of `porter` also accepts a ChRIS server token, for a check of who is an administrator. Sources: `mise` `apps/porter/src/routes/session.ts` and `creds.ts` (read); decision 0023.

16. Open questions. Which sign-in sets a policy, and how an operator confirms that a policy the cluster enforces is in force (decision 0016). A file tree kept after a teardown is a site's data at rest with no ChRIS in front of it: who may hold it, for how long, how it is erased (decision 0021). Several operators on one site share one substrate credential: how their acts are told apart (decision 0023). Whether the rule that the server is never public applies to sites that expose it today (decision 0022). How identifying information is removed from linked clinical text. Who grants an exception to the outbound default.

17. Limits. The design is one tool on one cloud, and its controls were written by the people who wrote the tool. No outside party has reviewed them. Logging and audit are not designed: the chapter can say who holds which credential and cannot yet say what record shows who did what.

### Conclusion

18. The spine restated in three sentences. Who may act is answered by mechanisms that mostly exist. What may leave is answered by intent. No new material.

### Abstract

Written last, from the finished chapter.

## Outside this chapter

How an identity is issued and carried between sites belongs to the identity chapter (decision 0003). Where de-identification runs belongs to the data chapter. How a site is built and what the operator's tool does belong to the deployment chapter; this chapter cites its status supplement and does not repeat it. The reduced copy made for viewing, and why a reduced copy is not a de-identified one, belong to the visualization chapter. The record of what an analysis did belongs to the provenance chapter; this chapter needs it for audit and says so in point 17.

## Voice

The chapter follows two people: a researcher who signs in to a site, and an operator who builds one. Each control is stated with the threat it answers, so that no control is listed for its own sake. Built, decided and intended are said once at the head of each section. No site and no deployment is named. Tool names are set in code type in the lowercase form a person types: `tug`, `stratus`, `podman`. `porter` is a program and is set in code type like the others; the decision records set it as an ordinary word. Target length is eight pages.

## Sources

Every source is opened and checked before it enters `bibliography/references.bib`. Documents from the `mise` repository and the ChRIS server are cited at a pinned commit.

Opened and checked: decisions 0001, 0007, 0012, 0016, 0021, 0022, 0023; `miseStratus`; `mise` at commit adb6c41a, files `apps/porter/src/tug/pass.ts`, `apps/porter/src/tug/guard.ts`, `apps/porter/src/routes/login.ts`, `apps/porter/src/routes/session.ts`, `apps/porter/src/creds.ts`; the ChRIS server at commit eb828a2, files `chris_backend/plugininstances/services/pluginjobs.py`, `chris_backend/config/settings/common.py`, `chris_backend/config/urls.py`; `dockerPostinstall`; `podmanRootless`; `letsEncryptChallenges` (opened, not yet in the bibliography); DICOM PS3.15 Annex E.

Reported by the `mise` session and not yet read: how accounts are removed (pull request 1663); the rest of `porter`'s routes and what each accepts; what `stratus` does on a virtual machine it builds; that the ChRIS server has no limit on attempts anywhere; the server's token for downloads.

Wanted and not yet cited: the HIPAA de-identification standard (45 CFR 164.514); a standard reference for separation of duties and for zero-trust architecture, such as NIST SP 800-207; a reference for the attack that `tug` guards against, DNS rebinding; Red Hat's documentation of the cert-manager Operator, which could not be opened; OpenShift's documentation of limits on outbound traffic.
