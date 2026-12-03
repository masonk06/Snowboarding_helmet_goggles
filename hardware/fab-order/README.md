# Order-ready PCBs

One Gerber zip per board. Upload each zip as its **own** order line. The combined two-board zips in `kicad/fab/` and `option-bluetooth-wireless/kicad/fab/` count as a panel of different designs, and most fabs charge extra for that.

| Folder | Board | Size | Order it if you're building… |
| --- | --- | --- | --- |
| `SnowHUD_Goggle_Cable_r0.2/` | Goggle, XIAO RP2040, cable | 30.6 × 29.6 mm | the cable version |
| `SnowHUD_Goggle_Wireless_W0.1/` | Goggle, XIAO ESP32S3 + LiPo | 30.6 × 32.6 mm | the wireless version |
| `SnowHUD_Jacket_r0.2/` | Jacket, ESP32-S3 + sensors | 66.1 × 63.6 mm | **either version** (for wireless, leave J4 unpopulated) |

The wireless jacket board is the cable jacket board with J4 removed. Nothing else differs, so one jacket design covers both options.

Each folder contains `<name>-gerbers.zip` (Gerbers + Excellon drill, mm), the loose files, a drill map PDF and a top render.

## Checks run (2026-11-30)

- DRC on each split board: 0 violations, 0 unconnected. The only warning is a library-table notice from the temporary split folder.
- Source boards: 0 DRC violations, 0 unconnected, 0 schematic-parity issues.
- Silkscreen stroke was raised from 0.12 mm to 0.15 mm (fab minimum) in both source PCBs (`scripts/fix_silk.py`).
- Min track 0.30 mm, min drill 0.30 mm, min annular ring 0.15 mm. These are within JLCPCB, PCBWay and OSH Park standard 2-layer rules.

## Order settings (JLCPCB / PCBWay)

| Setting | Value |
| --- | --- |
| Layers | 2 |
| Thickness | 1.6 mm (0.8 mm is fine for the goggle board if you want it thinner and lighter) |
| Min track/spacing, min hole | Defaults (6/6 mil, 0.3 mm) |
| Surface finish | HASL lead-free (or ENIG) |
| Solder mask / silk | Any color |
| Quantity | 5 (minimum) |
| Order number on silk | "Specify a location" or "Remove" (there is free silk space) |
| Stencil / assembly | Not needed. Everything is through-hole except R1, R2 and C1 (0603) on the wireless goggle board, which can be hand-soldered. |

## ⚠️ Before you pay

The footprints come from datasheets, not from measuring the owned boards. Do the [verification checklist](../kicad/README.md#verify-before-ordering) first. At minimum:

- Print each `-top.png`, or `File → Plot` at 1:1, and lay the real ESP32-S3 DevKit and XIAO on it. Check the ESP32 row spacing (22.86 mm) and the XIAO row spacing (15.24 mm).
- Check the GPS / GY-521 / BMP280 / OLED pin orders against the silkscreen.

## Regenerating

```bash
PY="C:/Program Files/KiCad/10.0/bin/python.exe"
"$PY" scripts/split_boards.py kicad/SnowHUD.kicad_pcb fab-order/work SnowHUD_Goggle_Cable_r0.2:0:135 SnowHUD_Jacket_r0.2:135:300
"$PY" scripts/split_boards.py option-bluetooth-wireless/kicad/SnowHUD_Wireless.kicad_pcb fab-order/work SnowHUD_Goggle_Wireless_W0.1:0:137
# then kicad-cli pcb export gerbers / drill on each split board (see ../kicad/README.md)
```
