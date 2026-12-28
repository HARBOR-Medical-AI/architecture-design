# pf_build, a plugin factory: narrative

This file is the story of the `pf_build` chapter, `pf_build.adoc` in this directory. That file is to carry the detail, the figures and the references; this file says what the chapter argues and in what order. A paragraph in `pf_build.adoc` that serves no line here is cut. A change of argument is made here first, then in the chapter. The chapter is a chapter of the book in its own right, placed after Developer environment, and is kept in that chapter's directory (ruled by Rudolph Pienaar on 2026-12-27). This is a first spine and it is not approved. Issue 1699 of the `ChRIS-mise` repository was written before `pf_build` was rebuilt and describes the 2024 code as retired; the rebuild is what this narrative means by `pf_build`.

## Spine

A HARBOR application is an ordinary command-line program in a container, and writing one is not hard. Starting one is where people stop: a string of small chores stands between a developer and the first line of their own code. One starter project, the template, already holds everything that knows how to make an application. `pf_build` puts one act in front of it. The developer states a name and a sentence, sees what will be made, confirms once, and gets back a repository that passes its own checks. Two rules govern the act: the consequence is shown before anything is made, and the result is the developer's own, made under their identity with a tool that holds no credential. `pf_build` is a small local service with a page in the browser. It works, and it is kept as a reference and not as the long-term path: the same job is to be done by `keel`, as commands of the `mise` stack, which is designed and not built. The chapter describes the act, shows it working, and says where it stops, which is short of an application running in a ChRIS.

## Reader

Two readers, served by the same text. The first is a researcher or engineer who has an analysis and has never packaged one for ChRIS; they want to know what they must do to start, what they get, and what stands between that and a run on data. The second is the author of a neighboring component, or a site's security officer, who needs to know what a developer's tools may reach: which credential is used, what is created outside the site, and what a developer's container may read and send.

## Words

Application, or app: a processing step packaged as a container, which reads files from one directory and writes results to another (proposed tenet 3). Plugin: the name ChRIS uses for an application. The chapter uses application and says once that the two are the same thing. Template: the starter project an application is made from, `python-chrisapp-template`, with its script `bootstrap.py` that renames the starter to the developer's names. Berth: one signed-in person's client session, running in a container of its own beside ChRIS (decision 0008). Plan: what a tool reports it will do before it does anything. Each word is defined in the chapter where the reader first needs it.

## Arc

### Introduction

1. What an application is, and why starting one matters. An application is a program with a small contract about its arguments and its input and output directories. The platform's value to a developer depends on how many of them exist, and the people HARBOR most wants to reach, researchers with an analysis and no interest in packaging, are the least inclined to pay a starting cost. Sources: `TENETS.adoc` (tenets 3 and 9); `pf_build` `docs/purpose.adoc`; a citable description of the ChRIS plugin contract, to add.

2. How a project is usually started. The common practice is a template repository and a generator: a starter project is copied and its names are replaced. The chapter names the practice and one or two widely used tools so that a new reader knows the form, and says what such tools leave undone: they stop at a directory on disk, and the repository, the checks and the first commit are the developer's to do. Sources: GitHub's documentation of template repositories; one generator's documentation; both to add and to check.

3. What starting a ChRIS application takes today. With the template alone the developer creates a repository from it, clones it, runs `bootstrap.py` with a consistent set of names, repairs the lint that the renaming disturbs, commits and pushes, in that order. Each step is small. Together they stand between a developer and their own work, and each is easy to get slightly wrong. Sources: `python-chrisapp-template` at a pinned commit; `pf_build` `docs/purpose.adoc` and `docs/architecture.adoc` ("The contract with the template").

4. What this design adds. It does not replace the template. Everything that knows how to make an application stays in `bootstrap.py`, and the design adds one act in front of it: the developer states a name and a sentence, sees the plan, and confirms once. The chapter's contribution is that act, the two rules it obeys (the consequence is shown before the act, and the result is the developer's own), and an account of one working implementation and one designed successor. Sources: `pf_build` `docs/purpose.adoc`; `ChRIS-mise` issue 1699.

### Methods

5. One act in front of one template. Central figure, in the house form (`figures/pf_build-path.html` and its PNG, drawn): a band across the top with the three ways in, the template by hand, `pf_build`, and `keel` dashed; below it three regions for where a thing runs, the developer's computer, GitHub and a ChRIS. Solid outlines are built and run and dashed are proposed or not yet run. The numbers are the seven steps of the representative case, a developer who builds to GitHub with `pf_build`: check and create at the template, clone to commit on the developer's computer, push at the generated repository. Registration with a ChRIS is dashed. The figure shows the check only at GitHub; the check also looks on the developer's computer for a directory of that name, and the text says so. Sources: `pf_build` `docs/architecture.adoc`; `ChRIS-mise` issue 1699.

