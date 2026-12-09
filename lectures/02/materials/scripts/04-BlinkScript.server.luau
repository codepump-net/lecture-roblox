-- [2주차 2교시 · 25장] 실습 ② 깜빡이는 발판
-- 배치 위치: Workspace > BlinkPad (Anchored ☑) > BlinkScript (Script)

local pad = script.Parent

while true do
	pad.Transparency = 0
	pad.Color = Color3.fromRGB(50, 190, 110)
	task.wait(1)
	pad.Transparency = 0.6
	pad.Color = Color3.fromRGB(230, 80, 80)
	task.wait(1)
end
