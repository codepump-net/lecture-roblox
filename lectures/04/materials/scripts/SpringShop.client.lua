local Players = game:GetService("Players")
local Shop = game:GetService("MarketplaceService")
local PASS_ID = 0 -- 내 패스 번호
local player = Players.LocalPlayer
local spring = workspace:WaitForChild("Spring")
local prompt = spring:WaitForChild("ProximityPrompt")

prompt.Triggered:Connect(function()
    if not player:GetAttribute("HasSpring") then
        Shop:PromptGamePassPurchase(player, PASS_ID)
    end
end)
