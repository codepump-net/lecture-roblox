-- 위치: ServerScriptService -> LeaderstatsSetup (Script)
-- 역할: 플레이어 입장 시 leaderstats 폴더와 Stage · Coins · Clears 생성

local Players = game:GetService("Players")

Players.PlayerAdded:Connect(function(player)
	-- 폴더 이름은 반드시 소문자 "leaderstats"여야 기본 리더보드에 표시됩니다.
	local leaderstats = Instance.new("Folder")
	leaderstats.Name = "leaderstats"
	leaderstats.Parent = player

	local stage = Instance.new("IntValue")
	stage.Name = "Stage"
	stage.Value = 0
	stage.Parent = leaderstats

	local coins = Instance.new("IntValue")
	coins.Name = "Coins"
	coins.Value = 0
	coins.Parent = leaderstats

	local clears = Instance.new("IntValue")
	clears.Name = "Clears"
	clears.Value = 0
	clears.Parent = leaderstats
end)
