-- 위치: ServerScriptService -> CheckpointServer (Script)
-- 역할: 체크포인트를 밟으면 Stage를 기록하고, 부활하면 마지막 체크포인트 위로 옮김
-- (체크포인트 색은 플레이어마다 다르므로 각자의 화면에서 HudClient가 칠함)

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Config = require(ReplicatedStorage:WaitForChild("GameConfig"))
local folder = workspace:WaitForChild("TowerCheckpoints")

for i = 1, Config.TotalStages do
	local cp = folder:FindFirstChild("CP" .. i)
	if cp then
		cp.Touched:Connect(function(hit)
			local p = Players:GetPlayerFromCharacter(hit.Parent)
			local stats = p and p:FindFirstChild("leaderstats")
			if stats and i > stats.Stage.Value then
				stats.Stage.Value = i
			end
		end)
	end
end

Players.PlayerAdded:Connect(function(player)
	player.CharacterAdded:Connect(function(char)
		char:WaitForChild("HumanoidRootPart")
		task.wait() -- 기본 스폰 위치에 놓인 다음에 옮긴다
		local stats = player:WaitForChild("leaderstats")
		local cp = folder:FindFirstChild("CP" .. stats.Stage.Value)
		if cp then char:PivotTo(cp.CFrame + Config.RespawnOffset) end
	end)
end)
