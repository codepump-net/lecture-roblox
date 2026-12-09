-- [2주차 3교시 · 31장] 파트 예제 ② 사라지는 발판
-- 배치 위치: Workspace > FadePad (Anchored ☑) > FadeScript (Script)
-- 참고: ObbySample의 Test_3.Sphere.DisappearPart는 TweenService로 부드러운 페이드 구현

local pad = script.Parent
local busy = false

local function onTouch(hit)
	if busy then return end
	if not hit.Parent:FindFirstChild("Humanoid") then return end
	busy = true
	task.wait(0.5)
	pad.Transparency = 1
	pad.CanCollide = false
	task.wait(2)
	pad.Transparency = 0
	pad.CanCollide = true
	busy = false
end

pad.Touched:Connect(onTouch)
