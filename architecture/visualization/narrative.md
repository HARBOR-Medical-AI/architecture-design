# Visualization: narrative

This file is the story of the visualization chapter. `README.adoc` in this directory carries the detail, the figures and the references; this file says what the chapter argues and in what order. A paragraph in `README.adoc` that serves no line here is cut. A change of argument is made here first, then in the chapter.

## Spine

Most people who use HARBOR look at data and do not take it. The person looking is usually signed in at the Hub, and the study they want to see is held in a Spoke. Whatever appears on a screen has left the site that holds it, so viewing is a release of data and the design has to say what is released. It is never the original. At ingestion, as a rule, each study is prepared for remote viewing: the Spoke makes a viewing copy, a second form of the study that is good enough to look at and intended to be poor for anything else. The form of that copy is the central choice of the chapter. Plain images are small, simple and easy to perturb, and they lose everything a DICOM viewer relies on. A reduced DICOM keeps that machinery working and keeps more that has to be cleaned. Each form is weighed on the same scales, and the design says which is made and when. Making an image coarser does not make it anonymous, so the steps that remove identifying text and features are separate and come first. Every copy keeps the geometry of its original, so a mark drawn on a copy lands on the original, and the marks stay at the Spoke. ChRIS serves the copies through DICOMweb, so that a DICOM viewer and `niivue` can both show them, and applications at the Spoke help a person annotate. A design in which looking at a study required the study to travel would have failed.

## Reader

Two readers, served by the same text. The first is an engineer or a privacy officer at a provider who has to decide whether to let people elsewhere look at the institution's studies; they want to know exactly what crosses the boundary. The second builds viewers, ingestion steps or annotation tools and wants to know what they are given to show and where marks go. For both, the chapter explains each idea before it uses it.

## Words

Original: the study as the provider gave it, after the site's de-identification. Viewing copy: a second form of a study, made at ingestion, reduced so that it serves looking and not computing. Reduction: lowering what an image carries, such as its resolution or the number of gray levels. Perturbation: a deliberate change to pixel values, such as added noise, that the eye tolerates and a computation does not. De-identification: removing or transforming what could identify a person (glossary); it is neither reduction nor perturbation. Geometry: the spacing, orientation and position that place an image in the patient. Window: the range of gray values shown on screen, which a radiologist changes to see bone, lung or soft tissue. Annotation: a mark a person makes on an image, such as a point, an outline or a label. Overlay: a result of analysis shown over an image, such as a segmentation. Each word is defined in the chapter where the reader first needs it, and nowhere earlier.

## Arc

### Introduction

1. Looking is the main use. A researcher searches, builds a cohort, submits a run and views results; at each step they look at images and download none. The person is at the Hub and the images are in Spokes. Sources: tenets 1 and 9.

2. Looking is a release. What a browser draws, the browser holds. So three different things can cross from a Spoke when someone looks: pictures of a screen drawn at the Spoke, a copy made for viewing, or the data. The chapter names the three, says what each costs and what each exposes, and uses them as its frame. Sources: tenet 5, the security chapter.

3. How DICOM is viewed today. A viewer asks a server for a study through DICOMweb, receives the images and their attributes, and lets a person scroll, change the window and measure. The site's DICOM server carries two such viewers, reached only by people signed in at that site. HARBOR's own interface, `argus` in the `mise` stack, has one image pane with two engines behind one seam: `cornerstone` for DICOM series and `niivue` for research volumes. The choice was made against stated requirements and a prototype, and the chapter cites that evaluation and does not repeat it. Today the pane is fed files through `mise`, and its source names DICOMweb as the one place that changes when the backend serves it. The ChRIS backend has begun a DICOMweb service of its own: at the commit examined it holds the study records, the query parser and the response format for searching, and it does not yet answer a request or return an image. Each of these assumes the viewer may have what the server holds. Sources: decisions 0007 and 0010, the data chapter, `dicomPS318Retrieve`, `cubeDicomweb`, `miseRendererEvaluation`, `argusImageEngine`, `niivue`.

4. What this design adds. A rule and a choice. The rule: every study is prepared for remote viewing at ingestion, and across sites only what was prepared is shown. The choice: the form of what is prepared.

### Methods: preparing a study at ingestion

5. The viewing copy, and the scales it is weighed on. The copy is made by an application at ingestion, like every other processing step, so it has a run record and a line back to its original. Each form is weighed on the same six scales: what a person can do with it (scroll, change the window, measure, see three dimensions), which viewers and services still work on it, how easily its pixels can be perturbed, how much it weighs, what it still exposes, and whether a mark on it can be carried to the original. Sources: tenet 3, the data and provenance chapters.

