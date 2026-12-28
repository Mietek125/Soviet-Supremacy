------------------------| UTILS |------------------------
CONST_TIME = 1/35;
CONST_ANIMTIME = 1/12;

function SET_X(UID,PID,VALUE)
	PARTICLE_SET(UID,PID-1,PARTICLE_SET_X,VALUE);
end;
function SET_Y(UID,PID,VALUE)
	PARTICLE_SET(UID,PID-1,PARTICLE_SET_Y,VALUE);
end;
function SET_XY(UID,PID,VALUE1,VALUE2)
	SET_X(UID,PID,VALUE1);
	SET_Y(UID,PID,VALUE2);
end;
function SET_Z(UID,PID,VALUE)
	PARTICLE_SET(UID,PID-1,PARTICLE_SET_Z,VALUE);
end;
function SET_VIS(UID,PID,VALUE)
	PARTICLE_SET(UID,PID-1,PARTICLE_SET_VIS,VALUE);
end;
function SET_FRAME(UID,PID,VALUE)
	PARTICLE_SET(UID,PID-1,PARTICLE_SET_FRAME,VALUE);
end;
function SET_TEX(UID,PID,VALUE)
	PARTICLE_SET(UID,PID-1,PARTICLE_SET_TEX,VALUE);
end;

function distance( x1, y1, x2, y2 )
	return math.sqrt( (x2-x1)^2 + (y2-y1)^2 )
end

------------------------| PARTICLES |------------------------

TEST = {LIST={}};

function TEST.add(UID,X,Y,COUNT)
	local CLOUD = {PARTICLES={}, C = COUNT, FADEOUT = false};
	
	for i = 1,COUNT do
		CLOUD.PARTICLES[i] = {IMG=nil,TIME=-i/10};
	end;
	
	TEST.LIST[UID+1] = CLOUD;
end;

PART_TEX_LIST = {[0]='obl0',[1]='obl1',[2]='obl2',[3]='plamen'};

function TEST.tick(UID,X,Y,PARTICLES)
	local CLOUD = TEST.LIST[UID+1];
	local P = nil;
	local CP = 0;
	
	for I = 1,CLOUD.C do
		P = CLOUD.PARTICLES[I];
		if not PARTICLES[I].VIS then
			if not CLOUD.FADEOUT then
				--if P.IMG == nil then
				--	SET_TEX(UID,I,'ohen/obl2');
				--	P.IMG = true;
				--end;
				
				if P.TIME < 0 then
					P.TIME = P.TIME + CONST_TIME;
				else				
					SET_TEX(UID,I,'ohen/'..PART_TEX_LIST[math.random(3)-1]);
			
					SET_VIS(UID,I,true);			
					SET_X(UID,I,X+math.random(100)-50);
					SET_Y(UID,I,Y+math.random(100)-50);
					SET_Z(UID,I,30);
					SET_FRAME(UID,I,1);
				end;
			end;
		else
			P.TIME = P.TIME + CONST_TIME;
			
			if P.TIME >= CONST_ANIMTIME then
				PARTICLES[I].FRAME = PARTICLES[I].FRAME + 1;
				P.TIME = P.TIME - CONST_ANIMTIME;
				if PARTICLES[I].FRAME > 15 then
					PARTICLES[I].FRAME = 1;
					SET_VIS(UID,I,false);
				end;
				
				SET_FRAME(UID,I,PARTICLES[I].FRAME);
				
				PARTICLES[I].Z = PARTICLES[I].Z + 4;
				if PARTICLES[I].Z > 127 then
					PARTICLES[I].Z = 30;
				end;
		
				SET_Z(UID,I,PARTICLES[I].Z);
			end;
			
			CP = CP + 1;
		end;
	end;
	
	if CLOUD.FADEOUT and (CP == 0) then -- We have no more particles active so kill the cloud
		CLOUD_KILL(UID);
	end;
end;

function TEST.fade(UID)
	local CLOUD = TEST.LIST[UID+1];
	CLOUD.FADEOUT = true;
end;

ACLOUD = {LIST={}};

function ACLOUD.add(UID,X,Y,COUNT)
	local CLOUD = {PARTICLES={}, C = COUNT, FADEOUT = false};
	
	for i = 1,COUNT do
		CLOUD.PARTICLES[i] = {IMG=nil,TIME=-i/10};
	end;
	
	ACLOUD.LIST[UID+1] = CLOUD;
end;

function ACLOUD.process(UID,P,I)
	local d = distance(P.X,P.Y,P.TOx,P.TOy);
	
	if d <= 1 then
		P.X = P.TOx;
		P.Y = P.TOy;
		SET_VIS(UID,I,false);
	else
		P.NormX = (P.TOx-P.X)/d; 
		P.NormY = (P.TOy-P.Y)/d;
	
		P.X = P.X + (P.TOx-P.X)/d;	
		P.Y = P.Y + (P.TOy-P.Y)/d;
	
		SET_X(UID,I,P.X);
		SET_Y(UID,I,P.Y);
	end;
