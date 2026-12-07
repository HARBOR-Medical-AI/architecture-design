# HARBOR architecture design

**The architectural design of HARBOR: the tenets the design is held to, and the design documents that follow from them.**

HARBOR is a federated registry for medical imaging: data stays where it lives, and compute travels to it.

HARBOR is led by Boston Children's Hospital and the University of Utah, under a contract from the Advanced Research Projects Agency for Health (ARPA-H). The public site is at <https://www.harborhealth.cloud>.

## Start here: the tenets

**[HARBOR Tenets](TENETS.md)** are the nine standing rules applied to design, scope and partnership decisions. They are ranked: when two good options conflict, the lower-numbered tenet wins. Design work in this repository starts from them.

Read them here: [TENETS.md](TENETS.md)

## Terms used in the design

These are the terms as the tenets use them.

| Term | Meaning |
|---|---|
| Trusted Domain | An environment running the standard HARBOR software package. The federation is a network of them: the Hub and the Spokes. |
| Spoke | An institution's Trusted Domain. Its patient data is held and processed here, and stays here. |
| Hub | The central Trusted Domain. It runs the same package plus the fleet role: it registers Spokes, rolls out releases and monitors every environment. It holds metadata, counts, prices, run records and provenance, never studies. |
| Marketplace | Where applications, packaged as containers, are listed. |

## Status

This repository is new, and the tenets are its first document. Design documents will be added alongside them.

One point in the tenets is still open: tenet 3 marks the open-weight release of federated-training weights as needing a decision.
