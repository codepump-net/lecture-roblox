-- 위치: StarterGui -> TowerHUD (ScreenGui) -> HudClient (LocalScript)
local Players = game:GetService("Players")
local SoundService = game:GetService("SoundService")

local player = Players.LocalPlayer
local hud = script.Parent
local stageLabel = hud:WaitForChild("StageLabel")
local coinLabel = hud:WaitForChild("CoinLabel")

local stats = player:WaitForChild("leaderstats")
local stage = stats:WaitForChild("Stage")
local coins = stats:WaitForChild("Coins")
local clears = stats:WaitForChild("Clears")

local function playSfx(name)
	local sfx = SoundService:FindFirstChild(name)
	if sfx and sfx:IsA("Sound") then
		sfx:Play()
	end
end

stageLabel.Text = "STAGE " .. stage.Value
coinLabel.Text = "COINS " .. coins.Value

stage.Changed:Connect(function(val)
	stageLabel.Text = "STAGE " .. val
	if val > 0 then playSfx("CheckpointSFX") end
end)

coins.Changed:Connect(function(val)
	coinLabel.Text = "COINS " .. val
end)

clears.Changed:Connect(function()
	playSfx("ClearSFX")
end)
