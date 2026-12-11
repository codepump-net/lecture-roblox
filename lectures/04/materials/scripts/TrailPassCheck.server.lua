local Players = game:GetService("Players")
local Shop = game:GetService("MarketplaceService")
local PASS_ID = 0

local function checkPass(player)
  local ok, owns = pcall(function()
    return Shop:UserOwnsGamePassAsync(player.UserId, PASS_ID)
  end)
  player:SetAttribute("OwnsTrailPass", ok and owns == true)
end

if PASS_ID ~= 0 then Players.PlayerAdded:Connect(checkPass) end
