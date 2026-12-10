-- 위치: StarterGui -> TowerHUD -> ShopClient (LocalScript)
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local buyEvent = ReplicatedStorage:WaitForChild("Remotes"):WaitForChild("BuyUpgrade")

local hud = script.Parent
local shopBtn = hud:WaitForChild("ShopBtn")
local shopFrame = hud:WaitForChild("ShopFrame")

shopFrame.Visible = false

shopBtn.Activated:Connect(function()
	shopFrame.Visible = not shopFrame.Visible
end)

shopFrame:WaitForChild("JumpBtn").Activated:Connect(function()
	buyEvent:FireServer("Jump")
end)

shopFrame:WaitForChild("SpeedBtn").Activated:Connect(function()
	buyEvent:FireServer("Speed")
end)
