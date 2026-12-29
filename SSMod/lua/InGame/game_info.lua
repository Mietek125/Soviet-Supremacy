game.ui.infopanel.inner = getBlankElementA(game.ui.infopanel,anchorTLBR);
setVisible(game.ui.infopanel.inner,false);

game.ui.infopanel.inner.skillicons    = {};
game.ui.infopanel.inner.skilliconspip = {};
game.ui.infopanel.inner.text          = {};
game.ui.infopanel.inner.values        = {};

game.ui.infopanel.inner.img       = getBlankImage(game.ui.infopanel.inner,anchorLT,false,false);
game.ui.infopanel.inner.img.icon  = getBlankImage(game.ui.infopanel.inner.img,anchorLT,true,true);
game.ui.infopanel.inner.img.flagBG  = getElementEX(game.ui.infopanel.inner.img,anchorLRB,XYWH(0,getHeight(game.ui.infopanel.inner.img)-16,getWidth(game.ui.infopanel.inner.img),20),false,{colour1=BLACKA(100)});
game.ui.infopanel.inner.img.flag  = getElementEX(game.ui.infopanel.inner.img.flagBG,anchorLT,XYWH(2,1,14,16),true,{});
game.ui.infopanel.inner.img.flagText = getLabelEX(game.ui.infopanel.inner.img.flagBG,anchorLT,XYWH(16,2,30,14),Tahoma_12,'0%',{});
-- Obrazek laboratorium z konkretnymi modulami (ssLabPicture), lezy na zwyklym obrazku budynku.
-- labimg = tlo moda (editor/xx_bud.png, to samo, ktore exe daje pod inne budynki), labimg.lab = samo laboratorium.
game.ui.infopanel.inner.labimg = getElementEX(game.ui.infopanel.inner,anchorLT,XYWH(0,0,64,64),false,{nomouseevent=true});
game.ui.infopanel.inner.labimg.lab = getImageEX(game.ui.infopanel.inner.labimg,anchorLT,XYWH(0,0,64,64),true,false,{nomouseevent=true});
game.ui.infopanel.inner.driverimg = getBlankImage(game.ui.infopanel.inner,anchorLT,false,false);
game.ui.infopanel.inner.passengerimg = {};

-- Stwórz 10 slotów na pasażerów
for i=1,10 do
    game.ui.infopanel.inner.passengerimg[i] = getBlankImage(game.ui.infopanel.inner,anchorLT,false,false);
    set_Callback(game.ui.infopanel.inner.passengerimg[i].ID,CALLBACK_MOUSECLICK,'OW_INFO_SWAPUNIT()');
    -- Dodaj callbacki do małych awatarów pasażerów
    set_Callback(game.ui.infopanel.inner.passengerimg[i].ID, CALLBACK_MOUSEOVER, 'game_info.onVehicleAvatarHover();');
    set_Callback(game.ui.infopanel.inner.passengerimg[i].ID, CALLBACK_MOUSELEAVE, 'game_info.onVehicleAvatarLeave();');
end;

set_Callback(game.ui.infopanel.inner.img.ID,CALLBACK_MOUSECLICK,'OW_INFO_SWAPUNIT()');
-- Dodaj callbacki do avatara pojazdu
set_Callback(game.ui.infopanel.inner.img.ID, CALLBACK_MOUSEOVER, 'game_info.onVehicleAvatarHover();');
set_Callback(game.ui.infopanel.inner.img.ID, CALLBACK_MOUSELEAVE, 'game_info.onVehicleAvatarLeave();');

set_Callback(game.ui.infopanel.inner.driverimg.ID,CALLBACK_MOUSECLICK,'OW_INFO_SWAPUNIT()');

game_info = {};

-----

infoimgsizes = {[1]={w=64,h=80},[2]={w=80,h=64},[3]={w=64,h=64}};
infoimgdsize = {w=51,h=64};
infoimgpassengersize = {w=16,h=20};


-- Na początku tylko zadeklaruj tabelę
game.ui.infopanel.inner.expBars = nil;

-- Funkcja inicjalizacji (wywoła się przy pierwszym użyciu)
function game_info.initExpBars()
    if game.ui.infopanel.inner.expBars ~= nil then
        return; -- Już zainicjalizowane
    end;
    
    game.ui.infopanel.inner.expBars = {};
    
    for i = 1, 4 do
        game.ui.infopanel.inner.expBars[i] = {};
        
        -- Container dla paska EXP
        game.ui.infopanel.inner.expBars[i].container = getElementEX(
            game.ui.infopanel.inner, anchorLT,
            XYWH(0, 0, 50, 3), false,
            {colour1 = BLACKA(200)});
        
        -- Fill paska
        game.ui.infopanel.inner.expBars[i].fill = getElementEX(
            game.ui.infopanel.inner.expBars[i].container, anchorLT,
            XYWH(0, 0, 0, 3), true,
            {colour1 = RGB(255, 215, 0)});
    end;
end;

-- function game_info.updateExpBars(data)
--     -- Inicjalizuj przy pierwszym wywołaniu
--     game_info.initExpBars();
    
--     -- Tylko dla ludzi ze skillami
--     if data.TYP ~= 1 or not data.SKILLEXPERENCE or not data.SKILLS then
--         for i = 1, 4 do
--             setVisible(game.ui.infopanel.inner.expBars[i].container, false);
--         end;
--         return;
--     end;
    
--     local skillNames = {'Science', 'Mechanic', 'Medicine', 'Weapon'};
    
--     for i = 1, 4 do
--         -- Pozycja wyrównana z pipami które mają różne długości!
--         -- Pip zaczyna się od: 13 + infoimgsizes[data.TYP].w + 28
--         -- A ma długość: Data.SKILLS[i] * (3 + Data.SKILLICONS[i] * 2)
        
--         local x = 13 + infoimgsizes[data.TYP].w + 28; -- Początek pipa
--         local pipLength = data.SKILLS[i] * (3 + data.SKILLICONS[i] * 2); -- Długość pipa
--         local y = start + 1 + 20*(i-1) + 15; -- Pod pipem
        
--         -- Pasek ma taką samą długość jak pipLength
--         setXYWHV(game.ui.infopanel.inner.expBars[i].container, x, y, 30, 2);
        
--         local currentSkill = data.SKILLS[i] or 0;
--         local currentExp = data.SKILLEXPERENCE[i] or 0;
        
--         local expPercent = 0;
        
--         if currentSkill >= 5 then
--             expPercent = 1.0;
--             setColour1(game.ui.infopanel.inner.expBars[i].fill, RGB(255, 100, 255)); -- Fioletowy dla MAX
--         else
--             if currentExp >= 0 then
--                 expPercent = (currentExp % 100) / 100;
--             else
--                 expPercent = currentExp;
--             end;
            
--             -- Gradient kolorów (używaj RGB nie BGR!)
--             if expPercent > 0.75 then
--                 setColour1(game.ui.infopanel.inner.expBars[i].fill, RGB(100, 255, 100)); -- Zielony
--             elseif expPercent > 0.5 then
--                 setColour1(game.ui.infopanel.inner.expBars[i].fill, RGB(255, 215, 0)); -- Złoty
--             elseif expPercent > 0.25 then
--                 setColour1(game.ui.infopanel.inner.expBars[i].fill, RGB(255, 160, 0)); -- Pomarańczowy
--             else
--                 setColour1(game.ui.infopanel.inner.expBars[i].fill, RGB(200, 100, 0)); -- Ciemny pomarańczowy
--             end;
--         end;
        
--         local fillWidth = expPercent * pipLength; -- Szerokość proporcjonalna do długości pipa
--         setWHV(game.ui.infopanel.inner.expBars[i].fill, fillWidth, 2);
        
