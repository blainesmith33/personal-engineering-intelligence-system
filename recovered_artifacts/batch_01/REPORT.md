# PEIS historical recovery · Batch 1

Reviewed 2026-12-11 in America/Phoenix. This report covers the three authorized conversations. The archive still has ten conversations awaiting review. Historical assertions of completion and pasted test results are evidence of statements and reported runs only.

## Inventory and open work

- [301 preserved files with paths and classifications](metadata/files.md)
- [Individual artifact occurrences, existing copies and audit outcomes](metadata/artifacts.md)
- [Decisions, requirements, proposals, questions and optional features](metadata/decisions.md)
- [Outstanding evidence and follow-up](metadata/outstanding.md)
- [Central recovery register](../recovery_register.jsonl)
- [Graph inventory](metadata/nodes.jsonl) and [parent byte coverage](metadata/payload_coverage.jsonl)

## Baseline and verification

Local main was clean at eca60ee808a105f9aa4956577e5e07b5fa2429cd. Fetch and fast-forward to 2a08f763a7e962983ed9700f7da94fc9fcdf67ce brought 68 commits and added 65 files. HEAD and origin/main matched with 190 files, including 45 prior recoveries. No prior file was edited. The evidence checkpoint is 3fb9f8445692bdc97a2060b4fbf494abc055f72a.

| Conversation | Active Markdown messages | JSON nodes | Alternate nodes | Uploads |
|---|---:|---:|---:|---:|
| I · PEIS - Project Index | 48 | 74 | 0 | 6 |
| A · PEIS - IMP | 95 | 171 | 3 | 2 |
| B · PEIS - IMP cont a | 234 | 353 | 0 | 10 |

All 377 active message headings were matched in order to raw roles. The visible texts were checked against Markdown with image markers and surrounding display whitespace accounted for separately. The raw JSON is authoritative for exact extraction. Three additional nodes descend from A089, including one alternate assistant text A096 and two auxiliary nodes. A096 records 108 passing tests and proposes result storage integration with scaffold commands. A090 repeats the earlier test text before the active A091 reply. The two occurrences retain separate identifiers and times. Auxiliary nodes remain in the intact archives.

The verifier checked 1,137 register rows, including 1,114 text spans and 23 attachment or image-only references. It checked all 301 new evidence files against Git and all nine tool-returned parents against the archive, checkpoint, HEAD and working files. The nine rendered copies match the stated attachment sizes. Original upload bytes remain unauthenticated. Raw archives, raw node objects, decoded text payloads, excerpt spans and destinations have separate SHA-256 fields. Raw byte offsets and decoded UTF-8 byte offsets use half-open intervals. Payload line numbers are one-based. No whitespace trimming, encoding conversion of files or line-ending normalization is used for digest comparison.

A separate boundary pass checked the 288 fenced occurrences, including indented commands, against source delimiters. A003 authority.py and A017 enforcement.py end mid-response. Their surviving prefixes are preserved without added closers. The 60 closed Python file blocks comprise 44 baseline source matches and 16 preserved replacements. A line break immediately before a closing fence may serve as a separator when the baseline lacks a final LF. The register identifies that comparison explicitly. Additional Python snippets remain fragments. The 382 text parents have contiguous partitions covering every byte, including gaps and overlapping references. Unlabeled partition segments remain in the parent. Whole responses remain accessible even where a later excerpt uses a narrower boundary.

## Embedded evidence

The complete [IF1 paste](attachments/IF1/Pasted%20text.txt) contains the [Universal Design Document v1.0](excerpts/design/UNIVERSAL_DESIGN_DOCUMENT_v1.0.txt) on lines 1–328, [the intervening exchange](excerpts/prompts/IF1_starter_exchange.txt) on 329–344 and the [Implementation Chat Starter v1.0](excerpts/prompts/IMPLEMENTATION_CHAT_STARTER_v1.0.txt) from 345 to the end. The embedded request and later extraction are separate facts. No independent timestamp for the earlier exchange survives. The following locks are sections of v1.0. A separate original file for each remains unestablished.

| Lock | Section | Parent lines including separators |
|---|---|---:|
| 1 | Global authority model | 50–67 |
| 2 | Query analysis and routing | 68–102 |
| 3 | Promotion doctrine | 103–118 |
| 4 | Hardware and platform boundary | 119–138 |
| 5 | Evidence doctrine | 139–164 |
| 6 | Relationship model | 165–191 |
| 7 | Exit criteria | 301–308 |

IF2 contains a twelve-item ambiguity assessment. IF3 contains a [VALIDATED schema labeled Lock 8](excerpts/governance/IF3_LOCK_8_VALIDATED.txt), later numbered 9. IF4 contains [evidence binding labeled Lock 9](excerpts/governance/IF4_LOCK_9_EVIDENCE.txt), later numbered 10. The parent preambles and follow-up survive. The Index also supplies the retrieval failure candidate, proposed and final wording, final Locks 8–14, design and starter v1.1, setup procedures, a thirty-item retrospective and extractor discussion. Earlier numbering is retained, including conflicts with later references.

