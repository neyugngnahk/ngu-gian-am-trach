"""Rebuild the local, portable game and authoring archive. Run from anywhere."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
import json

ROOT = Path(__file__).resolve().parents[2]
NAME = "Ngu-Gian-Am-Trach-02"
TARGET = ROOT.parent / (NAME+".zip")

def contents():
    keep = [
        "Choi-Ngu-Gian-02.cmd", "Mo-Storyboard.cmd", "BAT-DAU-02.md", "AGENTS.md",
        "exports/NguGianAmTrach_FullHouse.glb", "exports/NguGianAmTrach_ModularKit.glb",
        "NguGianAmTrach_Architecture.blend", "NguGianAmTrach_Characters.blend",
        "cot-truyen-v2.drawio"
    ]
    for f in keep:
        yield ROOT / f
    yield from ROOT.glob("*.docx")
    # The previous reviewers' documents and screenshots remain available for comparison.
    yield from sorted((ROOT/"game"/"reports").glob("*.md"))
    yield from sorted((ROOT/"game"/"reports").glob("*.jpg"))
    yield from sorted((ROOT/"game"/"characters").glob("*.jpg"))
    yield ROOT/"game"/"characters"/"audit.json"
    for name in ("game02", "storyboard", "renders_characters", "renders_v2", ".agents/skills/ngu-gian-am-trach-lookdev", "exports/characters", "scripts/characters"):
        for f in sorted((ROOT/name).rglob("*")):
            if f.is_symlink() or not f.is_file() or f.suffix not in {".js",".json",".html",".woff2",".mjs",".cjs",".blend",".py",".css",".glb",".md",".txt",".svg",".jpg",".png",".yaml"}:
                continue
            if any(p in ("__pycache__", "node_modules", ".venv") for p in f.parts):
                continue
            if name=="game02" and f.parent.name=="reports" and f.suffix==".md" and not f.name.endswith("-02.md") and f.name!="story.md":
                continue
            yield f

if __name__=="__main__":
    with ZipFile(TARGET,"w",compression=ZIP_DEFLATED,compresslevel=5) as archive:
        for f in contents():
            assert f.is_file() and f.resolve().is_relative_to(ROOT), f
            archive.write(f,NAME+"/"+f.relative_to(ROOT).as_posix())
    with ZipFile(TARGET) as archive:
        assert archive.testzip() is None
        for spec in json.loads(archive.read(NAME+"/storyboard/rig.json")).values():
            assert NAME+"/game02/characters/"+spec["file"] in archive.namelist()
        print(TARGET, len(archive.namelist()), TARGET.stat().st_size)

