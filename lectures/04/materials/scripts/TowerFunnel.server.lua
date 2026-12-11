local AnalyticsService = game:GetService("AnalyticsService")
local Players = game:GetService("Players")
local tower = workspace:WaitForChild("TowerCheckpoints")

local function log(player, step, name)
    if player:GetAttribute("Funnel" .. step) then return end
    player:SetAttribute("Funnel" .. step, true) -- 접속당 한 번
    AnalyticsService:LogOnboardingFunnelStepEvent(player, step, name)
end
local function track(part, step, name)
    part.Touched:Connect(function(hit)
        local player = Players:GetPlayerFromCharacter(hit.Parent)
        if player then log(player, step, name) end
    end)
end

Players.PlayerAdded:Connect(function(player)
    log(player, 1, "Joined")
end)
track(tower:WaitForChild("CP1"), 2, "First checkpoint")
track(tower:WaitForChild("Finish"), 3, "Finish")
