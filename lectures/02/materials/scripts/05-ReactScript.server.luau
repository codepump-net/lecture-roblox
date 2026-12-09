-- [2주차 2교시 · 26장] 실습 ③ 밟으면 반응하는 발판
-- 배치 위치: Workspace > TouchPad (Anchored ☑) > ReactScript (Script)
-- 참고: ObbySample의 Rest_1.SfxPart.Script와 동일한 Touched + Humanoid + debounce 구조

local pad = script.Parent
local busy = false

local function onTouch(hit)
	if busy then return end
	if not hit.Parent:FindFirstChild("Humanoid") then return end
	busy = true
	pad.Color = Color3.fromRGB(255, 200, 40)
	task.wait(1)
	pad.Color = Color3.fromRGB(80, 170, 255)
	busy = false
end

pad.Touched:Connect(onTouch)