end;

function ACLOUD.tick(UID,X,Y,PARTICLES)
	local CLOUD = ACLOUD.LIST[UID+1];
	local P = nil;
	local CP = 0;
	
	for I = 1,CLOUD.C do
		P = CLOUD.PARTICLES[I];
		if not PARTICLES[I].VIS then
			if not CLOUD.FADEOUT then
				--if P.IMG == nil then
				--	SET_TEX(UID,I,'ohen/obl2');
				--	P.IMG = true;
				--end;
				
				if P.TIME < 0 then
					P.TIME = P.TIME + CONST_TIME;
				else				
					P.TOx = 0;
					P.X = X+math.random(2000);
					P.Y = Y+math.random(2000)-1000;
					P.TOy = P.Y;
					SET_TEX(UID,I,'cloud');
			
					SET_VIS(UID,I,true);			
					SET_X(UID,I,P.X);
					SET_Y(UID,I,P.Y);
					SET_FRAME(UID,I,math.random(1,6));
				end;
			end;
		else
			P.TIME = P.TIME + CONST_TIME;
			
			if P.TIME >= CONST_ANIMTIME then
				ACLOUD.process(UID,P,I);
			end;
			
			CP = CP + 1;
		end;
	end;
	
	if CLOUD.FADEOUT and (CP == 0) then -- We have no more particles active so kill the cloud
		CLOUD_KILL(UID);
	end;
end;

function ACLOUD.fade(UID)
	local CLOUD = ACLOUD.LIST[UID+1];
	CLOUD.FADEOUT = true;
end;

GHOST = {LIST={}};

function GHOST.add(UID,X,Y,COUNT)
	local CLOUD = {PARTICLES={}, C = COUNT, FADEOUT = false};
	
	for i = 1,COUNT do
		CLOUD.PARTICLES[i] = {IMG=nil,TIME=-i/10};
	end;
	
	GHOST.LIST[UID+1] = CLOUD;
end;

function GHOST.newPos(P)
	P.TOx = P.X + math.random(100)-51;
	P.TOy = P.Y + math.random(100)-51;
end;

function GHOST.process(UID,P,I)
	local d = distance(P.X,P.Y,P.TOx,P.TOy);
	
	if d <= 1 then
		GHOST.newPos(P);
	else
		P.NormX = (P.TOx-P.X)/d; 
		P.NormY = (P.TOy-P.Y)/d;
	
		P.X = P.X + (P.TOx-P.X)/d;	
		P.Y = P.Y + (P.TOy-P.Y)/d;
	
		SET_X(UID,I,P.X);
		SET_Y(UID,I,P.Y);
	end;
end;

function GHOST.tick(UID,X,Y,PARTICLES)
	local CLOUD = GHOST.LIST[UID+1];
	local P = nil;
	
	for I = 1,CLOUD.C do
		P = CLOUD.PARTICLES[I];
		if not PARTICLES[I].VIS then
			if not CLOUD.FADEOUT then
				--if P.IMG == nil then
				--	SET_TEX(UID,I,'ohen/obl2');
				--	P.IMG = true;
				--end;
				
				if P.TIME < 0 then
					P.TIME = P.TIME + CONST_TIME;
				else				
					SET_TEX(UID,I,'missiles/projektil_w-r-srock');
			
					SET_VIS(UID,I,true);	

					P.X = X;
					P.Y = Y;
					
					GHOST.newPos(P);
					
					SET_X(UID,I,X);
					SET_Y(UID,I,Y);
					SET_Z(UID,I,-200);
					
					SET_FRAME(UID,I,1);
				end;
			end;
		else
			P.TIME = P.TIME + CONST_TIME;
			
			if P.TIME >= CONST_ANIMTIME then
				P.TIME = P.TIME - CONST_ANIMTIME;
				
				--P.X = PARTICLES[I].X;
				--P.Y = PARTICLES[I].Y;
				
				GHOST.process(UID,P,I);
				
				SET_FRAME(UID,I,math.modf(13 + math.deg(math.atan2(P.NormY,P.NormX))/360*72,72)+1);
			end;
		end;
	end;
	
	if CLOUD.FADEOUT then
		CLOUD_KILL(UID);
	end;
end;

function GHOST.fade(UID)
	local CLOUD = GHOST.LIST[UID+1];
	CLOUD.FADEOUT = true;
end;

