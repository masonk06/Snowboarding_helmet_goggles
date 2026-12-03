"""Raise silkscreen text stroke and line widths to the 0.15 mm minimum of low-cost fabs (JLCPCB/PCBWay)."""
import sys, pcbnew
MIN = pcbnew.FromMM(0.15)
for path in sys.argv[1:]:
    b = pcbnew.LoadBoard(path); n = 0
    silk = (pcbnew.F_SilkS, pcbnew.B_SilkS)
    items = list(b.GetDrawings())
    for fp in b.GetFootprints():
        items += [fp.Reference(), fp.Value()] + list(fp.GraphicalItems())
    for it in items:
        if it.GetLayer() not in silk: continue
        if isinstance(it, pcbnew.PCB_TEXT) or isinstance(it, pcbnew.PCB_FIELD):
            if it.GetTextThickness() < MIN: it.SetTextThickness(MIN); n += 1
        elif isinstance(it, pcbnew.PCB_SHAPE) and 0 < it.GetWidth() < MIN:
            it.SetWidth(MIN); n += 1
    b.Save(path); print(path, "fixed", n)