6. Plain images. Each slice becomes a JPEG or a PNG. The result is small, any browser shows it with no viewer at all, and its pixels are an ordinary array, so noise, blur or a watermark is a few lines of code. ChRIS already has an application that makes them. The costs: the window is fixed when the image is made, so each view of a study is a separate set; gray levels fall to 256 when the image is written at 8 bits, which is a choice of the conversion and not a limit of the format, since PNG also allows 16; the DICOM attributes are gone, which removes the identifiers in them by construction and also removes the geometry, so the geometry has to be written beside the images; and no DICOM viewer or service works on the result. Sources: `med2image`.

7. Reduced DICOM. The study is written again as DICOM, at lower resolution, with fewer gray levels or with lossy compression, under new identifiers and marked as derived. Everything built for DICOM keeps working: DICOMweb, the DICOM viewers, a window chosen by the person looking, measurement, and geometry carried in the standard place. The costs: the attributes travel with the pixels, so their cleaning has to be complete; a perturbation has to leave a valid object; the copy is larger than plain images; and a copy that looks like the original has to say plainly that it is not. Sources: `dicomPS318Retrieve`, the security chapter.

8. A reduced volume. The series is written as one volume in a research format, at lower resolution. `niivue` reads it directly and shows three dimensions and overlays. The DICOM attributes are gone, the geometry is in the volume's own header, and DICOM viewers do not read it. Sources: `niivue`.

9. Rendering on request. Nothing is stored. The server draws an image when asked, with the window, quality and size named in the request, as the DICOMweb standard provides. The cost moves from storage at ingestion to computation at every view, and what the server draws from, the original or a copy, is still a choice to state. Sources: `dicomPS318Retrieve`.

10. Perturbation. Why a provider would add noise: a copy that looks right to a person and is of less use to a computation would protect the value of the data. Whether a given amount of noise does that is not known. The chapter proposes it as a test: named settings, one named task, and the task's result on the original and on the copy. What it does not do: it does not hide who the patient is. How much is added is the provider's setting, and the chapter shows the same slice at several settings. Central figure: one slice in each form of points 6 to 8, with and without perturbation.

11. Reduction and perturbation are not de-identification. A coarse, noisy image of a person is still an image of that person. Text burned into the pixels survives, and so can a face rebuilt from a scan of the head. The DICOM standard names the two cleaning steps separately from the removal of identifying attributes. They run before any copy is made, and every copy is made from their output. Which steps a dataset needs is the security chapter's to set. Sources: `dicomPS315AnnexE`, tenet 5.

12. Geometry is kept. Whatever its form, a copy has the same place in the patient as its original. That one property is what lets a mark on the copy be carried to the original, and the chapter states it as a requirement on every application that makes a copy.

13. The choice. One table sets the four forms against the six scales. The design then says what is made: a reduced DICOM as the copy a person works on, because it keeps the viewers and services that exist; plain images for the quick look in a list of studies; a reduced volume made from the reduced DICOM when a person opens `niivue`. The provider sets how far each is reduced and perturbed. This is proposed.

### Methods: serving and viewing

14. DICOMweb in ChRIS. What the backend has today and what the design asks of it: to answer a search and to return the viewing copies, and only those, to a viewer. Originals are not reachable through this service from another site. How this sits beside the DICOMweb service of the site's DICOM server, which holds originals for the site's own people, is stated. Sources: `cubeDicomweb`, `dicomPS318Retrieve`, decision 0010.

15. The path of one view. A person at the Hub opens a study. The chapter follows the request to the Spoke and the copy back, and says at each step who allowed it, under which account the Spoke served it, what was sent, and what is kept afterward and where. Second figure: Hub, Spoke, and what crosses between them. Sources: the federation, identity and security chapters.

16. The viewer. One image pane in `argus`, the interface a person at the Hub uses, with `cornerstone` drawing DICOM series and `niivue` drawing volumes and overlays. Both engines are fed only viewing copies. What changes in the pane is its source: the DICOMweb service of point 14 in place of files. The viewers on the site's DICOM server stay inside the site. Sources: `argusImageEngine`, `miseRendererEvaluation`, `niivue`, decision 0007.

### Methods: annotation

17. Where a mark lives. A mark belongs to the study, so it is stored at the Spoke, keyed to the original and not to the copy. `argus` already writes a measurement as a DICOM structured report that names the slices it was drawn on, and reads one back. That form is kept. It raises the one problem this design has to solve: a mark drawn on a reduced DICOM names the copy's slices, which carry new identifiers, so carrying it home means translating both the identifiers and the position. The chapter says how, who made each mark, and who may see another person's marks. `niivue` has no measurement report, and the chapter says what a mark on a volume is stored as. Sources: `argusAnnotations`, `miseRendererEvaluation`, the provenance chapter.

18. Help with annotation. Annotating by hand is the slowest step of most imaging research. An application at the Spoke can do the first pass on the original at full fidelity, such as a segmentation, and its result is shown as an overlay on the copy. The person at the Hub corrects it on the copy, and the correction is carried to the original. The model sees the data and the person does not need to. Each mark records whether a person or an application made it. This is proposed. Third figure: an application's proposal, a person's correction, and both landing on the original.

