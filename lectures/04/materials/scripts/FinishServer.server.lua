-- 위치: ServerScriptService -> FinishServer (Script)
-- 역할: 결승 패드를 밟으면 보상·완주 횟수를 올리고 완주 신호(Finished)를 보낸 뒤 스폰으로 이동

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Config = require(ReplicatedStorage:WaitForChild("GameConfig"))
local finish = workspace:WaitForChild("TowerCheckpoints"):WaitForChild("Finish")
local spawn = workspace:WaitForChild("SpawnLocation")
local clearing = {}

finish.Touched:Connect(function(hit)
	local char = hit.Parent
	local player = Players:GetPlayerFromCharacter(char)
	if not player or clearing[player] then return end
	local stats = player:FindFirstChild("leaderstats")
	if not stats then return end

	clearing[player] = true
	stats.Coins.Value += Config.FinishReward
	stats.Clears.Value += 1
	player:SetAttribute("Finished", (player:GetAttribute("Finished") or 0) + 1) -- 완주 신호
	stats.Stage.Value = 0

	local fx = finish:FindFirstChild("ClearParticles")
	if fx and fx:IsA("ParticleEmitter") then fx:Emit(40) end

	char:PivotTo(spawn.CFrame + Config.RespawnOffset)
	task.wait(2)
	clearing[player] = nil
end)