--         local tooltipText = string.format('%s Level %d\nEXP: %.1f%%', 
--             skillNames[i], currentSkill, expPercent * 100);
        
--         if currentSkill >= 5 then
--             tooltipText = tooltipText .. '\n[MAX LEVEL]';
--         else
--             tooltipText = tooltipText .. string.format('\n(%.0f%% to level %d)', 
--                 (1 - expPercent) * 100, currentSkill + 1);
--         end;
        
--         setHint(game.ui.infopanel.inner.expBars[i].container, tooltipText);
--         setVisible(game.ui.infopanel.inner.expBars[i].container, true);
--     end;
-- end;

-- Tekst procentow na paskach postepu; pusty, gdy wylaczone w opcjach (lua/soviet_settings.lua)
function game_info.percentText(phase)
    if SS_SETTING ~= nil and not SS_SETTING('percent') then
        return '';
    end;

    return math.floor(phase * 100) .. '%';
end;

function game_info.updateExpBars(data)
    -- Inicjalizuj przy pierwszym wywołaniu
    game_info.initExpBars();
    
    -- Tylko dla ludzi ze skillami
    -- (pasek mozna wylaczyc w opcjach: lua/soviet_settings.lua)
    if data.TYP ~= 1 or not data.SKILLSTEXT or not data.SKILLS or (SS_SETTING ~= nil and not SS_SETTING('expbar')) then
        for i = 1, 4 do
            setVisible(game.ui.infopanel.inner.expBars[i].container, false);
        end;
        return;
    end;
    
    local skillNames = {'Science', 'Mechanic', 'Medicine', 'Weapon'};
    
    for i = 1, 4 do
        local x = 13 + infoimgsizes[data.TYP].w + 28; -- Początek pod pipem
        local y = start + 1 + 20*(i-1) + 15;
        local barWidth = infoimgsizes[data.TYP].w - 15;
        
        setXYWHV(game.ui.infopanel.inner.expBars[i].container, x, y, barWidth, 2);
        
        local currentSkill = data.SKILLS[i] or 0;
        
        -- Jeśli MAX level, ukryj pasek EXP
        if currentSkill >= 10 then
            setVisible(game.ui.infopanel.inner.expBars[i].container, false);
        else
            -- Wyciągnij wartości z SKILLSTEXT
            local currentExp = 0;
            local expNeeded = 100;
            local expPercent = 0;
            
            if data.SKILLSTEXT[i] then
                -- Line 2 = "Experience:" z VALUE jako aktualne EXP
                if data.SKILLSTEXT[i][2] and data.SKILLSTEXT[i][2].VALUE then
                    currentExp = tonumber(data.SKILLSTEXT[i][2].VALUE) or 0;
                end;
                
                -- Line 3 = "Next level:" z VALUE jako potrzebne EXP
                if data.SKILLSTEXT[i][3] and data.SKILLSTEXT[i][3].VALUE then
                    expNeeded = tonumber(data.SKILLSTEXT[i][3].VALUE) or 100;
                end;

                -- Sprawdź czy jest Line 4 z tekstem (Mission limit reached)
                local hasMissionLimit = false;
                if data.SKILLSTEXT[i][4] and data.SKILLSTEXT[i][4].TEXT and data.SKILLSTEXT[i][4].TEXT ~= "" then
                    hasMissionLimit = true;
                end;
                
                -- Oblicz procent TYLKO jeśli nie ma limitu misji
                if hasMissionLimit then
                    expPercent = -1; -- Oznacz że skill ma limit
                elseif expNeeded > 0 then
                    expPercent = math.min(currentExp / expNeeded, 1.0);
                else
                    expPercent = 0;
                end;
            end;

            -- Ustaw kolor i szerokość
            local fillWidth;
            local tooltipText;
            
            if expPercent < 0 then
                -- Mission limit - szary pasek (pełny)
                setColour1(game.ui.infopanel.inner.expBars[i].fill, RGB(128, 128, 128));
                fillWidth = barWidth; -- Pełna szerokość
                tooltipText = skillNames[i] .. ' Level ' .. currentSkill .. '\n[MISSION LIMIT REACHED]';
            else
                -- Normalny pasek z gradientem
                fillWidth = expPercent * barWidth;
                
                if expPercent > 0.75 then
                    setColour1(game.ui.infopanel.inner.expBars[i].fill, RGB(100, 255, 100)); -- Zielony
                elseif expPercent > 0.5 then
                    setColour1(game.ui.infopanel.inner.expBars[i].fill, RGB(255, 215, 0)); -- Złoty
                elseif expPercent > 0.25 then
                    setColour1(game.ui.infopanel.inner.expBars[i].fill, RGB(255, 160, 0)); -- Pomarańczowy
                else
                    setColour1(game.ui.infopanel.inner.expBars[i].fill, RGB(200, 100, 0)); -- Ciemny pomarańczowy
                end;
                
                -- Tooltip z wartościami EXP
                tooltipText = string.format('%s Level %d\nEXP: %d / %d (%.1f%%)', 
                    skillNames[i], currentSkill, currentExp, expNeeded, expPercent * 100);
                tooltipText = tooltipText .. string.format('\n%d EXP to level %d', 
                    expNeeded - currentExp, currentSkill + 1);
            end;
            
            -- Ustaw szerokość paska i tooltip
            setWHV(game.ui.infopanel.inner.expBars[i].fill, fillWidth, 2);
            setHint(game.ui.infopanel.inner.expBars[i].container, tooltipText);
            setVisible(game.ui.infopanel.inner.expBars[i].container, true);
        end;
    end;
end;


function game_info.SetInfoSkillIconsCoords(i,v)
	setSubCoords(game.ui.infopanel.inner.skillicons[i],SUBCOORD(28*v,20*(i-1),28,20));
end;

function game_info.SetInfoSkillIconsPip2(i,w,tex)
	setInterfaceTexture(game.ui.infopanel.inner.skilliconspip[i],tex);
	setSubCoordsWH(game.ui.infopanel.inner.skilliconspip[i],SUBCOORD(0,0,w,9),w,9);
end;

function game_info.SetInfoSkillIconsPip(i,v,sk)
	if (v == 0) then
		game_info.SetInfoSkillIconsPip2(i,3*sk,'Human SkillBar.png');
	else
		game_info.SetInfoSkillIconsPip2(i,5*sk,'Human SkillBarDouble.png');
	end;
end;

game.ui.infopanel.inner.paramIcons = createParamIcons(game.ui.infopanel.inner,anchorL,'game_info.updateInfoMouseOver();', {x=13+6});

for i=1,4 do
	game.ui.infopanel.inner.skillicons[i] = getBlankImage(game.ui.infopanel.inner,anchorLT,true,true);

	game_info.SetInfoSkillIconsCoords(i,0);

	game.ui.infopanel.inner.skilliconspip[i] = getBlankImage(game.ui.infopanel.inner,anchorLT,true,true);
	game_info.SetInfoSkillIconsPip(i,0,0);
end;

game.ui.infopanel.inner.health     = makeHealthBar(game.ui.infopanel.inner);
game.ui.infopanel.inner.health2    = makeHealthBar(game.ui.infopanel.inner);


for i=1,6 do
	game.ui.infopanel.inner.text[i]   = getBlankLabel(game.ui.infopanel.inner,anchorLT,Tahoma_12,'');
	game.ui.infopanel.inner.values[i] = getBlankLabel(game.ui.infopanel.inner,anchorLT,Tahoma_12,'');
	setTextHAlign(game.ui.infopanel.inner.values[i],ALIGN_RIGHT);

        setScrollText(game.ui.infopanel.inner.text[i],true);
        setScrollText(game.ui.infopanel.inner.values[i],true);

        setScissor(game.ui.infopanel.inner.text[i],true,0);
        setScissor(game.ui.infopanel.inner.values[i],true,0);
