local Players = game:GetService("Players")
local SocialService = game:GetService("SocialService")
local player = Players.LocalPlayer

script.Parent.Activated:Connect(function()
    local ok, canSend = pcall(function()
        return SocialService:CanSendGameInviteAsync(player)
    end)
    if ok and canSend then
        SocialService:PromptGameInvite(player)
    end
end)
