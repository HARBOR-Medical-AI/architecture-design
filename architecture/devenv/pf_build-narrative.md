# pf_build, a plugin factory: narrative

Status: approved by Rudolph Pienaar, 2026-12-28. Template: paper.

## Spine

- `pf_build` is a working plugin factory today, standing outside `mise`.
- It is an MVP: stand-alone, and useful as it is.
- It could in theory be part of ARGUS, but that would add a separate service as a dependency.

## Reader

- A developer with an analysis to run in ChRIS or HARBOR, who has never made a plugin.
- Wants to know: how to start, what they get, what is left for them to do.

## Words

- Plugin: a ChRIS app, a program in a container that reads an input directory and writes an output directory.
- Template: `python-chrisapp-template`, the starting project every Python plugin is copied from.
- Bootstrap: the template's own script that renames the copy.
- Factory: a tool that turns a few answers into a ready project.
- Spec: the answers, name, title, description, owner, target.
- Plan: what the build would do, shown before it does it.
- Target: where the project is made, GitHub or this machine only.

## Arc

### Abstract

- `pf_build` is an MVP of a plugin factory: it stands alone outside `mise` and works today.
- Before any analysis is written, a new ChRIS plugin needs a repository, a package name, a container build and CI.
- `pf_build` makes these from a short form: it shows a plan, then builds in seven steps under the developer's own credential, on GitHub or on the machine alone.
- One public build ran in 26 seconds and its CI passed.

### Introduction

- You have an analysis and want it in ChRIS; before a line of it is written, a plugin needs a repository, a package name, a container build and CI.
- `pf_build` makes all of that from a short form.
- Before: the template used by hand, GitHub's "Use this template", clone, run the bootstrap. [source: python-chrisapp-template README at 2939fac]
- The template was renovated in December 2026: `bootstrap.sh`, which refused to run anywhere but GNU/Linux and leaned on GNU `sed`, gave way to `bootstrap.py`, which needs only Python, so macOS works. [source: python-chrisapp-template e51ad00 and bootstrap.sh before it; bootstrap.py at 2939fac]
- Before: the first `pf_build` of December 2024, a service and React page over `bootstrap.sh`, with one shared token. [source: pf_build docs/history.adoc at c421206]
- Closest in general: scaffolding tools such as `cookiecutter` and `copier`, and GitHub template repositories. [source: cookiecutter docs; copier docs; GitHub docs, creating a repository from a template]
- After: `keel`, the factory planned inside `mise`, not built. [source: pf_build docs/history.adoc; ChRIS-mise issue 1699]
- New: the whole path in one act, repository, tools, lint, commit, push, so CI is already running when it ends; a plan first, so a bad name is caught before anything exists; the developer's own credential on the developer's machine; and a target with no GitHub at all. [source: pf_build docs/architecture.adoc at 5c7dbaa; docs/history.adoc at c421206]

### Methods

- Case followed: one build of one plugin, `pl-pf-build-demo`, on GitHub, start to finish. [source: pf_build docs/live-run.adoc at c421206]
- Start: the service runs on your machine, with your GitHub token in its environment; the page is served from there and from nowhere else. [source: pf_build README, docs/architecture.adoc]
- The form: name, title, description, owner, target, visibility; it counts title and description against the template's limits and offers no build while either is over. [source: docs/live-run.adoc; python-chrisapp-template 2939fac]
- The plan: a dry run of `bootstrap.py` lists every file it would remove, rewrite or move, and checks the name is free, before anything is made. [source: needed, plan output is only in the pf_build session]
- The build, seven steps: check, create, clone, bootstrap, lint, commit, push; a step is done only if every command in it exits 0. [source: docs/live-run.adoc; pf_build build/steps.py at c421206]
- On failure it stops, says where, and leaves standing what it made. [source: docs/live-run.adoc]
- The other target, this machine only: five steps, no GitHub. [source: docs/live-run.adoc]
- At the end: a repository under your name with CI running, a clone with its tools installed, and the next three commands to type. [source: needed, final message is only in the pf_build session]
- Figure (central): the path, form to plan to seven steps to repository, with where the credential is used; fix "ARGUS" and show step 1 touching machine and GitHub.
- Figure: real screenshot of the finished public build; whether the account name and path may be published is not decided.
- Figure: four simulated screenshots, form, running, done, failed, captioned as simulated.
- Figure: before and after file tree, what bootstrap removed, rewrote, moved and wrote.