end;
--personal skills (science/weapons...) and stats mouse over dexterity/stamina and such
game.ui.infopanel.inner.skillsover = getBlankElementA(game.ui.infopanel.inner,anchorNone);
setMouseCallback_MoveLeave(game.ui.infopanel.inner.skillsover,'game_info.updateInfoMouseOver();');
set_Callback(game.ui.infopanel.inner.skillsover.ID,CALLBACK_MOUSECLICK,'game.ui.infopanel.inner.skillsover.onClick(%b);');

function game.ui.infopanel.inner.skillsover.onClick(BUTTON)
	local inner = game.ui.infopanel.inner;

	if (not getVisible(inner) or InfoPanelLastData.ID == 0) then
		return;
	end;

	if isMouseOverElement(inner.skillsover) then
		if (BUTTON == 1) then
			OW_INFO_SKILLHINTCLICK2(minmax(roundup(getMouseOverElementY(inner.skillsover)/21),1,4));
		else
			OW_INFO_SKILLHINTCLICK(minmax(roundup(getMouseOverElementY(inner.skillsover)/21),1,4));
		end;
	end;
end;

function game_info.getImgText(theparent,w,h,tw)
	local element;

	element = getBlankElementA(theparent,anchorTL);
	setWHV(element,w+tw+5,h);
	element.img = getBlankImage(element,anchorLT,true,false);
	setWHV(element.img,w,h);
	element.text = getBlankLabel(element,anchorLT,Tahoma_13,'');
	setXYWHV(element.text,w+5,0,tw,h);

	setNoMouseEvent(element.img,true);
	setNoMouseEvent(element.text,true);

	return element;
end;

game.ui.infopanel.inner.budinfo = {};

for i=1,4 do
	game.ui.infopanel.inner.budinfo[i] = game_info.getImgText(game.ui.infopanel.inner,16,16,20);
end;

setHint(game.ui.infopanel.inner.budinfo[1],loc(TID_IP_Building_Level));
setHint(game.ui.infopanel.inner.budinfo[2],loc(TID_IP_Building_Defend));
setHint(game.ui.infopanel.inner.budinfo[3],loc(TID_IP_Building_Occupation));
setHint(game.ui.infopanel.inner.budinfo[4],loc(TID_IP_Building_Power));

game.ui.infopanel.inner.budbars = {};

for i=1,5 do
	game.ui.infopanel.inner.budbars[i] = makeImageBarWithCaption(game.ui.infopanel.inner,ADMUI3S,'');
	setXYWHV(game.ui.infopanel.inner.budbars[i].progress,0,15,148,9);
	setXYWHV(game.ui.infopanel.inner.budbars[i].label,0,0,148,15);

        --  NOWY LABEL Z PROCENTAMI PROCENTY
    game.ui.infopanel.inner.budbars[i].percent = getBlankLabel(game.ui.infopanel.inner.budbars[i],anchorLT,Tahoma_10,'0%');
    setXYWHV(game.ui.infopanel.inner.budbars[i].percent,0,13,148,9);
    setTextHAlign(game.ui.infopanel.inner.budbars[i].percent,ALIGN_MIDDLE);
    setFontColourBoth(game.ui.infopanel.inner.budbars[i].percent,RGB(255,255,255)); -- biały tekst
    setNoMouseEvent(game.ui.infopanel.inner.budbars[i].percent,true); -- przezroczysty dla kliknięć
    set_Property(game.ui.infopanel.inner.budbars[i].percent.ID,PROP_OUTLINE,true);
    set_Property(game.ui.infopanel.inner.budbars[i].percent.ID,PROP_SHADOWTEXT,true);
    set_Outline2Settings(game.ui.infopanel.inner.budbars[i].percent.ID,{colour=RGB(0,0,0),min=0.0,max=0.1});
    sgui_set(game.ui.infopanel.inner.budbars[i].percent.ID,PROP_OUTLINE2,true);
end;

setText(game.ui.infopanel.inner.budbars[1].label,loc(TID_IP_Build_progress));
setText(game.ui.infopanel.inner.budbars[2].label,loc(TID_IP_Construct_progress));
setText(game.ui.infopanel.inner.budbars[3].label,loc(TID_IP_Construct_progress));
--setText(game.ui.infopanel.inner.budbars[4].label,'');
setText(game.ui.infopanel.inner.budbars[5].label,loc(TID_IP_Upgrade_progress));

game.ui.infopanel.inner.icon_lab1 = getBlankImage(game.ui.infopanel.inner,anchorLT,true,true);
game.ui.infopanel.inner.icon_lab2 = getBlankImage(game.ui.infopanel.inner,anchorTR,true,true);

game.ui.infopanel.inner.queue = getBlankElementA(game.ui.infopanel.inner,anchorLBR);
game.ui.infopanel.inner.queue.progress = makeImageBar(game.ui.infopanel.inner.queue);
setXYWHV(game.ui.infopanel.inner.queue.progress,2,32,148,9);


-- NOWY LABEL Z PROCENTAMI (Laboratorium) PROCENTY
game.ui.infopanel.inner.queue.percent = getBlankLabel(game.ui.infopanel.inner.queue,anchorLT,Tahoma_10,'0%');
setXYWHV(game.ui.infopanel.inner.queue.percent,2,30,148,9);
setTextHAlign(game.ui.infopanel.inner.queue.percent,ALIGN_MIDDLE);
setFontColourBoth(game.ui.infopanel.inner.queue.percent,RGB(255,255,255));
setNoMouseEvent(game.ui.infopanel.inner.queue.percent,true);
    set_Property(game.ui.infopanel.inner.queue.percent.ID,PROP_OUTLINE,true);
    set_Property(game.ui.infopanel.inner.queue.percent.ID,PROP_SHADOWTEXT,true);
    set_Outline2Settings(game.ui.infopanel.inner.queue.percent.ID,{colour=RGB(0,0,0),min=0.0,max=0.1});
    sgui_set(game.ui.infopanel.inner.queue.percent.ID,PROP_OUTLINE2,true);

game.ui.infopanel.inner.queue.icons = {};

for i=1,5 do
 game.ui.infopanel.inner.queue.icons[i] = getBlankImage(game.ui.infopanel.inner.queue,anchorLT,true,false);

 if (i == 1) then
  setXYWHV(game.ui.infopanel.inner.queue.icons[i],0,0,38,30);
 else
  setXYWHV(game.ui.infopanel.inner.queue.icons[i],(i-2)*38,30+14,38,30);
 end;
end;

game.ui.infopanel.inner.queue.labels = {};

for i=1,3 do
        game.ui.infopanel.inner.queue.labels[i] = getBlankLabel(game.ui.infopanel.inner.queue,anchorLT,Tahoma_10,'');

	setScrollText(game.ui.infopanel.inner.queue.labels[i],true);
	setScissor(game.ui.infopanel.inner.queue.labels[i],true,0);

        setXYWHV(game.ui.infopanel.inner.queue.labels[i],40,(i-1)*10-2,113,15);
end;

game.ui.infopanel.inner.extensions = getBlankElementA(game.ui.infopanel.inner,anchorTLR);
game.ui.infopanel.inner.extensions.icons = {};

for i=1,5 do
 game.ui.infopanel.inner.extensions.icons[i] = getBlankImage(game.ui.infopanel.inner.extensions,anchorLT,true,true);

 setXYWHV(game.ui.infopanel.inner.extensions.icons[i],(i-1)*28,0,28,28);
end;

function getIconTypeIndex(IT)
        if (IT == nil) or (IT <= -1) then
                return -1;
        else
                return OW_GETICONTYPEINDEX(IT);
        end;
end;