6. Three ways in to one template. By hand, with `pf_build`, and with `keel`. All three end at the same project because all three run the same `bootstrap.py`. The chapter says what each asks of the developer and where each runs: by hand needs only `git` and Python; `pf_build` runs on the developer's own machine; `keel` is to run as a bare command, in a berth, and on screen in `argus`. Sources: `pf_build` `README.adoc`; `ChRIS-mise` issue 1699 ("Shape").

7. The plan comes before the act. The developer gives a name, a title, a sentence, an owner and an email, and chooses where the result goes: a new repository on GitHub, or only this computer. Before anything is made the tool runs the template's dry run and shows the names as they will resolve, the destination, and every file that will be renamed, rewritten or removed. Bad names are an answer and not an error. Real example: the form with its plan, on simulated data (screenshot `figures/pf_build-spec.png`). Sources: `pf_build` `docs/architecture.adoc` ("A build", `POST /plans`).

8. The steps, declared as data. Seven steps for GitHub (check, create, clone, bootstrap, lint, commit, push) and five for the local machine, which leaves out create and push. Each step keeps its own commands and output. A step that fails ends the build, nothing is rolled back or deleted, and the build says in sentences what now exists. Real examples: a build under way and a build that stopped (screenshots `figures/pf_build-running.png`, `figures/pf_build-failed.png`). Sources: `pf_build` `pf_build/build/steps.py` and `docs/architecture.adoc`.

9. Whose hands. The tool has no identity of its own. It acts on GitHub with the credential the developer already holds, passes it to `git` in a child process's environment, and never writes, returns or logs it. It runs commands as argument lists and never through a shell. It has no sign-in, so it binds to the local machine and refuses requests whose host or origin is anything else. The chapter gives the reason from the tool's own history: the 2024 version acted under one shared token, and that model did not survive users who have their own accounts. Sources: `pf_build` `docs/architecture.adoc` ("Whose hands", "The guard"), `docs/history.adoc`.

10. What the developer gets, and where the tool stops. The result is a small application that already runs, with tests, under the developer's names, and a repository whose own automation runs the tests and builds the container image on each push. The tool does not build an image, register the application with a ChRIS, or tag a release. The chapter states the remaining distance plainly: from a pushed repository to an application a person can run in a ChRIS. Real example: the receipt (screenshot `figures/pf_build-done.png`). Sources: `pf_build` `README.adoc` ("What it does", "What it will not do"); the template's workflow file at a pinned commit.

11. The successor. *Proposed.* `keel` does the same job as commands of the `mise` stack, built as an engine with thin consumers: a command line, a command in a berth, a screen in `argus`. It adds what `pf_build` leaves out: following the repository's automation after the push until the image is built and the application is registered, resumable steps, a pinned template version stamped into the generated project, and a fake backend for tests. The reason it moves is stated: a browser cannot run `git`, `pf_build` needed a server of its own to stand behind the page, and `mise` now has that piece for every command. Sources: `ChRIS-mise` issue 1699; `pf_build` `docs/history.adoc`.

### Results

12. What has run. `pf_build` at a pinned commit, on one Linux machine: 71 Python tests and 18 tests of the page pass against a fake command runner and a fake GitHub, and the Python tests run on every push. Citable today. Sources: `pf_build` `docs/architecture.adoc` ("Checks") and `.github/workflows/ci.yml`.

13. One build for real. On 2026-12-26 one build ran all seven steps against GitHub in 26.3 seconds on a Linux server of 32 cores, of which installing and linting took 14.1 and creating the repository 7.6, and made a private repository under a personal account from the template at commit `34f84d6`. The generated repository's own automation then passed on the untouched project, an application that inverts image intensity was written and merged there, and on that merge the automation built an image, tested inside it and pushed it to GitHub's container registry. The chapter reports this as what the tool's repository records and says what kind of evidence it is: the repository made is private and unnamed, so the record is a statement by the tool's author and not something a reader can open. The record itself lists what the run does not show. Sources: `pf_build` `docs/live-run.adoc` at commit `e553c7f`.

13a. A build a reader can open. *Done 2026-12-27.* `pf_build` at `8a56868` made the public repository FNNDSC/pl-pf-build-demo from the template at `2939fac` and pushed commit `4abaa59`, in 25.9 seconds on a Linux server of 32 cores: check 0.7, create 5.5, clone 1.4, bootstrap 0.5, lint 15.2, commit 0.9, push 1.7. The repository's first workflow run passed lint and tests on Python 3.11 to 3.14 and built and tested the image; its push to GitHub's registry was refused for a reason in the organization's settings, access was granted, and the same run passed on its second attempt on 2026-12-28. A build on the machine alone, with no GitHub, took 19.8 seconds in five steps. The first attempt at the public run stopped at lint, because an 84-character description made a source line longer than the linter allows; the template now limits and wraps the description, the form counts it, and the half-made repository was deleted by hand, since `pf_build` leaves standing what it made when a build fails. Three runs on one Linux machine are not a general timing. Sources: https://github.com/FNNDSC/pl-pf-build-demo at `4abaa59`; https://github.com/FNNDSC/pl-pf-build-demo/actions/runs/52140856697 (checked 2026-12-28: success, attempt 2); FNNDSC/python-chrisapp-template at `2939fac`. The step times and the local build: FNNDSC/pf_build, `docs/live-run.adoc`, at `c4212062683ac05e3d3af34369a498daf158adc1` (https://github.com/FNNDSC/pf_build/blob/c421206/docs/live-run.adoc).

