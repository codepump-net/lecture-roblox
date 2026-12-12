-- 위치: ServerScriptService -> DataStoreServer (Script)
-- 역할: 입장할 때 코인·완주·강화 단계를 불러오고, 퇴장·서버 종료 때 저장

local DataStoreService = game:GetService("DataStoreService")
local Players = game:GetService("Players")

local store = DataStoreService:GetDataStore("MyTowerData_v1")

-- 1. 입장할 때 클라우드에서 불러오기
local function loadData(player)
	local leaderstats = player:WaitForChild("leaderstats")
	local ok, data = pcall(function()
		return store:GetAsync("Player_" .. player.UserId)
	end)
	if not ok then
		warn("[DataStore] 불러오기 실패:", player.Name, data)
		return -- DataLoaded를 켜지 않으므로 저장도 막혀 기존 기록이 지켜짐
	end

	if data then -- 저장된 기록이 있으면 복원 (처음 온 플레이어는 0에서 시작)
		leaderstats.Coins.Value = data.Coins or 0
		leaderstats.Clears.Value = data.Clears or 0
		player:SetAttribute("JumpLv", data.JumpLv or 0)
		player:SetAttribute("SpeedLv", data.SpeedLv or 0)
	end
	player:SetAttribute("DataLoaded", true)
	print("[DataStore] 불러오기 완료:", player.Name)
end

-- 2. 퇴장·서버 종료 때 클라우드에 저장
local function saveData(player)
	if not player:GetAttribute("DataLoaded") then return end -- 불러오기에 실패했으면 덮어쓰지 않음
	local payload = {
		Coins = player.leaderstats.Coins.Value,
		Clears = player.leaderstats.Clears.Value,
		JumpLv = player:GetAttribute("JumpLv") or 0,
		SpeedLv = player:GetAttribute("SpeedLv") or 0,
	}
	local ok, err = pcall(function()
		store:SetAsync("Player_" .. player.UserId, payload)
	end)
	if ok then
		print("[DataStore] 저장 완료:", player.Name)
	else
		warn("[DataStore] 저장 실패:", player.Name, err)
	end
end

Players.PlayerAdded:Connect(loadData)
for _, player in Players:GetPlayers() do -- 이 스크립트보다 먼저 들어온 플레이어
	task.spawn(loadData, player)
end

Players.PlayerRemoving:Connect(saveData)
game:BindToClose(function()
	for _, player in Players:GetPlayers() do
		saveData(player)
	end
end)
