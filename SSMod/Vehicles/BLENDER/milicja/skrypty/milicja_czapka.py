# Kaszkiet rosyjskiego milicjanta. W sprite'ach jest ustawiany pod glowe doklejana przez gre (sprite_gry.py).
CZ = [(1.694, .084, .107, -.002), (1.708, .087, .110, -.002), (1.724, .099, .122, -.004), (1.746, .106, .130, -.006), (1.766, .100, .122, -.004), (1.782, .072, .090, .0), (1.788, .022, .030, .002)]
sk = lambda p: V((p.x, p.y, p.z+.16*(p.y+.02)))
mk('czapka_glowna', *grid([[sk(V((a*sin(2*pi*j/24), c-b*cos(2*pi*j/24), z))) for j in range(24)] for z, a, b, c in CZ], True, True), M_CZAP, wg, sub=1)
rows = []
for r, dz in ((.0, .008), (.014, .006), (.028, .0), (.036, -.006)): rows.append([sk(V(((.088+r*.35)*sin(t), -.004-(.108+r)*cos(t), 1.704+dz-.006*(t/1.)**2))) for t in [radians(-62+124*j/14) for j in range(15)]])
mk('czapka_daszek', *grid(rows), M_CZAP, wg, sub=1, solid=.008, offs=0)
