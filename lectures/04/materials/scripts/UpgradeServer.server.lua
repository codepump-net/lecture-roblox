-- 위치: ServerScriptService -> UpgradeServer (Script)
-- 역할: 강화 단계(JumpLv·SpeedLv)를 점프 높이·이동 속도에 적용하고 상점 구매를 처리

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Config = require(ReplicatedStorage:WaitForChild("GameConfig"))
local remotes = ReplicatedStorage:WaitForChild("Remotes")
local buyEvent = remotes:WaitForChild("BuyUpgrade")
local notify = remotes:WaitForChild("NotifyClient")

local function getLevel(player, kind)
	return player:GetAttribute(kind .. "Lv") or 0
end

local function applyStats(player)
	local char = player.Character
	if not char then return end
	local hum = char:WaitForChild("Humanoid")
	local jump = getLevel(player, "Jump") + 1 -- 표의 몇 번째 값
	local speed = getLevel(player, "Speed") + 1
	if char:FindFirstChild("ArmSpring") then -- 착용 중: 최고 값
		jump = #Config.Upgrades.Jump.Values
		speed = #Config.Upgrades.Speed.Values
	end
	hum.UseJumpPower = false
	hum.JumpHeight = Config.Upgrades.Jump.Values[jump]
	hum.WalkSpeed = Config.Upgrades.Speed.Values[speed]
end

Players.PlayerAdded:Connect(function(player)
	local function refresh()
		applyStats(player)
	end
	player.CharacterAdded:Connect(function(char)
		refresh()
		char.ChildAdded:Connect(refresh) -- 스프링을 끼우거나
		char.ChildRemoved:Connect(refresh) -- 빼면 다시 계산
	end)
	-- DataStore가 단계를 불러오거나 상점에서 사면 다시 계산
	player:GetAttributeChangedSignal("JumpLv"):Connect(refresh)
	player:GetAttributeChangedSignal("SpeedLv"):Connect(refresh)
end)

buyEvent.OnServerEvent:Connect(function(player, kind)
	-- ① 요청 항목 확인
	local cfg = Config.Upgrades[kind]
	if not cfg then return end

	-- ② 다음 단계 가격 조회
	local lv = getLevel(player, kind)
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

	-- ④ 차감 · 단계 저장 · 성공 알림 (능력치는 위의 refresh가 적용)
	coins.Value -= price
	player:SetAttribute(kind .. "Lv", lv + 1)
	notify:FireClient(player, true, cfg.Label .. " Lv." .. (lv + 1) .. " 강화 완료!")
end)
