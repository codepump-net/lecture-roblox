-- 위치: ServerScriptService -> CheckpointServer (Script)
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Config = require(ReplicatedStorage:WaitForChild("GameConfig"))
local folder = workspace:WaitForChild("TowerCheckpoints")

local RED = Color3.fromRGB(220, 62, 62)
local GREEN = Color3.fromRGB(46, 178, 110)

local function resetColors()
	for i = 1, Config.TotalStages do
		local cp = folder:FindFirstChild("CP" .. i)
		if cp then cp.Color = RED end
	end
end

resetColors()

for i = 1, Config.TotalStages do
	local cp = folder:FindFirstChild("CP" .. i)
	if cp then
		cp.Touched:Connect(function(hit)
			local p = Players:GetPlayerFromCharacter(hit.Parent)
			local stats = p and p:FindFirstChild("leaderstats")
			if stats and i > stats.Stage.Value then
				stats.Stage.Value = i
				cp.Color = GREEN
			end
		end)
	end
end

Players.PlayerAdded:Connect(function(player)
	player.CharacterAdded:Connect(function(char)
		char:WaitForChild("HumanoidRootPart")
		task.wait()
		local stats = player:WaitForChild("leaderstats")
		local cp = folder:FindFirstChild("CP" .. stats.Stage.Value)
		if cp then char:PivotTo(cp.CFrame + Config.RespawnOffset) end
	end)
	local stats = player:WaitForChild("leaderstats")
	stats.Stage.Changed:Connect(function(stage)
		if stage == 0 then resetColors() end
	end)
end)