function BudLab2IT(KIND)
        if (KIND <= -1) then
                return -1;
        end;

        BTID = -1;

        switch(KIND) : caseof {
			[bud_lab_basic]             = function (x) BTID = IT_B_BasicLab; end,
                        [bud_lab_weapon]            = function (x) BTID = IT_LabWeapon; end,
                        [bud_lab_siberium]          = function (x) BTID = IT_LabSiberium; end,
                        [bud_lab_computer]          = function (x) BTID = IT_LabComputer; end,
                        [bud_lab_biological]        = function (x) BTID = IT_LabBio; end,
                        [bud_lab_spacetime]         = function (x) BTID = IT_LabSpace; end,
                        [bud_lab_optoelectronics]   = function (x) BTID = IT_LabOpto; end,
		};

        return BTID;
end;

function GetExtensionIcon(KIND)
        if (KIND <= -1) then
                return -1;
        end;

        BTID = -1;

        switch(KIND) : caseof {
			[bud_ext_track]             = function (x) BTID = IT_FE_Track; end,
                        [bud_ext_gun]               = function (x) BTID = IT_FE_Gun; end,
                        [bud_ext_rocket]            = function (x) BTID = IT_FE_Rocket; end,
                        [bud_ext_noncombat]         = function (x) BTID = IT_FE_NonCombat; end,
                        [bud_ext_radar]             = function (x) BTID = IT_FE_Radar; end,
                        [bud_ext_siberium]          = function (x) BTID = IT_FE_Siberium; end,
                        [bud_ext_radio]             = function (x) BTID = IT_FE_Radio; end,
                        [bud_ext_stitch]            = function (x) BTID = IT_FE_Stitching; end,
                        [bud_ext_computer]          = function (x) BTID = IT_FE_Computer; end,
                        [bud_ext_laser]             = function (x) BTID = IT_FE_Laser; end,
		};

        return BTID;
end;

function SetLabIcon(ELEMENT,KIND,KINDNAME)
        ICON = getIconTypeIndex(BudLab2IT(KIND));
        if (ICON >= 0) then
                setSubCoords(ELEMENT,SUBCOORD(0,ICON*28,28,28));
 	        setVisible(ELEMENT,true);
                setHint(ELEMENT,KINDNAME);
        end;
end;

function SetLabIcons(KIND1,KIND2,KIND1NAME,KIND2NAME)
        SetLabIcon(game.ui.infopanel.inner.icon_lab1,KIND1,KIND1NAME);
        SetLabIcon(game.ui.infopanel.inner.icon_lab2,KIND2,KIND2NAME);
end;

function GetLabQueueIcon(ID)
        if (ID <= -1) then
            return getIconTypeIndex(BudLab2IT(-ID));
        elseif (ID >= 73) then
			return getCustomIconTypeIndex(ID);
		else
            return getIconTypeIndex(_Tech2ITTable[ID]);
        end;
end;

function getCustomIconTypeIndex(TECH)
	if NewTechs[TECH] then
		return NewTechs[TECH];
	end;

	return 55;
end;
-- Human = 1, Vehicle = 2, Building = 3

infoimgsizes = {[1]={w=64,h=80},[2]={w=80,h=64},[3]={w=64,h=64}};
infoimgdsize = {w=51,h=64};

InfoPanelLastData = nil;
InfoPanelIsMouseOver = false;
InfoPanelBudBar = -1;
InfoPanelPassengersHover = false;


function game_info.updateInfoMouseOver()
	inner      = game.ui.infopanel.inner;

	if not getVisible(inner) or (InfoPanelLastData == nil) or (InfoPanelLastData.ID == 0) then
		return;
	end;

	IsHuman    = InfoPanelLastData.TYP == 1;
    IsVehicle  = InfoPanelLastData.TYP == 2;
	IsBuilding = InfoPanelLastData.TYP == 3;
	InfoPanelIsMouseOver = true;



	if ( IsHuman and isMouseOverElement(inner.skillsover) ) then --building has no explaining to do?
		local y = roundup(getMouseOverElementY(inner.skillsover)/21);

		if y < 1 then
			y = 1;
		end;

		setText(inner.text[1],'');

		for i=1,4 do
			setText(inner.text[i+1],InfoPanelLastData.SKILLSTEXT[y][i].TEXT);
			setText(inner.values[i+1],InfoPanelLastData.SKILLSTEXT[y][i].VALUE);
		end;
	elseif (isMouseOverElement(inner.paramIcons) and getVisible(inner.paramIcons) ) then
		local x;
		if IsBuilding then
		 x = inner.paramIcons:getHoveredIndex(1);
		else
		 x = inner.paramIcons:getHoveredIndex(0);
		end;
		
		setText(inner.text[1],'');
		
		if InfoPanelLastData.VALUESTEXT[x] == nil then
			if x > 3 then
				x = 3;
			else
				x = 1;
			end;
		end;

		for i=1,4 do
			if (InfoPanelLastData.VALUESTEXT[x] ~= nil) and (InfoPanelLastData.VALUESTEXT[x][i] ~= nil) then
				setText(inner.text[i+1],InfoPanelLastData.VALUESTEXT[x][i].TEXT);
				setText(inner.values[i+1],InfoPanelLastData.VALUESTEXT[x][i].VALUE);
			else
				setText(inner.text[i+1],'');
				setText(inner.values[i+1],'');
			end;
		end;
	else
		InfoPanelIsMouseOver = false;

		for i=1,5 do
			if (i == 1) and isInArray(InfoPanelLastData.CLASS,class_animal) then
				setText(inner.text[i],'');
			elseif (i == 2) and (InfoPanelLastData.KIND == bud_breast) then
				setText(inner.text[i],'');
			else
				setText(inner.text[i],InfoPanelLastData.INFO[i]);
			end;
		end;


	if IsVehicle and InfoPanelLastData.UNITSINSIDECOUNT >= 1 then
		setText(inner.text[6], loc(6012) .. ': ' .. InfoPanelLastData.UNITSINSIDECOUNT);
		setFontColourBoth(inner.text[6], ui.infocolour);
	else
		setText(inner.text[6], '');
	end;
	end;

	for i=1,5 do
		setVisible(inner.values[i],InfoPanelIsMouseOver);
	end;

	if InfoPanelBudBar > -1 then
		setVisible(inner.budbars[InfoPanelBudBar],not InfoPanelIsMouseOver);
	end;
end;

function game_info.onVehicleAvatarHover()
	inner = game.ui.infopanel.inner;
	
	if not getVisible(inner) or (InfoPanelLastData == nil) or (InfoPanelLastData.ID == 0) then
		return;
	end;
	
	local IsVehicle = InfoPanelLastData.TYP == 2;
	
	-- Sprawdź czy jest pojazd z pasażerami
	if not (IsVehicle and InfoPanelLastData.UNITSINSIDECOUNT >= 1) then
		return;
	end;
	
	InfoPanelPassengersHover = true;
	
	-- Wyświetl listę pasażerów
	setText(inner.text[1], loc(6012).. '(' .. InfoPanelLastData.UNITSINSIDECOUNT .. '):');
	
	-- Wyświetl do 4 pasażerów w liniach 2-5
	local maxDisplay = math.min(InfoPanelLastData.UNITSINSIDECOUNT, 4);
	for i=1,maxDisplay do
		if InfoPanelLastData.UNITSINSIDE[i] ~= nil then
			local passengerName = InfoPanelLastData.UNITSINSIDE[i].INFO[1] or 'Nieznany';
			setText(inner.text[i+1], i .. '. ' .. passengerName);
		else
			setText(inner.text[i+1], '');
		end;
	end;
	
	-- Jeśli więcej niż 4, pokaż "..."
	if InfoPanelLastData.UNITSINSIDECOUNT > 4 then
		setText(inner.text[5], '   ... i ' .. (InfoPanelLastData.UNITSINSIDECOUNT - 4) .. ' więcej');
	elseif maxDisplay < 4 then
		-- Wyczyść resztę jeśli mniej niż 4
		for i=maxDisplay+2,5 do
			setText(inner.text[i], '');
		end;
	end;
	
	setText(inner.text[6], '');
	
	-- Ukryj values (1-6)
	for i=1,6 do
		setText(inner.values[i], '');
	end;
