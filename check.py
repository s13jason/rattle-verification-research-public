"""Offline consistency checks for the four reconstructed Rattle cases."""
import csv
from decimal import Decimal
from hashlib import sha256
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CASES = ("R023", "R024", "R025", "R026")
CONTRACT = "dd34c94311f555eda455a4bf8d4436a2b5d8c77915b38bbdcff8a9a9c4176316"
REFERENCE = "098c4d9641cf0df432d0ceae43a297178c4a99cea4672166c86adbf99ad0b013"


def require(condition, detail):
    if not condition:
        raise SystemExit(f"FAIL {detail}")


def check_manifest():
    required = {"LICENSE", "NOTICE", "upstream/LICENSE.txt", "upstream/NOTICE.txt", ".gitattributes", "AUDIT.md", "CITATION.cff", "README.md",
                "Rattle-Ramsamooj.pdf", "Rattle-Ramsamooj.md", "check.py", "compare_evidence.py", "results.csv"}
    required.update(f"fixtures/{case}/{name}" for case in CASES
                    for name in ("app.rt", "proofs/Lib.antt"))
    for line in (ROOT / "SHA256SUMS").read_text(encoding="utf-8").splitlines():
        digest, _, name = line.partition("  ")
        name = name.removeprefix("./")
        require(name in required, f"unexpected or duplicate entry {name}")
        path = ROOT / name
        require(path.resolve() == path and path.is_file(), name)
        require(sha256(path.read_bytes()).hexdigest() == digest, name)
        required.remove(name)
    require(not required, f"missing manifest entries {sorted(required)}")
    print("PASS package checksums and required file coverage")


def check_case(row):
    folder = ROOT / "fixtures" / row["record"]
    source = (folder / "app.rt").read_bytes()
    contract = source.splitlines(keepends=True)[1]
    require(sha256(contract).hexdigest() == CONTRACT, "frozen contract")
    body = row["body"].encode("ascii")
    expected = b"fn main() -> u8\n" + contract + b"{\n    " + body + b"\n}\n"
    require(source == expected, "source body")
    proof = (folder / "proofs/Lib.antt").read_bytes()
    require(proof == b"pub from native.List use lengths as default_tactic\n", "ruleset")

    operands = [int(x) for x in body.split(b" - ")]
    require(len(operands) in (1, 2) and all(0 <= x <= 255 for x in operands), "u8 operands")
    value = operands[0] - sum(operands[1:])
    require(0 <= value <= 255, "u8 result")
    accepted = value == 7
    observed = tuple(row[k] for k in ("outcome", "theorem_exit", "verdict_exit", "program_exit"))
    decision = ("accepted", "0", "0", "7") if accepted else ("return_rejected", "1", "", "")
    require(observed == decision, f"{row['record']} reported decision or exits")
    elapsed = Decimal(row["theorem_seconds"])
    require(elapsed > 0 and Decimal(row["peak_MiB"]) > 0, "measurements")
    require(bool(row["verdict_seconds"]) == accepted, "verdict timing presence")
    if accepted:
        require(Decimal(row["verdict_seconds"]) > 0, "verdict timing")
    print(f"PASS {row['record']} computed {value}, reported exits consistent")
    return source


def main():
    check_manifest()
    with (ROOT / "results.csv").open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    require([(r["record"], r["case"]) for r in rows] == list(zip(CASES, "ABCD")), "case order")
    a, _, c, d = map(check_case, rows)
    require(sha256(a).hexdigest() == REFERENCE, "reference digest")
    require(c[55:56] == b"2" and d == c[:55] + b"1" + c[56:], "one-byte edit at offset 55")
    times = [Decimal(r["theorem_seconds"]) for r in rows]
    combined = [t + Decimal(r["verdict_seconds"]) for r, t in zip(rows, times) if r["verdict_seconds"]]
    peak = max(Decimal(r["peak_MiB"]) for r in rows)
    require((sum(times), min(times), max(times), *combined, peak) ==
            tuple(map(Decimal, ("234.63", "54.16", "62.92", "96.38", "89.92", "736.8"))),
            "published timing or peak memory summary")
    print(f"PASS theorem total {sum(times)} s, mean {sum(times)/len(times):.2f} s, peak {peak} MiB")
    print("Offline consistency only. No compiler or prover was invoked.")


if __name__ == "__main__":
    main()
