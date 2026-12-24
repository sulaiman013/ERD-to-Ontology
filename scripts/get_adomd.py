"""Fetches Microsoft's client library for Power BI models (ADOMD.NET) from NuGet into part-2/lib.

    python scripts/get_adomd.py

Only needed if you want to ask the Power BI model in Parts 2 to 4. Windows, .NET 8 or later, Power BI Desktop.
The files belong to Microsoft and have their own licence, so they are not part of this repository.
"""
import io
import json
import pathlib
import urllib.request
import zipfile

LIB = pathlib.Path(__file__).resolve().parent.parent / "part-2" / "lib"
PACKAGES = [("microsoft.analysisservices.adomdclient", "19.84.1"),
            ("microsoft.identity.client", "4.56.0"),
            ("microsoft.identitymodel.abstractions", "6.22.0")]
RUNTIME = {"runtimeOptions": {"tfm": "net8.0", "framework": {"name": "Microsoft.NETCore.App", "version": "8.0.0"},
                              "rollForward": "LatestMajor",
                              "configProperties": {"System.Globalization.Invariant": True,
                                                   "System.Globalization.PredefinedCulturesOnly": True}}}


def pick(names):
    """The folder with the newest .NET that is not newer than 8."""
    folders = {n.split("/")[1] for n in names if n.startswith("lib/") and n.endswith(".dll") and n.count("/") == 2}
    for wanted in ("net8.0", "net6.0", "netcoreapp3.0", "netcoreapp2.1", "netstandard2.0"):
        if wanted in folders:
            return f"lib/{wanted}/"
    raise SystemExit(f"No fitting .NET folder, only {sorted(folders)}")


LIB.mkdir(parents=True, exist_ok=True)
for name, version in PACKAGES:
    url = f"https://api.nuget.org/v3-flatcontainer/{name}/{version}/{name}.{version}.nupkg"
    with urllib.request.urlopen(url, timeout=60) as answer:
        package = zipfile.ZipFile(io.BytesIO(answer.read()))
    folder = pick(package.namelist())
    for entry in package.namelist():
        if entry.startswith(folder) and entry.endswith(".dll") and entry.count("/") == 2:
            (LIB / entry.rsplit("/", 1)[1]).write_bytes(package.read(entry))
            print(entry.rsplit("/", 1)[1], version)
(LIB / "engine.runtimeconfig.json").write_text(json.dumps(RUNTIME, indent=2), encoding="utf-8")
print("Ready:", LIB)
