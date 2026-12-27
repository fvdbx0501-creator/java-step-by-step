#!/usr/bin/env python3
"""Compile full Main.java snippets from all lessons (JDK 21, without dependencies)."""
from pathlib import Path
import concurrent.futures
import re
import subprocess
import tempfile
root=Path(__file__).resolve().parents[1]
jobs=[]
for path in sorted((root/"lessons").glob("*/*.md")):
    source=path.read_text()
    blocks=re.findall(r"^\x60\x60\x60java[^\n]*\n(.*?)^\x60\x60\x60\s*$",source,re.MULTILINE|re.DOTALL)
    complete=[(n+1,b) for n,b in enumerate(blocks) if re.search(r"\bclass\s+Main\b",b) and re.search(r"\bstatic\s+void\s+main\s*\(",b)]
    if not complete:
        raise SystemExit(f"Нет полного примера: {path.relative_to(root)}")
    jobs.extend((path.relative_to(root),n,b) for n,b in complete)
def check(job):
    page,n,code=job
    with tempfile.TemporaryDirectory(prefix="java-course-") as tmp:
        source=Path(tmp)/"Main.java"
        source.write_text(code,encoding="utf-8")
        try:
            r=subprocess.run(["javac","--release","21","-encoding","UTF-8","Main.java"],cwd=tmp,capture_output=True,text=True,timeout=30)
        except subprocess.TimeoutExpired:
            return f"{page} #{n}: timeout"
        if r.returncode: return f"{page} #{n}:\n{r.stderr}"
    return None
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as executor:
    failures=[x for x in executor.map(check,jobs) if x]
for error in failures: print(error)
print(f"Скомпилировано {len(jobs)-len(failures)}/{len(jobs)} блоков Java.")
raise SystemExit(bool(failures) or not jobs)
