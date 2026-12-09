-- [2주차 3교시 · 30장] 파트 예제 ① 킬파트
-- 배치 위치: Workspace > KillPart (Anchored ☑, Neon 빨간색 권장) > KillScript (Script)
-- 참고: ObbySample의 Preview.Damage.DamageBrick은 TakeDamage(20)로 일부 체력만 감소

local lava = script.Parent

local function onTouch(hit)
	local hum = hit.Parent:FindFirstChild("Humanoid")
	if hum then
		hum.Health = 0
	end
end

lava.Touched:Connect(onTouch)
