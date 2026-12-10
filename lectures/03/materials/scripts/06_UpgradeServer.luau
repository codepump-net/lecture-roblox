-- 위치: ServerScriptService -> UpgradeServer (Script)
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Config = require(ReplicatedStorage:WaitForChild("GameConfig"))
local remotes = ReplicatedStorage:WaitForChild("Remotes")
local buyEvent = remotes:WaitForChild("BuyUpgrade")
local notify = remotes:WaitForChild("NotifyClient")

local levels = {}

local function applyStats(player, char)
	if not char or not levels[player] then return end
	local hum = char:WaitForChild("Humanoid")
	hum.UseJumpPower = false
	hum.JumpHeight = Config.Upgrades.Jump.Values[levels[player].Jump + 1]
	hum.WalkSpeed = Config.Upgrades.Speed.Values[levels[player].Speed + 1]
end

Players.PlayerAdded:Connect(function(player)
	levels[player] = { Jump = 0, Speed = 0 }
	player.CharacterAdded:Connect(function(char)
		applyStats(player, char)
	end)
end)

Players.PlayerRemoving:Connect(function(player)
	levels[player] = nil
end)

buyEvent.OnServerEvent:Connect(function(player, kind)
	-- ① 요청 항목 확인
	local cfg = Config.Upgrades[kind]
	if not cfg or not levels[player] then return end

	-- ② 다음 단계 가격 조회
	local lv = levels[player][kind]
	local price = cfg.Costs[lv + 1]
	if not price then
		notify:FireClient(player, false, "최대 단계입니다")
		return
	end

	-- ③ 잔액 비교 (부족 시 거절)
	local coins = player.leaderstats.Coins
	if coins.Value < price then
		notify:FireClient(player, false, "코인이 부족합니다")
		return
	end

	-- ④ 차감 · 능력 적용 · 성공 알림
	coins.Value -= price
	levels[player][kind] = lv + 1
	applyStats(player, player.Character)
	notify:FireClient(player, true, kind .. " Lv." .. (lv + 1) .. " 강화 완료!")
end)
