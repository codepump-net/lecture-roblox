-- 위치: StarterGui -> TowerHUD -> BannerClient (LocalScript)
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local SoundService = game:GetService("SoundService")
local TweenService = game:GetService("TweenService")

local notify = ReplicatedStorage:WaitForChild("Remotes"):WaitForChild("NotifyClient")
local banner = script.Parent:WaitForChild("BannerLabel")

local info = TweenInfo.new(0.25, Enum.EasingStyle.Quad, Enum.EasingDirection.Out)
local showPos = UDim2.new(0.5, 0, 0.04, 0)
local hidePos = UDim2.new(0.5, 0, -0.1, 0)
local token = 0

notify.OnClientEvent:Connect(function(ok, msg)
	token += 1
	local current = token

	banner.Text = msg
	banner.BackgroundColor3 = if ok then Color3.fromRGB(37, 103, 71) else Color3.fromRGB(184, 72, 48)
	TweenService:Create(banner, info, { Position = showPos }):Play()

	if ok then
		local sfx = SoundService:FindFirstChild("BuySFX")
		if sfx and sfx:IsA("Sound") then sfx:Play() end
	end

	task.wait(2)
	if token == current then
		TweenService:Create(banner, info, { Position = hidePos }):Play()
	end
end)
