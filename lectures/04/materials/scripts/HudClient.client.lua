-- 위치: StarterGui -> TowerHUD (ScreenGui) -> HudClient (LocalScript)
-- 역할: 내 Stage·코인 표시, 내가 지난 체크포인트 색칠, 체크포인트·완주 효과음

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local SoundService = game:GetService("SoundService")

local Config = require(ReplicatedStorage:WaitForChild("GameConfig"))
local player = Players.LocalPlayer
local hud = script.Parent
local stageLabel = hud:WaitForChild("StageLabel")
local coinLabel = hud:WaitForChild("CoinLabel")
local checkpoints = workspace:WaitForChild("TowerCheckpoints")

local stats = player:WaitForChild("leaderstats")
local stage = stats:WaitForChild("Stage")
local coins = stats:WaitForChild("Coins")

local RED = Color3.fromRGB(220, 62, 62)
local GREEN = Color3.fromRGB(46, 178, 110)

local function playSfx(name)
	local sfx = SoundService:FindFirstChild(name)
	if sfx and sfx:IsA("Sound") then
		sfx:Play()
	end
end

-- 내가 지난 체크포인트만 초록색 (LocalScript가 바꾼 색은 내 화면에만 보임)
local function paintCheckpoints(current)
	for i = 1, Config.TotalStages do
		local cp = checkpoints:FindFirstChild("CP" .. i)
		if cp then
			cp.Color = if i <= current then GREEN else RED
		end
	end
end

stageLabel.Text = "STAGE " .. stage.Value
coinLabel.Text = "COINS " .. coins.Value
paintCheckpoints(stage.Value)

stage.Changed:Connect(function(val)
	stageLabel.Text = "STAGE " .. val
	paintCheckpoints(val)
	if val > 0 then playSfx("CheckpointSFX") end
end)

coins.Changed:Connect(function(val)
	coinLabel.Text = "COINS " .. val
end)

-- 저장값을 불러올 때는 조용히, FinishServer가 알린 완주에만 재생
player:GetAttributeChangedSignal("Finished"):Connect(function()
	playSfx("ClearSFX")
end)
