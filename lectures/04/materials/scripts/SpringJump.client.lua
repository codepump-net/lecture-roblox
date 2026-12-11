local Players = game:GetService("Players")
local Shop = game:GetService("MarketplaceService")
local PASS_ID = 0 -- 내 패스 번호
local player = Players.LocalPlayer
local spring = workspace:WaitForChild("Spring")
local prompt = spring:WaitForChild("ProximityPrompt")

prompt.Triggered:Connect(function()
    if player:GetAttribute("HasSpring") then
        local root = player.Character.HumanoidRootPart
        root.AssemblyLinearVelocity = Vector3.new(0, 100, 0)
    else
        Shop:PromptGamePassPurchase(player, PASS_ID)
    end
end)
