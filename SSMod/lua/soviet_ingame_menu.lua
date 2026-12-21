--[[
	Sowiecka Supremacja - pozycja "Opcje" w menu gry (F10 / Escape).

	Gra (exe) wysyla liste przyciskow menu (Wczytaj, Zapisz, Restart...) do Lua przez
	FROMOW_SHOW_INGAME_MENU(DATA) i sama nic nie rysuje. Nadpisujemy te funkcje
	(tak samo jak SoS w lua/sos_ingame.lua) i dokladamy na gorze przycisk "Opcje".
	Tekst to systemowy loc gry TID_Main_Menu_Options (PL/EN z plikow jezykowych gry).

	Klikniecie zamyka menu (kod 597, jak w SoS - powrot do gry) i otwiera okno opcji
	w misji (dialog.options.Show), razem z okienkiem "Dodatki moda" z soviet_settings.lua.
	Bez zmian w .exe.
]]--

function ssShowIngameOptions()
	if dialog ~= nil and dialog.options ~= nil and dialog.options.Show ~= nil then
		dialog.options.Show();
	end;
end;

function FROMOW_SHOW_INGAME_MENU(DATA)
	dialog.menu.FORMID = DATA.FORMID;

	sgui_deletechildren(dialog.menu.panel.ID);

	local h  = 0;
	local b  = nil;
	local mh = getHeight(dialog.menu) - getHeight(dialog.menu.panel);
	local w  = getWidth(dialog.menu.panel);

	-- Opcje
	b = getImageButtonEX(dialog.menu.panel, anchorLTR, XYWH(0, h, w, 24),
		loc(TID_Main_Menu_Options), '',
		'HideDialog(dialog.menu);OW_FORM_CLOSE(dialog.menu.FORMID,597);AddSingleUseTimer(0.1,"ssShowIngameOptions();");',
		SKINTYPE_BUTTON, {});

	UpdateDialogButton(b, interface.current.dialog.button);
	h = h + getHeight(b) + 4;

	-- przyciski od gry
	for i = 1, DATA.COUNT do
		b = getImageButtonEX(dialog.menu.panel, anchorLTR, XYWH(0, h, w, 24),
			loc(DATA.BUTTONS[i]), '',
			'HideDialog(dialog.menu);OW_FORM_CLOSE(dialog.menu.FORMID,' .. (DATA.BUTTONS[i]) .. ');',
			SKINTYPE_BUTTON, {});

		UpdateDialogButton(b, interface.current.dialog.button);
		h = h + getHeight(b) + 4;
	end;

	setHeight(dialog.menu, mh + h);
	ShowDialog(dialog.menu);
	OF_HideDialog(dialog.menu.FORMID, 'dialog.menu');
end;
