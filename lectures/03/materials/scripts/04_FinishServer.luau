-- 위치: ServerScriptService -> FinishServer (Script)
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
	stats.Stage.Value = 0

	local fx = finish:FindFirstChild("ClearParticles")
	if fx and fx:IsA("ParticleEmitter") then fx:Emit(40) end

	char:PivotTo(spawn.CFrame + Config.RespawnOffset)
	task.wait(2)
	clearing[player] = nil
end)

Players.PlayerRemoving:Connect(function(p) clearing[p] = nil end)
