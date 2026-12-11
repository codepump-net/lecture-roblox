local Players = game:GetService("Players")
local Shop = game:GetService("MarketplaceService")
local PASS_ID = 0 -- 내 패스 번호

Players.PlayerAdded:Connect(function(player)
    local ok, owns = pcall(function()
        return Shop:UserOwnsGamePassAsync(player.UserId, PASS_ID)
    end)
    if ok and owns then player:SetAttribute("HasSpring", true) end
end)

Shop.PromptGamePassPurchaseFinished:Connect(function(player, id, bought)
    if bought and id == PASS_ID then
        player:SetAttribute("HasSpring", true)
    end
end)
