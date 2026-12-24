# Jednorazowo: bron 108 tylko po ulepszeniu dobudowki rakietowej (technologia pomocnicza 154).
import os
K='Vehicles/BLENDER/wyrzutnia/skrypty/kopie3/'
rd=lambda p:open(p,'rb').read()
def raz(b,a,c):
    assert b.count(a)==1,(a,b.count(a)); return b.replace(a,c)
R='\r\n'; out={}
t='Data/GameInit/technologies.txt'; b=rd(t); assert b'TECHNOLOGY  154' not in b
out[t]=raz(b,b'  END_OF_TECHNOLOGIES',R.join(['      TECHNOLOGY  154 ','      NAME "Rocket extension level 2"','      NATIONS 0 0 0','      REQUIRES 0 ','      LAB  9 ','      TIME 1','  END_OF_TECHNOLOGIES']).encode())
v='Data/GameInit/vehicles.txt'; b=rd(v); i=b.index(b'WEAPON_TYPE  108'); out[v]=b[:i]+raz(b[i:],b'TECHNOLOGY 71',b'TECHNOLOGY 154')
g='Libraries/Soviet_GlobalVars.src'; b=rd(g)
b=raz(b,b'tech_CalliopeRocketry, ',b'tech_CalliopeRocketry, tech_RocketExtLevel2, ')
b=raz(b,b'tech_CalliopeRocketry         := 92;\r\n',b'tech_CalliopeRocketry         := 92;\r\ntech_RocketExtLevel2          := 154;\r\n'); out[g]=b
w='Libraries/Soviet_WeaponsLogic.src'; b=rd(w)
nl=R if b.count(b'\r\n')>b.count(b'\n')//2 else '\n'
b=raz(b,b'Export soviet_mineMarkers, soviet_mineMarkersSyncCounter;',b'Export soviet_mineMarkers, soviet_mineMarkersSyncCounter;'+nl.encode()+b'Export soviet_rocketExtLevel2;')
kod='''// ===================================================================
// Drugi poziom amerykanskiej dobudowki rakietowej (budynek 105)
// ===================================================================
// Wyrzutnia dlugich rakiet (bron 108) wymaga technologii pomocniczej 154, ktorej nie da sie badac.
// Strona ma ja, gdy zbadala technologie 71 i ma choc jedna gotowa dobudowke drugiego poziomu.
// Gra podaje numer budynku (105) tylko w zdarzeniu UpgradeStarted, GetBType daje 18 na obu poziomach.
// Dobudowke drugiego poziomu postawiona od razu na mapie trzeba zglosic w skrypcie misji:
//   Soviet_RocketExtLevel2(budynek);
Export Function Soviet_RocketExtLevel2(building);
var i;
begin
if not soviet_rocketExtLevel2 then
   soviet_rocketExtLevel2 := [];

for i in soviet_rocketExtLevel2 do
    if i = building then
       exit;

soviet_rocketExtLevel2 := Join(soviet_rocketExtLevel2, building);
End;

Every 10 trigger soviet_rocketExtLevel2 do
var i, side, ready, tmp;
begin
enable;

tmp := [];
ready := [0, 0, 0, 0, 0, 0, 0, 0];

for i in soviet_rocketExtLevel2 do
    if IsLive(i) and GetBType(i) = b_ext_rocket then
       begin
       tmp := Join(tmp, i);
       side := GetSide(i);

       if side >= 1 and side <= 8 and BuildingStatus(i) <> bs_build then
          ready := Replace(ready, side, 1);
       end;

soviet_rocketExtLevel2 := tmp;

for side := 1 to 8 do
    if ready[side] and GetTech(71, side) = state_researched then
       begin
       if GetTech(154, side) <> state_researched then
          SetTech(154, side, state_researched);
       end
    else if GetTech(154, side) = state_researched then
       SetTech(154, side, state_disabled);
End;

'''
nag='''// ===================================================================
// Domyslne handlery zdarzen'''
b=raz(b,nag.replace('\n',nl).encode(),(kod+nag).replace('\n',nl).encode())
h='''On MineDetonated(unit, x, y) do
begin
Soviet_MineMarkerRemove(x, y);
End;'''
b=raz(b,h.replace('\n',nl).encode(),(h+'''

On UpgradeStarted(building, oldType, newType, oldLab1, newLab1, oldLab2, newLab2) do
begin
if newType = 105 then
   Soviet_RocketExtLevel2(building);
End;''').replace('\n',nl).encode())
out[w]=b
for p in out:
    os.makedirs(os.path.dirname(K+p),exist_ok=True); open(K+p,'wb').write(rd(p))
for p,b in out.items(): open(p,'wb').write(b); print('ok',p)
