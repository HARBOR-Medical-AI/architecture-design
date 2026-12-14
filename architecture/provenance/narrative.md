# Provenance: narrative

This file is the story of the provenance chapter. `README.adoc` in this directory carries the detail, the figures and the references; this file says what the chapter argues and in what order. A paragraph in `README.adoc` that serves no line here is cut. A change of argument is made here first, then in the chapter.

## Spine

In HARBOR the person who asks for a result and the data it is computed on are in different places. The researcher is at the Hub, the data stay in a Spoke, and the researcher never sees them. A result that arrives this way can be trusted only as far as its record can be read: what went in, what software ran, with what settings, for whom, and where. ChRIS already keeps that record inside one site, because every run names the run it followed, and the runs of one analysis form a tree. Federation breaks the record in three places: at the boundary of a site, at names that can later point to something else, and at time, when data are withdrawn or a run is deleted and its record goes with it. Research computing has met all three before, and `datalad`, the work of Halchenko and colleagues, answers them with two ideas. Content is named by a hash of its bytes and kept apart from its history, so the history can travel and survive without the content. Every command that changes a dataset is recorded with its inputs, its outputs and its result, in that same history. The design does not invent a record of its own. It writes each ChRIS run as a `datalad` run record, keeps the dataset at the site where the run happened, and gives the Hub the join between one request and the runs it caused. A record that cannot answer "what produced this, and could it be produced again" has failed.

## Reader

Two readers, served by the same text. The first is a researcher or an auditor who has a result in hand and wants to know what stands behind it; they have never seen ChRIS and may never have used `git`. The second is an engineer who will build or change the record and needs to know what it must hold and what it must never hold. For both, the chapter explains each idea before it uses it.

## Words

Provenance: the record of how a result was produced, including its inputs, software versions and processing steps (glossary). Run record: what is kept about one run of one command or application. Lineage: the chain of run records from a result back to the data that entered the site. Dataset: in `datalad`, a directory whose history is kept by `git` and whose large files are kept by `git-annex`. Key: the name `git-annex` gives a file's content, by default a hash of its bytes. Join: what the Hub keeps to connect one request to the runs it caused at each Spoke. Each word is defined in the chapter where the reader first needs it, and nowhere earlier.

## Arc

### Introduction

1. What provenance is, and why it matters here. A record of the people, the things and the activities involved in producing a result. The standard model has three parts: the thing produced or used, the activity that used and produced, and the agent responsible. In HARBOR the record carries more weight than usual, because the researcher cannot open the inputs to check. Sources: `provDM`, tenets 6 and 7.

2. Where the record breaks in a federation. Follow one request from the Hub to two Spokes and back, and mark the three breaks: the site boundary, names that move, and time. Tenet 1 already assigns run records and provenance to the Hub, and tenet 7 asks that a saved cohort tell a missing reply from zero matches. Neither says how. Sources: tenets 1 and 7, the execution, search and federation chapters.

3. What ChRIS keeps. For every run: the run it followed, or for a run that joins several, each of the runs it takes as input, the application and its version, each parameter, the owner, the compute resource and the times. The runs of one analysis form a tree called a feed. The chapter shows this from the code. It also shows two things the code does that a federation cannot live with: the application's image is recorded by a name that can be moved to a different image, and deleting a run deletes the runs that followed it together with their records. Sources: `cubePluginInstances`, `cubePlugins`.

4. What `datalad` is. A system for managing code, data and the relation between them, built on `git` and `git-annex`, and the established answer to this problem in research imaging. The chapter introduces it for a reader who has not met it and says in one paragraph what it does. Sources: `halchenko2021datalad`.

5. What this design adds. It joins the two. ChRIS knows what ran; `datalad` knows how to keep that knowledge so it survives, travels and can be checked. The design maps one onto the other and adds the one thing neither has, the join across sites.

### Methods: how `datalad` keeps a record

