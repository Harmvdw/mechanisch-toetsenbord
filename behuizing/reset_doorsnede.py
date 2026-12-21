# Doorsnede door de resetknop zoals het tot 21 dec 2026 was (sleuf in de wand): waarom het gat nu in het dak zit.
# Maten uit behuizing.py; uitvoer: afbeeldingen/resetknop_waarom_dakgat.png
import os, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyArrowPatch, Polygon as MPoly
plt.rcParams['font.family'] = 'DejaVu Sans'
# maten uit behuizing/behuizing.py (mm) en de print
xo, xi, xp = -83.66, -76.66, -75.66          # buitenwand, binnenwand, printrand op de hoogte van de resetknop
bodem, z_pcb0, z_pcb1, z_wand, z_plaat1 = 4.0, 7.5, 9.1, 12.6, 14.1
z_kap1, kap_dak = 24.1, 2.0
xr0, xr1 = -75.35, -71.85                     # huis resetknop (3,5 mm breed), 4,3 mm hoog tot bovenkant knopje
z_huis, z_knop = z_pcb1 + 3.5, z_pcb1 + 4.3
gat_z = z_pcb1 + 1.5; gat_r = 1.75
X0, X1 = -101.0, -57.0
fig, ax = plt.subplots(figsize=(11, 8.6), dpi=160)
alu = dict(facecolor='#d9dde2', edgecolor='#333', hatch='///', linewidth=1.0)
# bak: bodem + wand, met sleuf (Fusion: van het gat tot de bovenkant van de wand)
ax.add_patch(Rectangle((xo, 0), X1 - xo, bodem, **alu))
ax.add_patch(Rectangle((xo, bodem), xi - xo, gat_z - gat_r - bodem, **alu))
# plaat (boven de wand); boven de print is de plaat open (Pro Micro / OLED)
ax.add_patch(Rectangle((xo, z_wand), xp - xo, z_plaat1 - z_wand, **alu))
# kap: wand + dak
ax.add_patch(Rectangle((xo, z_plaat1), xi - xo, z_kap1 - kap_dak - z_plaat1, **alu))
ax.add_patch(Rectangle((xo, z_kap1 - kap_dak), X1 - xo, kap_dak, **alu))
# print
ax.add_patch(Rectangle((xp, z_pcb0), X1 - xp, z_pcb1 - z_pcb0, facecolor='#2f6b3a', edgecolor='#123', linewidth=1))
# resetknop: huis + knopje + pootjes
ax.add_patch(Rectangle((xr0, z_pcb1), xr1 - xr0, z_huis - z_pcb1, facecolor='#5a5a5a', edgecolor='#111', linewidth=1))
ax.add_patch(Rectangle(((xr0 + xr1) / 2 - 0.75, z_huis), 1.5, z_knop - z_huis, facecolor='#c0392b', edgecolor='#111', linewidth=1))
# pijlen
ax.add_patch(FancyArrowPatch(((xr0 + xr1) / 2, z_knop + 5.2), ((xr0 + xr1) / 2, z_knop + 0.15), arrowstyle='-|>', mutation_scale=22, color='#c0392b', linewidth=2.4))
ax.add_patch(FancyArrowPatch((xo - 9.0, gat_z), (xr0 - 0.15, gat_z), arrowstyle='-|>', mutation_scale=22, color='#1f5fbf', linewidth=2.4))
# maatlijnen
def maat(x0, x1, y, t, dy=0.6):
    ax.annotate('', (x0, y), (x1, y), arrowprops=dict(arrowstyle='<->', lw=0.9, color='#222'))
    ax.text((x0 + x1) / 2, y + dy, t, ha='center', va='bottom', fontsize=9)
def vmaat(x, z0, z1, t, dx=0.35):
    ax.annotate('', (x, z0), (x, z1), arrowprops=dict(arrowstyle='<->', lw=0.9, color='#222'))
    ax.text(x + dx, (z0 + z1) / 2, t, ha='left', va='center', fontsize=9)
vmaat(-60.6, z_knop, z_kap1 - kap_dak, '8,7 mm\ntot het dak')
maat(xo, xi, -1.4, 'wand 7')
# teksten
ax.text((xr0 + xr1) / 2 + 2.3, z_knop + 3.4, 'De knop werkt alleen als je\nhem van boven indrukt.\nDaarboven zit het dak\nvan de kap.', color='#c0392b', fontsize=10.5, va='center')
ax.text(X0 + 0.3, gat_z + 1.6, 'Door de sleuf in de wand\nkom je tegen de zijkant\nvan het knophuis.\nDaar gebeurt niets.', color='#1f5fbf', fontsize=10.5, va='bottom')
ax.text(-66.0, z_kap1 - kap_dak + 1.0, 'dak kap (2 mm)', fontsize=9, va='center', bbox=dict(facecolor='white', edgecolor='none', pad=1.2))
ax.text(-66.0, bodem / 2, 'bodem', fontsize=9, va='center', bbox=dict(facecolor='white', edgecolor='none', pad=1.2))
ax.text(-66.2, (z_pcb0 + z_pcb1) / 2, 'print 1,6 mm', color='white', fontsize=9, va='center')
ax.text((xo + xp) / 2, (z_wand + z_plaat1) / 2, 'plaat', fontsize=8.5, ha='center', va='center', bbox=dict(facecolor='white', edgecolor='none', pad=1.2))
ax.text(xr1 + 0.4, z_pcb1 + 1.2, 'resetknop\n6 × 3,5 mm\n(huis 3,5 breed)', fontsize=8.5, va='bottom')
ax.text((xo + xi) / 2, (bodem + gat_z - gat_r) / 2, 'wand', fontsize=9, ha='center', va='center', rotation=90, bbox=dict(facecolor='white', edgecolor='none', pad=1.2))
ax.text((xo + xi) / 2, gat_z + 1.05, 'sleuf 3,5 breed', fontsize=8, ha='center', va='center', bbox=dict(facecolor='white', edgecolor='none', pad=1.2))
ax.set_xlim(X0, X1); ax.set_ylim(-4.5, 27.5); ax.set_aspect('equal'); ax.axis('off')
ax.set_title('Rechterhelft, doorsnede door de resetknop (dwars op de linkerwand), maten in mm', fontsize=12, pad=12)
fig.text(0.5, 0.035, 'Bron: behuizing/behuizing.py en Fusion "Opzet 1-0-1" (sleuf in de wand tot de plaat); knop TVBP06 (2 pootjes, steek 6,5 mm, 4,3 mm hoog).', ha='center', fontsize=8.5, color='#444')
fig.savefig(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'afbeeldingen', 'resetknop_waarom_dakgat.png'), bbox_inches='tight', facecolor='white')
print('ok')