end;


function game_info.onVehicleAvatarLeave()
	-- Myszka opuściła awatar - przywróć normalne teksty
	if InfoPanelPassengersHover then
		InfoPanelPassengersHover = false;
		game_info.updateInfoMouseOver(); -- Przywróć normalne info
	end;
end;


function setHealthColour(element,health)
	if health > 0.5 then
			setColour1(element,RGB(72,216,69));
	else
		if health >= 0.25 then
			setColour1(element,RGB(231,242,86));
		else
			setColour1(element,RGB(202,18,30));
		end;
	end;
end;

function FROMOW_INFO_COMMCOMBO_VISIBLITY(PLACE,CONSTRUCT)
        local cp1 = false;
        local cp2 = false;
	local cp3 = false;

	if PLACE then
        	cp3 = true;
	elseif CONSTRUCT then
        	cp2 = true;
        else
        	cp1 = true;
        end;

    setVisible(game.ui.commpanel1,cp1);
	setVisible(game.ui.commpanel2,cp2);
	setVisible(game.ui.commpanel3,cp3);
	
	if cp2 then
		if altFact.inUse then
			setVisible(game.ui.facepanelA,false);
			setVisible(game.ui.logpanel,false);
		end;
		setVisible(game.ui.commpanel2.chassis,not altFact.inUse);
		setVisible(game.ui.commpanel2.engine,not altFact.inUse);
		setVisible(game.ui.commpanel2.control ,not altFact.inUse);
		setVisible(game.ui.commpanel2.weapon ,not altFact.inUse);
		setVisible(game.ui.altFact,altFact.inUse);
		setVisible(game.ui.altFact.componentsArea,true);
		setVisible(game.ui.altFact.turretArea,false);
	elseif cp3 then
		if altFact.inUse then
			setVisible(game.ui.facepanelA,false);
			setVisible(game.ui.logpanel,false);
		end;
		setVisible(game.ui.commpanel3.weapon ,not altFact.inUse);
		setVisible(game.ui.altFact,altFact.inUse);
		setVisible(game.ui.altFact.componentsArea,false);
		setVisible(game.ui.altFact.turretArea,true);		
	else
		if not getVisible(game.ui.facepanelA) and not getVisible(game.ui.logpanel) then
			setVisible(game.ui.facepanelA,true);
		end;
		setVisible(game.ui.altFact,false);
	end;
end;

-- Male ikony (28x28). Arkusze moda nazywaja sie "Buttons_Small.png" (tak zapisuje je eksport z PSD),
-- a gra bierze pod nazwa ze spacja swoj stary arkusz, ktory ma tylko 171 ikon: nowsze numery
-- pokazywaly wtedy przypadkowy obrazek (218 -> 47, zolnierz).
function ssSmallButtons()
    local SIDE = (interface.current or {}).side;
    if (SIDE == 'Rus') or (SIDE == 'Amer') or (SIDE == 'Arab') then
        return 'Buttons_Small.png';
    end;
    return 'Buttons Small.png';
end;

-- Nazwa budynku bierze sie z jego rodzaju (BuildNames.wri), a rozbudowa rakietowa poziomu 2 (budynek 105)
-- ma ten sam rodzaj 18 co poziom 1, wiec jej wlasna nazwe podstawiamy tutaj.
SS_BUILDING_NAMES = { [105] = 25019, [102] = 25022, [110] = 25062 }; -- 102 = elektrownia syberytowa USA poziomu 2 (rodzaj 28 jak poziom 1)

function ssBuildingName(Data)
    if (Data == nil) then return; end;
    local T = SS_BUILDING_NAMES[Data.BUILDINGID or -1];
    if (T ~= nil) and (Data.TYP == 3) then
        Data.KINDNAME = loc(T);
        if (type(Data.INFO) == 'table') then
            Data.INFO[1] = Data.KINDNAME;
        end;
    end;
end;

-- Exe zna tylko numer budynku, wiec kazde ulepszone laboratorium mialoby ten sam obrazek.
-- Tutaj wybieramy obrazek wedlug nacji i rodzajow obu modulow (Interface/SGUI/labs/<nacja>_<modul 1>_<modul 2>.png,
-- robi je Tools/model-budynkow/obrazki_budynkow.py). Zwraca nil, gdy ma zostac obrazek z exe.
SS_LAB_PICTURES = {
    [1] = {[9] = true, [10] = true, [11] = true, [12] = true, [15] = true, [13] = true, [53] = true},
    [2] = {[9] = true, [10] = true, [11] = true, [13] = true, [15] = true, [53] = true},
    [3] = {[9] = true, [10] = true, [11] = true, [12] = true, [14] = true, [53] = true}
};

function ssLabPicture(Data)
    if (Data.TYP ~= 3) or (Data.KIND ~= 7 and Data.KIND ~= 8) then return nil; end;
    local MODULES = SS_LAB_PICTURES[Data.NATION or 0];
    if (MODULES == nil) then return nil; end;
    local K1, K2 = Data.KIND1 or 0, Data.KIND2 or 0;
    -- Pusty modul to podstawowe laboratorium (9)
    if (K1 == 0) then K1 = 9; end;
    if (K2 == 0) then K2 = 9; end;
    if (not MODULES[K1]) or (not MODULES[K2]) or (K1 == 9 and K2 == 9) then return nil; end;
    return '/SGUI/labs/' .. Data.NATION .. '_' .. K1 .. '_' .. K2 .. '.png';
end;

-- Tlo wybierane tak jak w exe: wedlug interfejsu gracza, nie nacji budynku
function ssBuildingBackground()
    local SIDE = (interface.current or {}).side;
    if (SIDE == 'Arab') then return '%custom%/editor/ar_bud.png'; end;
    if (SIDE == 'Rus') then return '%custom%/editor/ru_bud.png'; end;
    return '%custom%/editor/us_bud.png';
end;

function game_info.Update(Data)
	ssBuildingName(Data);


-- if Data.TYP == 1 and Data.SKILLSTEXT then
--     OW_CONSOLE_CALL_CALLBACK(0, '=== SKILLSTEXT Debug ===');
--     for i = 1, 4 do
--         OW_CONSOLE_CALL_CALLBACK(0, 'Skill ' .. i .. ':');
--         if Data.SKILLSTEXT[i] then
--             for j = 1, 4 do
--                 if Data.SKILLSTEXT[i][j] then
--                     local text = Data.SKILLSTEXT[i][j].TEXT or 'nil';
--                     local value = Data.SKILLSTEXT[i][j].VALUE or 'nil';
--                     OW_CONSOLE_CALL_CALLBACK(0, '  Line ' .. j .. ': TEXT="' .. text .. '", VALUE="' .. value .. '"');
--                 end;
--             end;
--         end;
--     end;
--     OW_CONSOLE_CALL_CALLBACK(0, '====================');
-- end;