6. Content apart from history. In a dataset, `git` keeps the names of files and their history, and `git-annex` keeps the content. What `git` holds for a large file is a pointer to a key, and the key is by default a SHA-256 hash of the content. A key can therefore never come to mean different bytes. A file's name can: the same path may point to a different key in a later commit. A record that must stay true names the key, or the path together with the commit. A separate branch records which copies of the dataset hold which content, including content that is gone for good. Central figure: one dataset drawn as two parts, history and content, with a key joining them. Sources: `gitAnnexHowItWorks`, `gitAnnexBackends`, `gitAnnexInternals`.

7. The run record. `datalad run` executes a command and records its effect on the dataset. The record is written into the history itself, in the message of the commit that holds the outputs, as a block a program can read: the command, the dataset, the inputs, the outputs, the directory and the exit status. One real record is shown verbatim and each field explained once. Sources: `dataladRun`, `dataladHandbookRun`.

8. Software as an input. `datalad containers-run` runs the command in a container and records the container image as an input of the run, so the software is in the record on the same terms as the data. Whether the image is held by content in the dataset or only named is stated from the source, because the first break in ChRIS's own record is exactly this. Sources: `dataladContainersRun`.

9. A record that outlives its content. Content can be dropped from a dataset while its name, its key and its history remain in `git`. The record then says what the file was and that it is no longer here, which closes the third break. Sources: `gitAnnexHowItWorks`, `gitAnnexInternals`.

10. Running it again. `datalad rerun` executes a recorded command again. It judges success by the exit status, and comparing the new outputs with the old is a separate step that the user performs. The chapter states this limit here, because point 18 depends on it. Sources: `dataladRerun`.

### Methods: the record in HARBOR

11. A ChRIS run as a run record. One table maps each to the other: a feed to a dataset, a run to a commit, the run it followed to the commit's parent, a run that joins several inputs to a commit with a parent for each of them, the application's image to a container input, the parameters to the command, the owner and the site to fields of the record. ChRIS stays the system that schedules and runs; the dataset is the durable form of what it did. What is built and what is proposed is stated once, at the head. A run that joins the outputs of several runs is the hard case: ChRIS assembles its output itself from every input run, so a record with one parent would lose the others. The mapping keeps every input and is tested on a case with two. Sources: `cubePluginInstances`, the ChRIS server's `assembly.py` at commit eb828a2 (the class `TopologicalMerge`, read), `dataladRun`, `dataladContainersRun`, the execution chapter.

12. Lineage inside one site. The first record is ingestion: where a study came from and what was done to it on the way in. Every copy made of it, a de-identified copy or a copy reduced for viewing, is a run with a record, so nothing is at a site without a line back to its arrival. Second figure: one study, its copies, an analysis and a result, as a history with the record of each step beside it. Sources: the data chapter, the visualization chapter, tenet 3.

13. Lineage across sites. A request at the Hub gets one identifier. Each Spoke that runs it writes that identifier into its run record. The Hub keeps the join: the request, the cohort manifest it used, which Spokes were asked, which answered, and the identifier of each run. Because history is separate from content, a Spoke can let its history be read without releasing a byte of data; whether it does is the provider's choice. Third figure: one request, two Spokes, the join in the middle. Sources: tenets 1 and 7, the federation and search chapters, `gitAnnexHowItWorks`.

14. What the record must not carry. A record that leaves a site is egress. A run record holds file names and a command line, and either can hold a patient's identifier. The design says what names and commands may contain, and how a record is checked before it leaves. A count small enough to point at a person is suppressed like any other result. Sources: tenet 5, the security chapter.

### Results

15. One site. A real feed is written as a dataset and read back as lineage, from a result to the study that entered. Reported as run or as planned.

16. Two sites. One request made at the Hub is traced to its runs at a Spoke and back, through the join alone, with no data crossing. Reported as run or as planned.

17. A rerun. The same record is run again. The measure is whether the outputs have the same keys, and when they do not, whether the record names the cause. Reported as run or as planned.

### Discussion