14. What has not. *Planned.* No generated application has been registered with a ChRIS or run in one: the step that registers it was skipped, since no release was tagged and no ChRIS credential was set. No build to the local machine has been timed. `pf_build` has not been run on macOS or inside a berth. `keel` does not exist. The result to report next is one application taken from the form to a run in a ChRIS, on a public repository, with the time for each step.

### Discussion

15. Security. A tool with no sign-in is safe only where one person uses the machine, so `pf_build` is ruled out on a shared host. A berth is one person's container, which is where `keel` is to run, and that raises questions the chapter lists and does not answer: whether a berth can reach GitHub at all, which is expected on a virtual machine and closed by network policy on a cluster; where the developer's GitHub credential lives in a berth; and what it means that the repository and its image are made outside the site. Sources: `pf_build` `README.adoc` ("What it will not do"); `ChRIS-mise` issue 1699 ("Open, for the operator"); decision 0008.

16. A second caller of someone else's script. `pf_build` depends on the exact options `bootstrap.py` accepts and breaks when they change. It did break once, when the template replaced `bootstrap.sh`. The design answer is to pin the template version and to build the supported tool beside the template's owners. Sources: `pf_build` `docs/architecture.adoc` ("The contract with the template"), `docs/history.adoc`.

17. Limits. One implementation, one operating system, one author, and results recorded by the tool's own repository. One template in one language. The chapter covers the start of an application and nothing after it: working on the application near data and sending it to run at Spokes belong to the Developer environment chapter, which is still a list of questions.

### Conclusion

18. The spine restated as a result, in three sentences. No new material.

### Abstract

Written last, from the finished chapter: problem, design, present status, in one paragraph that reads alone.

## Outside this chapter

How an application is listed, vetted and priced belongs to the marketplace chapter. How a site runs a submitted job and records it belongs to execution. Which user a berth runs as and where berths run stay in decisions 0008 and 0009. What a berth or an application may send out of a site belongs to security. Working on an application near data, and running it unattended at Spokes, belong to the Developer environment chapter. The visual style of the `pf_build` page and its history belong to the `pf_build` repository, and the chapter shows the page without discussing its look.

## Ruled on 2026-12-27

Rudolph Pienaar ruled on these in the session that keeps this repository.

- `pf_build` has a chapter of its own in the book, in paper form, kept under `architecture/devenv/`. It is not the first part of the Developer environment chapter.
- The `pf_build` repository is to carry a committed record of the live run of 2026-12-26, without naming the private repository it made, and its architecture note is to be corrected. Done the same day: `docs/live-run.adoc`, merged at commit `e553c7f`.
- The evidence a reader can open is to come from a new run against a public repository made for the purpose. The private repository stays private.
- The screenshots of the page are kept as the real example of a session, as an exception to the rule that a figure has an HTML source in this repository. The central figure is drawn in the house form.

## Not decided

- No decision record covers the move from `pf_build` to `keel`. It is recorded only in `ChRIS-mise` issue 1699 and in `pf_build`'s own documents.
- The build finds `pf_build.adoc` as a supplement of the devenv chapter and names it `devenv-pf_build`. Including it in the book needs one line in `architecture/README.adoc` and a row in the table of chapters.
- This file is named `pf_build-narrative.md` because the writing guide gives a directory one `narrative.md`, and that name is left for the Developer environment chapter.

## Voice

One developer is followed from a name and a sentence to a repository that passes its own checks. Built and proposed are stated once per section, at its head. The name of a tool is set in code type and in the lowercase form a person types, as `pf_build`, `keel`, `mise`, `git` and `uv` are here. Target length is six pages.

## Sources

Every source is opened and checked before it enters `bibliography/references.bib`. None of the sources below is in the bibliography yet. Read for this narrative: `FNNDSC/pf_build` at commit `5c7dbaa` (`README.adoc`, `docs/purpose.adoc`, `docs/architecture.adoc`, `docs/history.adoc`) and `docs/live-run.adoc` at commit `e553c7f`; `HARBOR-Medical-AI/ChRIS-mise` issue 1699 as it stood on 2026-12-26. Named and not yet read: `FNNDSC/python-chrisapp-template` (cited at `ba0ac90` by the issue and at the later `34f84d6` by `pf_build`; the `pf_build` session reports that `bootstrap.py` is unchanged between them, not checked here); the berth design in the `mise` repository; `pf_build/build/steps.py`. To find: a citable statement of the ChRIS plugin contract; documentation of template repositories and of one project generator. An issue is not a stable source, and the points that rest on issue 1699 need a committed document in the `mise` repository before the chapter is written.