### Results

- 2026-12-27: `pf_build` at `8a56868` built `pl-pf-build-demo`, public, in 25.9 seconds; all seven steps done. [source: docs/live-run.adoc at c421206]
- That run was driven through the service's own API, the call the form makes, and not by a person in the form. [source: needed, only in the pf_build session]
- Table: seconds per step, public run and the local run of 19.8 seconds; lint is most of both. [source: docs/live-run.adoc]
- What a reader can open: the repository at `4abaa59`, the Actions run (green on its second attempt), two images with one digest. [source: github.com/FNNDSC/pl-pf-build-demo; Actions run 52140856697]
- Session: the lines the page showed per step, and the commands behind them. [source: needed, build record not committed]
- Not run: a build driven through the form by a person; Rudolph Pienaar's own run is to be added beside this one.
- Not run: no image pulled back and run, no plugin registered with or run in a ChRIS, Linux only. [source: docs/live-run.adoc]

### Discussion

- Aim met as an MVP: a stand-alone factory that works today; a developer holds a pushed project with CI running in half a minute. [source: docs/live-run.adoc]
- Left to the developer: write the analysis, tag a release, register the plugin with a ChRIS. [source: docs/live-run.adoc; python-chrisapp-template README at 2939fac]
- Not in ARGUS: it could sit there, but as a separate service ARGUS would then depend on.
- Not in `mise` yet: `keel` is the planned way in, one engine with a command line, a builtin in the developer's berth and a takeover in ARGUS. [source: pf_build docs/history.adoc; ChRIS-mise issue 1699]
- What `pf_build` proved that `keel` should keep: the order of steps, the plan before the act, the developer's own credential. [source: pf_build docs/history.adoc]

### Conclusion

- `pf_build` is a working factory you can run now: a short form, a plan, and half a minute later a ChRIS plugin project of your own with CI running.
- It stands alone until a factory inside `mise` replaces it.

## Outside

- Writing the analysis, its flags and tests → the template's own documentation.
- Tagging a release, publishing, registering with a ChRIS or the marketplace → marketplace chapter, developer environment chapter.
- The berth a developer works in afterwards → developer environment chapter.
- PHAROS, the page's look → `pf_build` docs/history.adoc; not architecture.

## Voice and length

- Paper voice, third person, as the other chapters.
- About eight pages with figures.

## Sources

- pf_build docs/live-run.adoc, docs/history.adoc, build/steps.py: FNNDSC/pf_build at `c421206`. To add.
- pf_build README, docs/architecture.adoc, docs/purpose.adoc: FNNDSC/pf_build at `5c7dbaa`; recheck at `c421206` before citing. To add.
- python-chrisapp-template: FNNDSC/python-chrisapp-template, README and `bootstrap.py` at `2939fac`; the renovation at `e51ad00` and `bootstrap.sh` before it. To add.
- The public run: https://github.com/FNNDSC/pl-pf-build-demo at `4abaa59`; Actions run 52140856697. To add.
- keel: HARBOR-Medical-AI/ChRIS-mise issue 1699. To add.
- cookiecutter: https://cookiecutter.readthedocs.io/en/stable/. To add.
- copier: https://copier.readthedocs.io/en/stable/. To add.
- GitHub, creating a repository from a template: https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-repository-from-a-template. To add.
- Needed, only in the pf_build session: the spec of the public run, the plan output, the page's lines per step, the final message, that the run was driven through the API. Citable once the build record is committed to pf_build.
- Needed: the claim that ARGUS would take on a separate service as a dependency rests on the chief architect's statement; no document says it yet.