------------------------| SSMod: GAZ USYPIAJACY |------------------------
-- Dym miny usypiajacej (Soviet_WeaponsLogic.src: AddParticleCloud_XY(x, y, ilosc, 'SLEEPGAS')).
-- Klebki dymu (ohen/obl0-2 z particles.txt) pojawiaja sie wokol punktu, powoli
-- unosza sie i rozplywaja. Kazdy klebek pojawia sie TYLKO RAZ (jeden wyrzut gazu,
-- pod dzwiek wybuchu), a SAIL usuwa chmure pozniej przez DeleteParticleCloud(id, true).
-- UWAGA: NIE wolac tu CLOUD_KILL - usuwanie chmury w trakcie tick wywala gre
-- ("List index out of bounds" w S_CustomParticles), gdy kilka chmur konczy sie naraz.

SLEEPGAS = {LIST={}};
SLEEPGAS_SPREAD = 70;  -- rozrzut klebkow wokol punktu (piksele)
SLEEPGAS_RISE   = 3;   -- o ile klebek wznosi sie na klatke animacji
SLEEPGAS_LIFE   = 3;   -- sekundy wypuszczania dymu

function SLEEPGAS.add(UID,X,Y,COUNT)
	local CLOUD = {PARTICLES={}, C = COUNT, FADEOUT = false, AGE = 0};

	for i = 1,COUNT do
		CLOUD.PARTICLES[i] = {TIME=-(i-1)/35}; -- pierwszy klebek od razu, kolejne co tick
	end;

	SLEEPGAS.LIST[UID+1] = CLOUD;
end;

function SLEEPGAS.tick(UID,X,Y,PARTICLES)
	local CLOUD = SLEEPGAS.LIST[UID+1];
	local P = nil;

	if CLOUD == nil then
		return;
	end;

	CLOUD.AGE = CLOUD.AGE + CONST_TIME;
	if CLOUD.AGE >= SLEEPGAS_LIFE then
		CLOUD.FADEOUT = true;
	end;

	for I = 1,CLOUD.C do
		P = CLOUD.PARTICLES[I];
		if not PARTICLES[I].VIS then
			if (not CLOUD.FADEOUT) and (not P.DONE) then
				if P.TIME < 0 then
					P.TIME = P.TIME + CONST_TIME;
				else
					SET_TEX(UID,I,'ohen/obl'..(math.random(3)-1));
					SET_VIS(UID,I,true);
					SET_X(UID,I,X+math.random(SLEEPGAS_SPREAD*2)-SLEEPGAS_SPREAD);
					SET_Y(UID,I,Y+math.random(SLEEPGAS_SPREAD*2)-SLEEPGAS_SPREAD);
					SET_Z(UID,I,10);
					SET_FRAME(UID,I,1);
					P.TIME = 0;
				end;
			end;
		else
			P.TIME = P.TIME + CONST_TIME;

			if P.TIME >= CONST_ANIMTIME then
				P.TIME = P.TIME - CONST_ANIMTIME;
				PARTICLES[I].FRAME = PARTICLES[I].FRAME + 1;

				if PARTICLES[I].FRAME > 15 then
					PARTICLES[I].FRAME = 1;
					SET_VIS(UID,I,false);
					P.DONE = true; -- klebek zgasl, nie odradzaj go
				else
					SET_FRAME(UID,I,PARTICLES[I].FRAME);
					PARTICLES[I].Z = PARTICLES[I].Z + SLEEPGAS_RISE;
					SET_Z(UID,I,PARTICLES[I].Z);
				end;
			end;
		end;
	end;
end;

function SLEEPGAS.fade(UID)
	local CLOUD = SLEEPGAS.LIST[UID+1];
	if CLOUD ~= nil then
		CLOUD.FADEOUT = true;
	end;
end;

------------------------| SSMod: WIAZKA WIEZY TESLI |------------------------
-- Wyladowanie z wiezy Tesli na ladowany pojazd (Soviet_TeslaPower.src, TeslaUpdateBeams).
-- SAIL tworzy kolejno: chmure TESLASRC na heksie wiezy (podaje tylko poczatek wiazki i strone, zaraz znika)
-- i chmure TESLABEAM przypieta do pojazdu, wiec koniec wiazki jedzie razem z nim.
-- Obrazki tesla/beam0-9 = kolor strony (Tools/model-tesla/wiazka.py). Gra liczy klatki od 1:
-- 1-120 odcinki (5 dlugosci x 24 kierunki), 121-126 rozblysk na wiezy, 127-132 iskry na pojezdzie.
-- NIE wolac tu CLOUD_KILL (patrz SLEEPGAS), chmury usuwa SAIL.

TESLA_SRC_X = nil;
TESLA_SRC_Y = nil;
TESLA_SRC_SIDE = 0;
TESLA_TOP_Y   = 64;   -- wysokosc glowicy wiezy nad srodkiem heksa (piksele)
TESLA_ENG_Y   = 12;   -- wysokosc silnika pojazdu
TESLA_MAXDIST = 450;  -- dalej nie rysujemy (pojazd bez aktualnej pozycji na ekranie)
TESLA_BRANCH  = 3;    -- odcinki bocznej iskry
TESLA_LEN     = {10, 15, 20, 26, 32};