--[[
	ID
	ID2                  - Driver
	TEXTURE
	TEXTURE2             - Driver
	TYP
	HEALTH
	HEALTH2              - Driver
	MAXHEALTH
	MAXHEALTH2           - Driver
	SIDE
	NATION
	ACTIVITY
	MORALDR              - Moral Flag Damage Reduction Percent
	CLASS                - Human
	SKILLICONS           - Human
	SKILLS               - Human
	SKILLSTEXT           - Human
	INSIDEUNIT           - Human (contains either building/vehicle data identical to the params found in this comment section)
	UNITSINSIDE[]		 - [1..UNITSINSIDECOUNT]
	UNITSINSIDECOUNT	 - 
	VALUES
	VALUESTEXT           - [1..5][1..4].TEXT & [1..5][1..4].VALUE (Buildings are [1..3][1..4])
	INFO                 - [1..5]
	KIND                 - Building
	KIND1                - Building (Lab 1)
	KIND2                - Building (Lab 2)
	KINDNAME             - Building (Kind Name)
	KIND1NAME            - Building (Kind1 Name)
	KIND2NAME            - Building (Kind2 Name)
	CONTROLLER           - Vehicle (Driver Type)
	BUDINFO              - Building [1..4]
	BUDISUPGRADE         - Building (Is it an upgraded building)
	PHASE                - Building
	CANATTACK			 - true/false
	RESEARCH             - Building (Current Research ID)
	RESEARCHNAME         - Building (Current Research Name)
	QUEUE                - Building
	QUEUECOUNT           - Building (Number in Queue)
	FACTORYCURRENTBUILD  - Building ([1..3] of String)
	PATROL               - Building (Used for Factory)
	EXTENSIONS           - Building ([1..5] of Kind)
	EXTENSIONSCOUNT      - Building (Amount of Extentions)
	
	SELECTED			 - true/false
	DEADUNIT 			 - true/false
	SORTINDEX			 - 
	SORTNUMBER			 -
	IMPORTANCE           - 
	TRVANINAPADU		 -
	
	SKILLEXPERENCE		 - Human
	CLASSTYPE			 - Human	
	
	WEAPON_PAYLOADOVERRIDE	 - Vehicle
	CHASSIS_MOVEMENT_TYPE	 - Vehicle
	CHASSIS				 - Vehicle
	CONTROLLER			 - Vehicle
	CHASSIS_WEIGHT		 - Vehicle
	WEAPON_PAYLOAD		 - Vehicle
	ENGINE				 - Vehicle
	
	WEAPON				 - Building
	BUILDINGID			 - Building
	
--]]


	if (Data == nil) then InfoPanelLastData = nil; return; end;

	inner = game.ui.infopanel.inner;
	InfoPanelLastData = Data;

	local u = Data;

	if Data.INSIDEUNIT ~= nil then
		--selectComPanel(Data.INSIDEUNIT);
		u = Data.INSIDEUNIT;
		
	else
		--selectComPanel(Data);
	end;

	if u.TYP == 3 and isInArray(u.KIND, bud_types_factory) and u.UNITSINSIDECOUNT > 0 then
		local unitsArea = game.ui.altFact.unitsArea;
		if not (table.equals(altFact.lastCrew,u.UNITSINSIDE,{"HEALTH", "ACTIVITY",  "SKILLS", "SELECTED", "VALUES" , "VALUESTEXT", "INFO", "MORALDR", "SKILLSTEXT", "TRVANINAPADU", "SKILLEXPERENCE"  })) then

			--DEBUGLOG("drawed crew");
			altFact.lastCrew = u.UNITSINSIDE;
			
			sgui_deletechildren(unitsArea.ID);
			local height = getHeight(unitsArea)/3;
			local width = (height * 0.8);
			if width*2 > getWidth(unitsArea) then
				width = getWidth(unitsArea)/2;
				height = width/0.8;
			end;
			local row = 0;
			local cul = 0;
			for i = 1, u.UNITSINSIDECOUNT do
				unitsArea[i] = getElementEX(unitsArea,anchorLT,
					XYWH(cul*width,row*height,width,height),true,
					{callback_mouseup = 'ToOW_INFO_SELUNITINSIDE(' .. u.ID ..','.. i ..');'});
			--setTextureFromID(unitsArea[i],u.UNITSINSIDE[i].TEXTURE,width,height,width,height);
				setTextureFromID(unitsArea[i],u.UNITSINSIDE[i].TEXTURE,infoimgsizes[Data.TYP].w,infoimgsizes[Data.TYP].h,infoimgsizes[Data.TYP].w,infoimgsizes[Data.TYP].h);
				
				set_Callback(unitsArea[i].ID,CALLBACK_MOUSEOVER,'FROMOW_INGAME_HINT({HINT =[======[' 
							.. u.UNITSINSIDE[i].INFO[1] 
							.. '\\n' .. u.UNITSINSIDE[i].INFO[2]			
							.. ']======], TIME = 1500 });');
				
				if u.UNITSINSIDE[i].ID == Data.ID then
					setBorder(unitsArea[i] ,BORDER_TYPE_INNER,1,WHITE());		
				elseif  u.UNITSINSIDE[i].SELECTED  then
				setBorder(unitsArea[i] ,BORDER_TYPE_INNER,1,RGB(0,200,0));	
				else
					setBorder(unitsArea[i] ,BORDER_TYPE_INNER,1,BLACK());			
				end;
				cul = cul +1;
				if cul == 2 then
					row = row +1;
					cul = 0;
				end;
			end;
		else
			for i = 1, u.UNITSINSIDECOUNT do
				if u.UNITSINSIDE[i].ID == Data.ID then
					setBorder(unitsArea[i] ,BORDER_TYPE_INNER,1,WHITE());		
				elseif  u.UNITSINSIDE[i].SELECTED  then
				setBorder(unitsArea[i] ,BORDER_TYPE_INNER,1,RGB(0,200,0));	
				else
					setBorder(unitsArea[i] ,BORDER_TYPE_INNER,1,BLACK());			
				end;
			end;
		end;
		setVisible(game.ui.altFact.unitsArea,true);
	else
		setVisible(game.ui.altFact.unitsArea,false);
	end;	

	if (Data.ID == 0) then
		setVisible(inner,false);
	else
		setVisible(inner,true);

		IsHuman    = Data.TYP == 1;
		IsNature   = IsHuman and Data.SIDE == 0 and ( isInArray(Data.CLASS,class_animal) or Data.CLASS == class_apeman);
		IsVehicle  = Data.TYP == 2;
		IsBuilding = Data.TYP == 3;

		IsLab = IsBuilding and (isInArray(Data.KIND,bud_types_lab));

		innerw = getWidth(inner)-20;
		innerh = getHeight(inner);

		OW_COMMCOMBOS_UPDATE();

		setTextureFromID(inner.img,Data.TEXTURE,infoimgsizes[Data.TYP].w,infoimgsizes[Data.TYP].h,infoimgsizes[Data.TYP].w,infoimgsizes[Data.TYP].h);

		if Data.MORALDR ~= 0 then
			setText(inner.img.flagText,Data.MORALDR.."%");
			setVisible(inner.img.flagBG,true);
		else
			setVisible(inner.img.flagBG,false);
		end;

		start = innerh-202;

		-- Awatar pojazdu
		setXYWHV(inner.img,13,start+5,infoimgsizes[Data.TYP].w,infoimgsizes[Data.TYP].h);

		-- Laboratorium: obrazek z jego modulami
		local labPicture = ssLabPicture(Data);
		if (labPicture ~= nil) then
			setTexture(inner.labimg,ssBuildingBackground());
			setTexture(inner.labimg.lab,labPicture);
			setWHV(inner.labimg.lab,infoimgsizes[Data.TYP].w,infoimgsizes[Data.TYP].h);
			setXYWHV(inner.labimg,13,start+5,infoimgsizes[Data.TYP].w,infoimgsizes[Data.TYP].h);
		end;
		setVisible(inner.labimg,labPicture ~= nil);

		-- Awatar kierowcy (z tyłu)
		if (IsVehicle and (Data.ID2 > 0)) then
			setTextureFromID(inner.driverimg,Data.TEXTURE2,infoimgsizes[1].w,infoimgsizes[1].h,infoimgsizes[1].w,infoimgsizes[1].h);
			setXYWHV(inner.driverimg,13+infoimgsizes[Data.TYP].w+5,start+5,infoimgdsize.w,infoimgdsize.h);
		end;

		-- Awatary pasażerów (małe, na pierwszym planie)
		if (IsVehicle and Data.UNITSINSIDECOUNT >= 1 and Data.UNITSINSIDE ~= nil) then
			local passengersToShow = math.min(Data.UNITSINSIDECOUNT, 10);
			local spacing = 3; -- Odstęp między awatarami
			
			for i=1,passengersToShow do
				if Data.UNITSINSIDE[i] ~= nil then
					setTextureFromID(inner.passengerimg[i],Data.UNITSINSIDE[i].TEXTURE,infoimgsizes[1].w,infoimgsizes[1].h,infoimgsizes[1].w,infoimgsizes[1].h);
					
					-- Pozycjonowanie: kolumnami od lewej do prawej, nad awatarem pojazdu
					local xPos = 13 + (i-1) * (infoimgpassengersize.w + spacing);
					local yPos = start + 5 + infoimgsizes[Data.TYP].h - infoimgpassengersize.h;
					
					setXYWHV(inner.passengerimg[i], xPos, yPos, infoimgpassengersize.w, infoimgpassengersize.h);
					setVisible(inner.passengerimg[i],true);
				end;
			end;
			
			-- Ukryj nieużywane sloty
			for i=passengersToShow+1,10 do
				setVisible(inner.passengerimg[i],false);
			end;
		else
			-- Ukryj wszystkie sloty pasażerów
			for i=1,10 do
				setVisible(inner.passengerimg[i],false);
			end;
		end;

