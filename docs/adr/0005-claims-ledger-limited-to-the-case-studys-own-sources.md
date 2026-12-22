<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# 5. The claims ledger keeps only the rows that back the case study

- Status: accepted
- Date: 2026-12-22

## Context

`data/claims-ledger.csv` records the numbers and statements of the case study, each with its source and locator. Besides
those rows it carried 41 that belong to other subjects: 23 rows about web posts and articles on a vendor announcement and on
a laboratory's announcement (with passages copied from posts and replies by named people on public forums), 1 row
of the vendor's announcement, and 17 rows that check statements of three fly-connectome articles. None of them is a
source of a figure, of an input in `configs/estimates_inputs.json` or of the theory, and no other row derives from them.
Copies of what named private people wrote in public comments have a cost for them and no benefit for the study.

## Decision

1. The 41 rows are removed from `data/claims-ledger.csv`; the dictionary `data/claims-ledger.md` is recounted (rows,
   types, statuses, prefixes, source keys) and records the removal.
2. The ledger stays outside the seal (`REPRODUCIBILITY.md`), so the seal, the results and the tests that
   read the ledger are unchanged.
3. Versions already published keep the rows they were published with: the `v0.1.0` tag, its Zenodo record and the Git
   history still contain them. Rewriting published history or a published archive was not done; the change applies from
   this commit on.

## Alternatives considered

- Keep the rows: rejected, they back nothing in this repository.
- Rewrite the history and ask for the Zenodo record to be replaced: rejected, a published record is permanent by
  design and a rewrite would break every signed commit and every reference to the tag.

## Consequences

- A reader of the current files sees only rows that the study uses; a reader of `v0.1.0` sees the earlier ledger.
- The next release carries the smaller ledger and lists the removal in its notes.