TESLASRC = {};

function TESLASRC.add(UID,X,Y,COUNT)
	TESLA_SRC_X = X;
	TESLA_SRC_Y = Y;
	TESLA_SRC_SIDE = COUNT-1;  -- SAIL podaje strone jako liczbe czasteczek
end;

function TESLASRC.tick(UID,X,Y,PARTICLES)
end;

function TESLASRC.fade(UID)
end;

TESLABEAM = {LIST={}};

function TESLABEAM.add(UID,X,Y,COUNT)
	TESLABEAM.LIST[UID+1] = {C = COUNT, SX = TESLA_SRC_X, SY = TESLA_SRC_Y, SIDE = TESLA_SRC_SIDE, T = 0, TEX = false};
end;

-- odcinek od (X1,Y1) do (X2,Y2)
function TESLABEAM.segment(UID,I,X1,Y1,X2,Y2)
	local d = distance(X1,Y1,X2,Y2);
	local a = 0;
	local n = 1;

	if math.abs(X2-X1) < 0.01 then
		a = 90;
	else
		a = math.deg(math.atan((Y2-Y1)/(X2-X1)));
	end;

	while n < 5 and TESLA_LEN[n] < d do
		n = n + 1;
	end;

	SET_XY(UID,I,math.floor((X1+X2)/2+0.5),math.floor((Y1+Y2)/2+0.5));
	SET_FRAME(UID,I,1 + (n-1)*24 + math.floor(a/7.5+0.5) % 24);
	SET_VIS(UID,I,true);
end;

function TESLABEAM.tick(UID,X,Y,PARTICLES)
	local B = TESLABEAM.LIST[UID+1];

	if B == nil or B.SX == nil then
		return;
	end;

	B.T = B.T + 1;

	-- nowy ksztalt co 3 ticki
	if B.T % 3 ~= 1 then
		return;
	end;

	if not B.TEX then
		for I = 1,B.C do
			SET_TEX(UID,I,'tesla/beam'..B.SIDE);
			SET_Z(UID,I,0);
		end;
		B.TEX = true;
	end;

	local ex, ey = X, Y - TESLA_ENG_Y;
	local sx, sy = B.SX, B.SY - TESLA_TOP_Y;
	local d = distance(sx,sy,ex,ey);

	if d < 1 or d > TESLA_MAXDIST then
		for I = 1,B.C do
			SET_VIS(UID,I,false);
		end;
		return;
	end;

	-- poczatek na brzegu glowicy od strony pojazdu
	sx = sx + (ex-sx)/d*20;
	sy = sy + (ey-sy)/d*13;
	d = math.max(distance(sx,sy,ex,ey),1);

	local n = math.max(1,math.min(math.ceil(d/16),B.C-2-TESLA_BRANCH));
	local nx, ny = -(ey-sy)/d, (ex-sx)/d;
	local amp = math.min(11,d*0.09);
	local bend = (math.random()*2-1)*amp;
	local px, py = sx, sy;
	local fork = math.random(1,math.max(1,n-1));
	local fx, fy = sx, sy;

	for i = 1,n do
		local t = i/n;
		local o = 0;

		if i < n then
			o = math.sin(t*math.pi)*bend + (math.random()*2-1)*amp*0.6;
		end;

		local qx = sx + (ex-sx)*t + nx*o;
		local qy = sy + (ey-sy)*t + ny*o;

		TESLABEAM.segment(UID,2+i,px,py,qx,qy);
		px, py = qx, qy;

		if i == fork then
			fx, fy = qx, qy;
		end;
	end;

	SET_XY(UID,1,math.floor(sx+0.5),math.floor(sy+0.5));
	SET_FRAME(UID,1,121+math.random(0,5));
	SET_VIS(UID,1,true);
	SET_XY(UID,2,math.floor(ex+0.5),math.floor(ey+0.5));
	SET_FRAME(UID,2,127+math.random(0,5));
	SET_VIS(UID,2,true);

	-- boczna iskra, mniej wiecej w co drugim ksztalcie
	local used = 2 + n;

	if n > 2 and math.random(2) == 1 then
		local side = math.random(2)*2-3;

		for i = 1,TESLA_BRANCH do
			if used < B.C then
				local qx = fx + (ex-sx)/d*8 + nx*side*(3+math.random(6));
				local qy = fy + (ey-sy)/d*8 + ny*side*(3+math.random(6));
				used = used + 1;
				TESLABEAM.segment(UID,used,fx,fy,qx,qy);
				fx, fy = qx, qy;
			end;
		end;
	end;

	for I = used+1,B.C do
		SET_VIS(UID,I,false);
	end;
end;

function TESLABEAM.fade(UID)
end;