-- 			    if IsVehicle then
    --     
    --     setXYWHV(game.ui.infopanel.inner.capacityBar, 
    --         13, 
    --         start + 5 + infoimgsizes[Data.TYP].h + 2, 
    --         infoimgsizes[Data.TYP].w, 
    --         3);
    --     game_info.updateCapacityBar(Data);
    -- else
    --     setVisible(game.ui.infopanel.inner.capacityBar, false);
    -- end;	

    		

		setXYWHV(inner.health,13,start,infoimgsizes[Data.TYP].w,5);
		setHealthBarProgress(inner.health,Data.HEALTH/Data.MAXHEALTH);

		if (IsVehicle and (Data.ID2 > 0)) then
			setXYWHV(inner.health2,13+infoimgsizes[Data.TYP].w+5,start,infoimgdsize.w,5);
			setHealthBarProgress(inner.health2,Data.HEALTH2/Data.MAXHEALTH2);
			setHealthColour(inner.health2.bar,Data.HEALTH2/Data.MAXHEALTH2);
		end;

		if (IsVehicle and Data.CONTROLLER == controller_remote) then
			setSubCoords(inner.img.icon,SUBCOORD(0,28*33,28,28));
			setVisible(inner.img.icon,true);
		else
			setVisible(inner.img.icon,false);
		end;

		if IsHuman then
			for i=1,4 do
				setXYWHV(inner.skillicons[i],13+infoimgsizes[Data.TYP].w,start+1+20*(i-1),28,20);
				setXYWHV(inner.skilliconspip[i],13+infoimgsizes[Data.TYP].w+28,start+1+20*(i-1)+5,Data.SKILLS[i]*(3+Data.SKILLICONS[i]*2),9);
			end;

			setXYWHV(inner.skillsover,13+infoimgsizes[Data.TYP].w,start,28+50,83);
			        -- TUTAJ DODAJ:
			        game_info.updateExpBars(Data);
			    else
			        -- Ukryj paski EXP dla nie-ludzi
			        for i = 1, 4 do
			            setVisible(game.ui.infopanel.inner.expBars[i].container, false);
			        end;
			    
		end;

		for i=1,5 do
			setVisible(inner.budbars[i],false);
			setXYWHV(inner.budbars[i],13,start+infoimgsizes[Data.TYP].h+50,148,9+15);
		end;

		InfoPanelBudBar = -1;

                setVisible(game.ui.infopanel.inner.icon_lab1,false);
                setVisible(game.ui.infopanel.inner.icon_lab2,false);

                setVisible(game.ui.infopanel.inner.queue,false);
                setVisible(game.ui.infopanel.inner.extensions,false);

		if IsBuilding then
			for i=1,4 do
				setXYV(inner.budinfo[i],13+infoimgsizes[Data.TYP].w+10,start+1+16*(i-1));
				setText(inner.budinfo[i].text,Data.BUDINFO[i]);
				setVisible(inner.budinfo[i],Data.BUDINFO[i] ~= '');
			end;

			if (Data.EXTENSIONSCOUNT >= 1) and isInArray(Data.KIND,bud_types_factory) then
				setVisible(game.ui.infopanel.inner.extensions,true);
				local d = 1;
				for i=1,5 do
					setVisible(game.ui.infopanel.inner.extensions.icons[i],i <= Data.EXTENSIONSCOUNT);

					if (Data.EXTENSIONS[i].ID >= 0) then
							setSubCoords(game.ui.infopanel.inner.extensions.icons[d],SUBCOORD(0,getIconTypeIndex(GetExtensionIcon(Data.EXTENSIONS[i].ID))*28,28,28));
							setHint(game.ui.infopanel.inner.extensions.icons[d],Data.EXTENSIONS[i].NAME);
							d = d + 1;
					end;
				end;
			end;

			if Data.ACTIVITY == act_none then
				Data.PHASE = 0;
			end;

			if isInArray(Data.ACTIVITY,{act_build,act_wait_for_weapon}) then
				if Data.ACTIVITY == act_build then
					if Data.BUDISUPGRADE then
							InfoPanelBudBar = 5;
						else
							InfoPanelBudBar = 1;
					end;
				else
					if Data.ACTIVITY == act_wait_for_weapon then
						InfoPanelBudBar = 3;
					elseif Data.ACTIVITY == act_factory_construct then
							InfoPanelBudBar = 1;
					else
						InfoPanelBudBar = 4;
					end;
				end;

				setImageBarProgress(inner.budbars[InfoPanelBudBar].progress,Data.PHASE);
                                            -- AKTUALIZUJ PROCENTY
				setText(inner.budbars[InfoPanelBudBar].percent, game_info.percentText(Data.PHASE));
			elseif IsLab then
				SetLabIcons(Data.KIND1,Data.KIND2,Data.KIND1NAME,Data.KIND2NAME);

				setText(game.ui.infopanel.inner.queue.labels[1],'');

				if (Data.ACTIVITY == 0) then
					Data.RESEARCHNAME = '';
						Data.PHASE = 0;
				end;

				setText(game.ui.infopanel.inner.queue.labels[2],Data.RESEARCHNAME);
				setText(game.ui.infopanel.inner.queue.labels[3],'');

				if (Data.QUEUECOUNT >= 1) then
					setText(game.ui.infopanel.inner.queue.labels[1],loc(TID_IP_Msg_Researching));
					setVisible(game.ui.infopanel.inner.queue,true);
					for i=1,5 do
						if (Data.QUEUE[i].ID == -1) or (Data.QUEUE[i].ID == 0) then
							setVisible(game.ui.infopanel.inner.queue.icons[i],false);
						else
							setVisible(game.ui.infopanel.inner.queue.icons[i],true);
							setInterfaceTexture(game.ui.infopanel.inner.queue.icons[i],ssSmallButtons());
							setHint(game.ui.infopanel.inner.queue.icons[i],Data.QUEUE[i].NAME);
							setSubTexture(game.ui.infopanel.inner.queue.icons[i],true);
							setSubCoords(game.ui.infopanel.inner.queue.icons[i],SUBCOORD(0,GetLabQueueIcon(Data.QUEUE[i].ID)*28,28,28));
							setWHV(game.ui.infopanel.inner.queue.icons[i],28,28);
						end;
					end;

					if (Data.ACTIVITY == act_wait_for_material) then
							Data.PHASE = 0;
					end;

					setImageBarProgress(game.ui.infopanel.inner.queue.progress,Data.PHASE);

                                                        -- AKTUALIZUJ PROCENTY (Laboratorium)
					setText(game.ui.infopanel.inner.queue.percent, game_info.percentText(Data.PHASE));
				end;
			else
				if (Data.QUEUECOUNT >= 1) then
					setVisible(game.ui.infopanel.inner.queue,true);
					for i=1,5 do
						if (Data.QUEUE[i].IMG == '') then
							setVisible(game.ui.infopanel.inner.queue.icons[i],false);
						else
							setVisible(game.ui.infopanel.inner.queue.icons[i],true);
							if Data.QUEUE[i].IMG == 'PLACEWEAPON' then
								setInterfaceTexture(game.ui.infopanel.inner.queue.icons[i],ssSmallButtons());
								setSubTexture(game.ui.infopanel.inner.queue.icons[i],true);
								setSubCoords(game.ui.infopanel.inner.queue.icons[i],SUBCOORD(0,getIconTypeIndex(GetExtensionIcon(bud_ext_gun))*28,28,28));
							else
								setTexture(game.ui.infopanel.inner.queue.icons[i],Data.QUEUE[i].IMG2); --setInterfaceTexture(game.ui.infopanel.inner.queue.icons[i],'1024/'..Data.QUEUE[i].IMG);
								setInterfaceTextureFallback(game.ui.infopanel.inner.queue.icons[i],'1024/none.png');
								setSubTexture(game.ui.infopanel.inner.queue.icons[i],false);
							end;
							setHint(game.ui.infopanel.inner.queue.icons[i],'');
							setWHV(game.ui.infopanel.inner.queue.icons[i],38,30);
						end;
					end;

					if Data.PATROL and (Data.QUEUECOUNT < 5) then
							  --setVisible(game.ui.infopanel.inner.queue.icons[i],true);
							  --setInterfaceTexture(game.ui.infopanel.inner.queue.icons[i],'1024/'..Data.QUEUE[i].IMG);
					end;

					setText(game.ui.infopanel.inner.queue.labels[1],Data.FACTORYCURRENTBUILD[1]);
					setText(game.ui.infopanel.inner.queue.labels[2],Data.FACTORYCURRENTBUILD[2]);
					setText(game.ui.infopanel.inner.queue.labels[3],Data.FACTORYCURRENTBUILD[3]);


					if Data.ACTIVITY == act_wait_for_material then
							Data.PHASE = 0;
					end;

					setImageBarProgress(game.ui.infopanel.inner.queue.progress,Data.PHASE);

                    -- AKTUALIZUJ PROCENTY (Fabryka)
					setText(game.ui.infopanel.inner.queue.percent, game_info.percentText(Data.PHASE));

					InfoPanelBudBar = -1;
				end;
			end;
		else
			for i=1,4 do
				setVisible(inner.budinfo[i],false);
			end;
		end;

		setHealthColour(inner.health.bar,Data.HEALTH/Data.MAXHEALTH);

		start = start + 5 + infoimgsizes[Data.TYP].h + 3;

		setXYWHV(game.ui.infopanel.inner.extensions,13,start+15,innerw,28);

		setXYWHV(game.ui.infopanel.inner.icon_lab1,16,start+15,28,28);
		setXYWHV(game.ui.infopanel.inner.icon_lab2,16+28,start+15,28,28);

		--if IsLab then
		--        start = start + 30;
		--end;

		for i=1,6 do
			setXYWHV(inner.text[i],13,start+15*(i-1),innerw-(13*2),15);
			setXYWHV(inner.values[i],13,start+15*(i-1),innerw-(13*2),15);
		end;

		game_info.updateInfoMouseOver();

		local showSkills = IsHuman and not IsNature;

		if showSkills then
			for i=1,4 do
				game_info.SetInfoSkillIconsCoords(i,Data.SKILLICONS[i]);
				game_info.SetInfoSkillIconsPip(i,Data.SKILLICONS[i],Data.SKILLS[i]);
			end;
		end;

		IsHumanOrVehicle = (Data.TYP ~= 3);
		setVisible(inner.driverimg,IsVehicle and (Data.ID2 > 0));

		for i=1,4 do
			setVisible(inner.skillicons[i],showSkills);
			setVisible(inner.skilliconspip[i],showSkills);
		end;

		setVisible(inner.skillsover,showSkills);
		setVisible(inner.health2,IsVehicle and (Data.ID2 > 0));
		
		
		setVisible(inner.paramIcons,IsHumanOrVehicle or Data.CANATTACK);
		
		if (IsHumanOrVehicle) then
			inner.paramIcons:showUnit();
		else
			inner.paramIcons:showBuilding();
		end;
		inner.paramIcons:updateLabels(Data.VALUES); -- preferably move into the class itself
	end;
