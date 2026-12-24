"""Download the public benchmark at one fixed commit into upstream/.

Files are only unpacked, never run. The Apache 2.0 licence comes with them.
"""
import io
import os
import shutil
import sys
import urllib.request
import zipfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import COMMIT, REPO_ZIP, UPSTREAM

req = urllib.request.Request(REPO_ZIP + COMMIT, headers={"User-Agent": "python-urllib"})
blob = urllib.request.urlopen(req, timeout=60).read()
archive = zipfile.ZipFile(io.BytesIO(blob))
prefix = archive.namelist()[0].split("/")[0] + "/"

if os.path.isdir(UPSTREAM):
    shutil.rmtree(UPSTREAM)
base = os.path.realpath(UPSTREAM)
count = 0
for info in archive.infolist():
    name = info.filename[len(prefix):]
    if not name or info.is_dir():
        continue
    target = os.path.realpath(os.path.join(UPSTREAM, name))
    if os.path.commonpath([base, target]) != base:
        raise SystemExit("Refused a path outside the folder: " + info.filename)
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "wb") as f:
        f.write(archive.read(info))
    count += 1

if not os.path.isfile(os.path.join(UPSTREAM, "LICENSE.txt")):
    raise SystemExit("The licence file is missing from the download")
print(f"Fetched {count} files at commit {COMMIT[:10]}, licence included")