19. Overlays. A result of analysis is shown the same way a study is: prepared for viewing at the Spoke, and laid over the copy.

### Results

20. One site. A study is ingested, its copies are made and it is viewed. The measures, for each form, are its size against the original and the time to the first image. Reported as run or as planned.

21. Across sites. A person at the Hub views a study held in a Spoke through DICOMweb. The measure is what crossed, counted in bytes and checked against the original: none of it. Reported as run or as planned.

22. What a copy is worth. Two tests, for each form and each setting of perturbation, of the claim that a copy is good for looking and poor for the rest: an analysis run on the copy and on the original, compared; and an attempt to recognize a person from the copy. Reported as run or as planned.

23. A mark comes home. A mark drawn on a copy is carried to the original, and the measure is the distance between where it was drawn and where it lands. Reported as run or as planned.

### Discussion

24. Security. What a determined viewer can still do: keep what the browser was sent, photograph the screen, gather many copies. What the design does about each and what it leaves to agreement between institutions.

25. Cost. Copies are stored for every study whether or not anyone ever looks. What each form adds to a site's storage, against what rendering on request would add to its computation.

26. Limits. A reduced copy is not for diagnosis, and the chapter says so plainly. A pathology slide is too large to send whole even reduced and is shown in tiles, which the design has to treat as a case of its own. Some work needs full fidelity; that work travels to the data as a run and does not bring the data to the viewer.

27. The alternative not taken. Drawing at the Spoke and sending only pictures of the screen exposes less and costs a rendering session at the Spoke for every viewer. The chapter says when a provider would need it and what would change.

### Conclusion

28. The spine restated as a result, in three sentences. No new material.

### Abstract

Written last, from the finished chapter: problem, design, present status, in one paragraph that reads alone.

## Outside this chapter

Which de-identification a dataset requires and how it is verified belong to the security chapter. Where ingestion steps run and how a study is stored and named belong to the data chapter. Who a viewer is and how a Spoke recognizes them belong to the identity chapter. How a request reaches a Spoke belongs to the federation chapter. The record of how a copy or a mark was made belongs to the provenance chapter. Searching for studies through DICOMweb belongs to the search chapter; this chapter uses the service to retrieve. Viewers and annotation tools offered as applications by others belong to the marketplace chapter.

## Voice

One person at the Hub is followed from opening a study in a Spoke to correcting a mark on it. Built and proposed are stated once per section, at its head, not sentence by sentence. Each section makes one claim and gives its evidence. Each form of copy is described in the same order, so that the table of point 13 only gathers what the reader has already seen. No hedges that a citation already covers. The name of a tool is set in code type and in the lowercase form a person types, as `argus`, `niivue`, `cornerstone` and `med2image` are here. Target length is eight pages.

## Sources

Every source is opened and checked before it enters `bibliography/references.bib`. Code is cited at a pinned commit. Opened and checked, to be entered: `dicomPS318Retrieve`, DICOM PS3.18 section 10.4, for rendered resources and the request parameters that set window, quality and viewport. `dicomPS315AnnexE`, DICOM PS3.15 Annex E sections E.3.1 and E.3.2, for the Clean Pixel Data and Clean Recognizable Visual Features options. `niivue`, the project's own description, for what it draws and which formats it reads, noting that it reads DICOM through a plugin and that its development has moved to a new repository. `cubeDicomweb`, the directory `chris_backend/dicomweb` of the ChRIS backend at commit `8e14defa61a1104e0f346bf72af313ce1986916f`, for the study records, the query parser and the DICOM JSON renderer, and for the absence of any route or retrieval there. `miseRendererEvaluation`, the document `docs/dicom-renderer-evaluation.adoc` of the `mise` repository at commit `0ceadd3c6d09f311060524f2c5efc825724d9b40`, for the requirements, the four renderers judged, the decision of 2026-09-09 and what the prototype showed. `argusImageEngine` and `argusAnnotations`, the files `engine.ts` and `cornerstoneAnnotations.ts` under `apps/argus/src/features/image` at the same commit, for the two engines behind one seam, the source that DICOMweb will replace, and measurements written and read as DICOM structured reports. `med2image`, the README of that tool at commit `2828c1c1a8c512ba5cf519182302d51e1be59d48`, for conversion of DICOM and NIfTI to JPEG and PNG and for its packaging as a ChRIS application. Already in the tree: decisions 0007 and 0010 and the data chapter, for the viewers on the site's DICOM server. Wanted and not yet cited, because the source has not been opened: the parts of the DICOM standard that say how a derived or lossily compressed image must be marked and identified; the definitions in the DICOM standard of the objects that store marks, which are the structured report `argus` writes, the segmentation object and the presentation state; the list of media types a rendered resource may take; and the 2019 report in the New England Journal of Medicine on recognizing research participants from reconstructions of their head scans, as the evidence that a face survives in such data.
