"""Read the separate private evidence archive as data. No extraction or native calls."""
from pathlib import Path
import csv, hashlib, io, json, re, sys, zipfile

if not __debug__:
    sys.exit("Run without -O so verification assertions are enabled.")
root = Path(__file__).resolve().parent
if len(sys.argv) != 2:
    sys.exit("Usage: python3 compare_evidence.py PATH_TO_EVIDENCE_ZIP")
digest = lambda data: hashlib.sha256(data).hexdigest()
data = Path(sys.argv[1]).read_bytes()
parent = digest(data) == "53a75a2bb87e261af29e701fdd0cab2e34ecccfc3eb76b6b3ad9dfe26ccf8d1e"
assert parent or digest(data) == "6b4d15aee0cac3d7db1d2fd666031888db754b6be753769960c2480c066bb6c7"
count = 114 if parent else 113
z = zipfile.ZipFile(io.BytesIO(data))
read = z.read
def j(name):
    return json.loads(read(name))
names = set(z.namelist())
assert len(names) == len(z.namelist()) == count
manifest = [line.split("  ",1) for line in read("SHA256SUMS").decode().splitlines()]
assert len(manifest)==count-1 and {p for h,p in manifest} == names-{"SHA256SUMS"}
for h,p in manifest:
    assert digest(read(p)) == h, p
index = j("SOURCE-AND-DERIVATIVE-HASHES.json")
assert set(index)==names-{"SHA256SUMS","SOURCE-AND-DERIVATIVE-HASHES.json"}
for p,info in index.items():
    assert digest(read(p)) == info["derivative_sha256"], p
    if info["method"]=="byte-exact":
        assert info["original_sha256"]==info["derivative_sha256"],p
print("PASS archive, manifest entries", len(manifest), "provenance records", len(index))

stages=[]
for stage in (4,5):
    rows=list(csv.DictReader(io.StringIO(read(f"bootstrap/stage{stage}-output.csv").decode())))
    outputs={row["path"]:row for row in rows}
    assert len(outputs)==len(rows)==837
    stages.append(outputs)
    a=j(f"bootstrap/stage{stage}-recovery.public.json")["archive"]
    assert a["tar_members"]==847+stage and a["manifest_entries"]==846+stage
    assert outputs["rattle"]["sha256"]==a["compiler_sha256"]=="f33002fbf311d44a0c1d4df229dbcbed5bdb06e401a992fb12f615fdc35747e0"
assert stages[0]==stages[1]
print("PASS 837 matching output records per stage, counts and compiler digest")
logic=j("logic/mappings-and-file-hashes.json")
mapping=j("logic/map.normalized.json")
hist=[s.split() for s in read("logic/linux-logic.hashes").decode().splitlines()]
assert len(hist)==len(mapping)==len(logic)==42
assert {r["module"]:r["path"] for r in logic}==mapping
assert sum(len(r["files"]) for r in logic)==1759
for r in logic:
    header,=[line for line in hist if line[0]==r["module"]]
    assert header[1]==r["historical_root_sha256"]
    assert sorted(header[2:])==sorted(f["path"] for f in r["files"]),r["module"]
    assert all(re.fullmatch("[a-f0-9]{64}",f["sha256"]) for f in r["files"])
print("PASS 42 roots and 1,759 file records (metadata only)")
assert b"doesn't answer" in read("cases/R020/theorem.log")
assert read("cases/R020/app.rt")==read("cases/R021/app.rt")==read("cases/R022/app.rt")==read("cases/R023/app.rt")
assert b"module `Rattle.core`: not found" in read("cases/R022/theorem.stderr")
receipts={}
for path in sorted(names):
    if not path.endswith(".receipt.public.json"):
        continue
    rec=j(path)
    prefix=path.split(".receipt.public")[0]
    receipts[prefix]=rec
    for field,suffix in [("argv",".argv.normalized.json"),("stdout",".stdout"),("stderr",".stderr")]:
        assert rec[field+"_sha256"]==index[prefix+suffix]["original_sha256"],prefix+suffix
assert len(receipts)==12
assert [receipts["cases/R021/"+x]["native_returncode"] for x in ("theorem","verdict","executable")]==[0,0,7]
assert receipts["cases/R022/theorem"]["native_returncode"]==1
print("PASS R020 setup diagnostic, R021 explicit proof, R022 import error and 12 receipt provenance links")
matrix={r["record"]:r for r in j("cases/fixed-contract-results.json")}
binary=j("cases/executable-comparison.json")
commands=set()
with (root/"results.csv").open(encoding="utf-8") as f:
    rows=list(csv.DictReader(f))
assert len(rows)==len(matrix)==4
for row in rows:
    case=row["record"]
    folder="cases/"+case+"/"
    for filename in ["app.rt","proofs/Lib.antt"]:
        assert read(folder+filename)==(root/"fixtures"/case/filename).read_bytes()
    assert read(folder+"CONTRACT-LINE.utf8")==read(folder+"app.rt").splitlines(True)[1]
    args=j(folder+"theorem.argv.normalized.json")
    assert args.count("--logic")==42
    assert dict(args[i+1].split("=",1) for i,v in enumerate(args) if v=="--logic")==mapping
    commands.add(tuple(s.replace(case,"CASE") for s in args))
    record=matrix[case]
    assert row["body"]==record["body"]
    digits=len(row["peak_MiB"].split(".")[1])
    assert round(record["peak_build_group_MiB"],digits)==float(row["peak_MiB"])
    for phase,column in [("theorem","theorem_exit"),("verdict","verdict_exit"),("executable","program_exit")]:
        if not row[column]:
            assert folder+phase not in receipts and phase not in record["native"]
            continue
        rec=receipts[folder+phase]
        assert rec["native_returncode"]==int(row[column])==record["native"][phase]["exit"]
        if phase!="executable":
            assert round(rec["wall_seconds"],2)==float(row[phase+"_seconds"])
    if row["program_exit"]:
        v=j(folder+"verdict.argv.normalized.json")
        assert v[v.index("--fuel")+1]=="0" and "--no-fallback" in v
        assert receipts[folder+"verdict"]["artifact"]==binary[case]
    else:
        err=read(folder+"theorem.stderr").decode()
        assert "goal returns" in err and "result ≡ 7" in err and "where result = "+row["body"] in err
        assert "The hypotheses hold, and the goal fails" in err
        assert receipts[folder+"theorem"]["artifact"] is None
    print("PASS",case,"inputs, phases and measurements")
assert len(commands)==1
assert binary["byte_identical"] and binary["R023"]==binary["R026"]
assert binary["R023"]["sha256"]=="068fe3199ed8306394534f03b8c4a6f3912d869410aabfbd876e09ec6679cbbf"
infra=[j(n)["result"] for n in sorted(names) if n.startswith("infrastructure/")]
assert len(infra)==6 and [r["regressions"] for r in infra[:4]]==[5,8,7,9]
assert (infra[4]["cli_checks"],infra[4]["helper_checks"],len(infra[5]["scenarios"]),infra[5]["historical_files_unchanged"])==(8,7,6,38)
print("PASS six infrastructure summaries. No live proof or binary execution.")
