-- [2주차 3교시 · 37~38장] 화면 UI 스크립트 연동
-- 배치 위치: StarterGui > TowerHud (ScreenGui) > HelpBtn (TextButton) > ToggleUI (LocalScript)
-- 사전 준비: TowerHud 아래에 HelpPanel (Frame 또는 TextLabel)이 함께 있어야 함

local button = script.Parent
local panel = button.Parent.HelpPanel

local function onToggle()
	panel.Visible = not panel.Visible
	if panel.Visible then
		button.Text = "안내 닫기"
	else
		button.Text = "안내 열기"
	end
end

button.Activated:Connect(onToggle)
