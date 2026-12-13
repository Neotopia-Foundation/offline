"""Offline regression check of the guide and no-agent downloaders on dummy data."""
import hashlib
from pathlib import Path
import re
import subprocess
import tempfile

repo = Path(__file__).resolve().parents[1]
guide = (repo / "neotopia-offline.md").read_text(encoding="utf-8")
blocks = [s for s in re.findall(r"^\x60{3}bash\n(.*?)^\x60{3}", guide, re.S|re.M)
          if "Usage: fetch.sh <ROOT>" in s]
if len(blocks) != 1:
    raise SystemExit("Expected one embedded fetch.sh")
downloader = (repo / "no-agent/fetch.sh").read_text(encoding="utf-8")

def check(ok, detail):
    if not ok:
        raise AssertionError(detail)

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def run_one(label, script):
    with tempfile.TemporaryDirectory(prefix="isolation-") as tmp:
        work = Path(tmp)
        local_bin = work / "bin"
        local_bin.mkdir()
        # Explicitly disallow network commands. Only the header is in the manifest.
        for command in ["curl", "aria2c", "wget"]:
            shim = local_bin / command
            shim.write_text('#!/bin/sh\necho attempted > "$HOME/network-attempt"\nexit 99\n')
            shim.chmod(0o700)
        env = dict(PATH=f"{local_bin}:/usr/bin:/bin", HOME=tmp, TMPDIR=tmp, LC_ALL="C")
        source = work / "fetch.sh"
        source.write_text(script)
        manifest = work / "empty.tsv"
        manifest.write_text("dest\turl\tlicence\tnote\n")
        root = work / "drive" / "NeotopiaOffline"
        public = root / "01_guides" / "PL" / "sample guide.txt"
        public.parent.mkdir(parents=True)
        public.write_text("Test guide. No user data.")
        container = root.parent / "private-example.hc"
        mounted = root.parent / "fake-volume" / "sample-sensitive.txt"
        mounted.parent.mkdir()
        backup = root.parent / "previous-copy.zip"
        outside = [container, mounted, backup]
        for idx, file in enumerate(outside):
            file.write_text("FAKE-PRIVATE-MARKER-" + str(idx))
        for iteration in [1, 2]:
            if iteration == 2:
                container.write_text("FAKE-PRIVATE-MARKER-UPDATED")
            before = {f: (digest(f), f.stat().st_mtime_ns) for f in outside}
            result = subprocess.run(
                ["/bin/bash", str(source), str(root), str(manifest)], cwd=work, env=env,
                capture_output=True, timeout=5, stdin=subprocess.DEVNULL,
            )
            check(not (work / "network-attempt").exists(), "unexpected network command")
            check(result.returncode == 0 and not result.stderr, result.stderr[:1000])
            check(not (root / "_log/.lock").exists(), "lock left behind")
            check((root / "_log/failed.tsv").read_bytes() == b"", "unexpected failure")
            check((root / "MANIFEST.tsv").read_bytes() == manifest.read_bytes(), "manifest mismatch")
            sums = (root / "SHA256SUMS.txt").read_text().splitlines()
            expected = {f"{digest(path)}  ./{path.relative_to(root)}"
                        for path in [root / "MANIFEST.tsv", public]}
            check(set(sums) == expected and len(sums) == len(expected), (sums, expected))
            data = result.stdout + result.stderr + b"\n".join(f.read_bytes() for f in root.rglob("*") if f.is_file())
            for f, (checksum, mtime) in before.items():
                check((digest(f), f.stat().st_mtime_ns) == (checksum, mtime), "changed private file")
                for marker in (checksum.encode(), f.name.encode(), b"FAKE-PRIVATE-MARKER"):
                    check(marker not in data, "private marker in library or downloader output")
        print(f"{label}: OK initial build + rerun, only the library was checksummed. No private names, data or hashes. No network commands.")
run_one("Guide", blocks[0])
run_one("No-agent", downloader)
