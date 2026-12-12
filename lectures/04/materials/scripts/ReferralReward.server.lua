local Players = game:GetService("Players")
local claimed = game:GetService("DataStoreService"):GetDataStore("ReferralClaimed")
local function addCoins(p, amount)
    while p.Parent and not p:GetAttribute("DataLoaded") do task.wait() end
    if p.Parent then p.leaderstats.Coins.Value += amount end
end
Players.PlayerAdded:Connect(function(player)
    local id = player:GetJoinData().ReferredByPlayerId -- 초대한 사람
    if not id then return end -- 초대 없이 들어옴
    local inviter = Players:GetPlayerByUserId(id) -- 같은 서버에 있는지 확인
    if not inviter then return end
    local first = false
    local ok = pcall(function()
        claimed:UpdateAsync(tostring(player.UserId), function(used)
            first = not used -- 계정당 한 번
            return true
        end)
    end)
    if not (ok and first) then return end
    addCoins(player, 10)
    addCoins(inviter, 10)
end)
