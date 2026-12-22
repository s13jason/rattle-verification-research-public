# Evidence review • 22 December 2026

The internal review used the operator’s original v0.2 evidence export and a separate Python checker. The parent archive matches the supplied SHA-256. Checking the package establishes consistency, not authenticity of the unexported originals.

| Claim | Offline check | Limit |
|---|---|---|
| Compiler agreement | 837 unique records in each stage agree on path, type, size, mode and SHA-256. The stage receipts list 851 and 852 archive members. | No compiler binaries or full archives were compared here. |
| Setup errors | R020 log reports an unanswered goal. R021 supplies a proof. R022 stderr reports a missing core module. | R020 native exit remains unknown. |
| Fixed inputs | All four source and proof pairs match the exported bytes. The C/D edit changes one digit at offset 55. The normalized theorem arguments agree after case substitution. | The final C/D variants were staged later. |
| Decisions | B and C identify false return goals. A and D have successful verdicts, exit 7 and matching 78,968-byte artifact records. | Direct binary equality was checked by the original exporter. |
| Timing | Twelve phase receipts for R021–R026 link to original command and stream digests. The main four cases agree with the CSV to displayed precision. | One timing per completed case. |
| Dependencies | All 42 module mappings agree with the command inputs. The inventory lists 1,759 file-hash records. | Underlying dependency bytes were withheld. |
| Infrastructure | Six summarized corrections match the reported counts. | Raw test suites and live launcher behavior were not rerun. |

## Chain of custody

- Original v0.2 evidence ZIP, 114 entries, SHA-256 `53a75a2bb87e261af29e701fdd0cab2e34ecccfc3eb76b6b3ad9dfe26ccf8d1e`
- Private v0.4 derivative, 113 entries, SHA-256 `6b4d15aee0cac3d7db1d2fd666031888db754b6be753769960c2480c066bb6c7`

The parent validator included local account names in a privacy filter. The derivative removes that file, revises its README and rebuilds the provenance index and checksum list. The other 110 entries are byte-identical to their parent entries. The embedded readiness report applies to the parent. A bounded text scan found no recurrence of the identified account names in the derivative. Neither archive is distributed. The public supplement contains the paper, study data, reconstructed inputs and offline review code.

## Reading the data

Blank CSV fields represent skipped phases. Theorem exit 1 is meaningful only with the corresponding diagnostic. The verdict exit and program exit are separate. Times are wall seconds and memory is the observed group peak. Missing historical details include the Stage 0 patch, the WSL startup cause and which R023 tactic branch succeeded. A live replication requires separate toolchain and environment preparation.
