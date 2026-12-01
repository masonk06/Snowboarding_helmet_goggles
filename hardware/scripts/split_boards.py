"""Split a two-outline SnowHUD .kicad_pcb into one .kicad_pcb per board for ordering.

Usage (KiCad 10 Python):
  python.exe split_boards.py <in.kicad_pcb> <out_dir> name:ymin:ymax [name:ymin:ymax ...]
Keeps every item whose bounding-box centre lies within ymin <= y < ymax (mm), deletes the rest,
refills zones and saves <out_dir>/<name>.kicad_pcb.
"""
import sys, os, pcbnew

src, out_dir, specs = sys.argv[1], sys.argv[2], sys.argv[3:]
os.makedirs(out_dir, exist_ok=True)
for spec in specs:
    name, ymin, ymax = spec.split(":")
    ymin, ymax = pcbnew.FromMM(float(ymin)), pcbnew.FromMM(float(ymax))
    b = pcbnew.LoadBoard(src)
    def outside(item):
        y = item.GetBoundingBox().GetCenter().y
        return not (ymin <= y < ymax)
    doomed = [i for i in list(b.GetFootprints()) + list(b.GetTracks()) + list(b.GetDrawings()) + list(b.Zones()) if outside(i)]
    for i in doomed:
        b.Remove(i)
    pcbnew.ZONE_FILLER(b).Fill(b.Zones())
    out = os.path.join(out_dir, name + ".kicad_pcb")
    b.Save(out)
    print(f"{out}: removed {len(doomed)} items, kept {len(b.GetFootprints())} footprints")