end;


function FROMOW_INFOPANEL_UPDATE(DATA) -- Called By OW! Typically when selecting any unit
	game_info.Update(DATA);
end;

function DoInterfaceChange_Info()
	ui = interface.current.game.ui;
	inner = game.ui.infopanel.inner;

	setWHV(inner,getWidth(game.ui.infopanel),getHeight(game.ui.infopanel)); -- Make sure its the same size!

	inner.paramIcons:reloadTextures();
	setInterfaceTexture(inner.img.icon,ssSmallButtons());
	setWHV(inner.img.icon,28,28);

	for i=1,4 do
		setInterfaceTexture(inner.skillicons[i],'Human SkillsIcons.png');
		setFontColourBoth(inner.budinfo[i].text,ui.infocolour);
	end;

	setInterfaceTexture(inner.budinfo[1].img,'Building Level.png');
	setInterfaceTexture(inner.budinfo[2].img,'Building Defend.png');
	setInterfaceTexture(inner.budinfo[3].img,'Building Occupation.png');
	setInterfaceTexture(inner.budinfo[4].img,'Building Power.png');

	setImageBarTexture(inner.budbars[1].progress,'ProgressBar Build.png');
	setImageBarTexture(inner.budbars[2].progress,'ProgressBar Construct.png');
	setImageBarTexture(inner.budbars[3].progress,'ProgressBar PlaceWeapon.png');
	setImageBarTexture(inner.budbars[4].progress,'ProgressBar Research.png');
	setImageBarTexture(inner.budbars[5].progress,'ProgressBar Upgrade.png');

        setImageBarTexture(game.ui.infopanel.inner.queue.progress,'ProgressBar Construct.png');

        setInterfaceTexture(game.ui.infopanel.inner.icon_lab1,ssSmallButtons());
        setInterfaceTexture(game.ui.infopanel.inner.icon_lab2,ssSmallButtons());

	setY(inner.paramIcons,getHeight(inner)-36+interface.current.game.ui.paramoff);

	for i=1,5 do
		setFontColourBoth(inner.text[i],ui.infocolour);
		setFontColourBoth(inner.values[i],ui.infocolour);
		setFontColourBoth(inner.budbars[i].label,ui.infocolour);

		setInterfaceTexture(game.ui.infopanel.inner.extensions.icons[i],ssSmallButtons());
	end;

	for i=1,3 do
		setFontColourBoth(game.ui.infopanel.inner.queue.labels[i],ui.infocolour);
	end;

	setXYWHV(game.ui.infopanel.inner.queue,13,getHeight(inner)-84,154,79);

		if game.ui.infopanel.inner.expBars == nil then
		game_info.initExpBars();
	end;
end;

function ToOW_INFO_SELUNITINSIDE(BUILDINGID,SLOT)
	OW_INFO_SELUNITINSIDE(BUILDINGID,SLOT);
end;