IMP contains core, record, runtime, test, storage and execution files, revised PlanRecord and registry implementations, a handoff, and an execution result lock. IMP cont a starts with a separately pasted handoff. B002 predates the A094 pasted questions. A095 and BF1 preserve different forms of the lock. BF2 contains pasted executor source matching A080 without the fence separator. BF5–BF7 preserve failed test runs. Later records include six result_record.py blocks, four CLI replacements, five temporary plan versions, model prompts, six pasted JSON proposals, startup and mount instructions and three displayed result records. The terminal JSON came through jq. Original serialized bytes remain unverified. B232–B234 contain the environment handoff, clarification questions and proposed answers. User approval of the final response is unconfirmed. No dedicated Codex task body was located.

## Previous recovery audit

Ten of the 45 previous recovery files were directly related, plus the v1.1 design in docs. Locks 9–14 match after the prior provenance header. The v1.1 starter matches through the closing offer with a final file newline. Both sides of each remaining comparison are retained. Each HTML table and JSON pair was independently reassembled and compared with the complete prior file and exact source span.

| Record | Difference | Side by side | Lossless comparison |
|---|---|---|---|
| I003 | Prior Lock 8 includes provenance, a separator and the NEXT STEP heading after final status. | [HTML](metadata/discrepancies/I003.html) | [JSON](metadata/discrepancies/I003.json) |
| I024 | Design v1.1 heading symbols, hard breaks and editorial additions differ. | [HTML](metadata/discrepancies/I024.html) | [JSON](metadata/discrepancies/I024.json) |
| A093 | Heading depth and “that block” versus “this block” differ. | [HTML](metadata/discrepancies/A093.html) | [JSON](metadata/discrepancies/A093.json) |
| A095 | Design-lock heading uses two hashes in the reply and one in the earlier recovery. | [HTML](metadata/discrepancies/A095.html) | [JSON](metadata/discrepancies/A095.json) |

## Interpretation and limitations

The 365 recovered occurrences map to 301 paths. Exact repeats share a destination. Counts include contextual, decision and audit records. A verified source occurrence does not establish authorship, implementation, runtime behavior, a complete historical original, or byte identity to an external attachment. Optional and deferred labels describe their cited historical moment. Later adoption remains open where indicated. Source-based dispositions are limited to Batch 1 and the baseline. No previous file is designated disposable.

Outstanding items include [nine screenshot references](metadata/screenshots/), nine unauthenticated original uploads, the earlier interrupted test_plan_record.py described in A059, the temporary execution result named in B125, potential earlier standalone locks, prior transcript sources and full stored forms of terminal displays. Search original account media exports, original device files and backups by the retained identifiers. BF3 and BF4 have equal sizes and distinct IDs. All nine image searches by exact name and ID found only their own archive. No available Git image path was identified. No screenshot was recovered. The remaining 35 previous recovery files await relevant batches.

## Register counts

| Classification | Rows |
|---|---:|
| RECOVERED_AND_VERIFIED | 365 |
| RECOVERED_UNVERIFIED | 0 |
| ALREADY_PRESENT_VERIFIED | 608 |
| DISCUSSED_NEVER_CREATED | 2 |
| DECIDED_NOT_IMPLEMENTED | 14 |
| PARTIALLY_IMPLEMENTED | 10 |
| OPTIONAL_NEVER_ADOPTED | 8 |
| REJECTED | 17 |
| DEFERRED | 6 |
| MISSING_RECOVERY_POSSIBLE | 0 |
| MISSING_SOURCE_NOT_LOCATED | 11 |
| INVESTIGATION_REQUIRED | 96 |

## Reproduction and Git history

Run `python3 recovered_artifacts/batch_01/metadata/verifyparents.py` from the repository root. Historical commands and code are inert archive material. No runtime tests were executed for this recovery.

The following commits precede this report. Its own commit is available through `git log -1 -- recovered_artifacts/batch_01/REPORT.md`.

```text
3fb9f8445692bdc97a2060b4fbf494abc055f72a Preserve nine complete PEIS Batch 1 paste payloads as returned by archive tools
33412554424a78236992743c638f8361c485c28a Extract Batch 1 design versions, embedded locks, prompts and handoffs with context
f6e787477d17062463e5947066e311ab335eae99 Preserve PEIS source replacements, interrupted fragments, launcher and command evidence
963dcbf6435d311c979ec04a110966f1cdca0fc5 Preserve Batch 1 proposed plans, test transcripts and displayed execution records
0ab1c17e2d916694b9ce9f0ea9b6a61495b3efb1 Preserve four source-bounded PEIS variants beside prior recovery copies
1e13c4ed652868003591abc36ab45f6e89821fc8 Record Batch 1 byte coverage, paired discrepancy texts and nine screenshot leads
e6e504c1def93ba92d8afd5cb17d59684ac64b7f Register Batch 1 sources, decisions, versions and unresolved evidence with byte verification
```

Batch 2 has not started.
