-- [2주차 3교시 · 32장] 파트 예제 ③ 부스트 패드
-- 배치 위치: Workspace > BoostPad (Anchored ☑) > BoostScript (Script)
-- 응용: JumpHeight 대신 hum.WalkSpeed = 32 -> 16으로 바꾸면 스피드 패드 완성

local pad = script.Parent
local busy = false

local function onTouch(hit)
	if busy then return end
	local hum = hit.Parent:FindFirstChild("Humanoid")
	if not hum then return end
	busy = true
	hum.UseJumpPower = false
	hum.JumpHeight = 14
	task.wait(3)
	hum.JumpHeight = 7.2
	busy = false
end

pad.Touched:Connect(onTouch)