18. What `datalad` gives and what it leaves. It gives content named by hash, a record inside the history, software as an input, and a record that survives its content. It leaves three things to this design. A rerun is judged by exit status, so the comparison of outputs has to be added. The record is text in a commit message, so nothing stops an identifier being written into it. And `datalad` works on a tree of files in a directory, where ChRIS runs applications on storage of its own, so the place where the two meet has to be built.

19. Integrity and erasure. A history kept by `git` is hard to alter without the alteration showing, which is what an auditor wants. The same property makes a record hard to remove when a provider or a patient has the right to have it removed. The chapter states the conflict and how the design answers it.

20. Cost. What a record weighs for each run, how a dataset behaves as runs and files grow in number, and what keeping the record after the data are gone asks of a provider. Measured, not estimated.

21. Limits. An application that calls a service, or computes on hardware that does not repeat its arithmetic exactly, can give different outputs from the same record; the record can say this and cannot cure it. The provenance of a model trained across sites is harder than that of one run, and the chapter says what decision 0002 needs from it and does not claim to supply it.

### Conclusion

22. The spine restated as a result, in three sentences. No new material.

### Abstract

Written last, from the finished chapter: problem, design, present status, in one paragraph that reads alone.

## Outside this chapter

Who the requester is and how a site recognizes them belong to the identity chapter. How a run is scheduled and recovered belongs to the execution chapter. How a cohort is defined and saved belongs to the search chapter; this chapter uses the manifest and does not design it. The log of who signed in and who looked at what is an audit log and belongs to the security chapter; provenance records how results were made, not who viewed them. How a viewing copy is made belongs to the visualization chapter; that it has a record belongs here. Using `datalad` to distribute or publish datasets is not covered; the chapter uses it for the record alone.

## Voice

One result is followed backward, from the researcher's screen to the study's arrival at a site. Built and proposed are stated once per section, at its head, not sentence by sentence. Each section makes one claim and gives its evidence. No hedges that a citation already covers. The name of a tool is set in code type and in the lowercase form a person types, as `datalad`, `git` and `git-annex` are here. The first Methods part describes `datalad` as it is and proposes nothing; the second proposes and says so. Target length is eight pages.

## Sources

Every source is opened and checked before it enters `bibliography/references.bib`. Code is cited at a pinned commit. Opened and checked, to be entered: `provDM`, the W3C recommendation PROV-DM of 30 April 2013, for the definition of provenance and its three core types. `halchenko2021datalad`, Halchenko and thirty-two co-authors, "DataLad: distributed system for joint management of code, data, and their relationship", Journal of Open Source Software 6(63), 3262, 2021, doi 10.21105/joss.03262; the citation is verified and the body of the paper is still to be read before any sentence is drawn from it. `dataladRun`, the manual page of `datalad run`, for what is recorded, that the record goes in the commit message by default, and the option to write it to a file under `.datalad/runinfo`. `dataladHandbookRun`, the DataLad Handbook's chapter on `datalad run`, for a run record as it appears in the history and its fields. `dataladRerun`, the manual page of `datalad rerun`, for success judged by exit status and comparison of outputs left to the user. `dataladContainersRun`, the manual page of `datalad containers-run`, for the image recorded as an input of the run; the page does not say the image is identified by a hash, and the chapter must settle that from the source before it claims it. `gitAnnexHowItWorks`, `gitAnnexBackends` and `gitAnnexInternals`, the `git-annex` documentation, for the pointer kept in `git`, the key, SHA256E as the default, and the branch that records where content is. `cubePluginInstances` and `cubePlugins`, the files `plugininstances/models.py` and `plugins/models.py` of the ChRIS backend at commit `8e14defa61a1104e0f346bf72af313ce1986916f`, for what a run records, for the image recorded by name, and for deletion that cascades to later runs. Wanted and not yet cited, because the source could not be opened: Wagner and colleagues, "FAIRly big", Scientific Data, 2022, as evidence of `datalad` provenance used on a large imaging cohort; and a statement in the `datalad` documentation itself that dropping content keeps the file's record, which today rests on the `git-annex` pages.
