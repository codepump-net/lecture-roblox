-- 강사 제공: 플레이어별 접속 세션 상태. 영구 저장을 사용하지 않습니다.
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Config = require(ReplicatedStorage.JumpUp.Config)
local Event = ReplicatedStorage.JumpUp.Event
local State = {Players = {}}
function State.Get(player) return State.Players[player] end
function State.Notify(player, text, kind)
    Event:FireClient(player, "Notice", {Text = text, Kind = kind or "info"})
end
function State.Sync(player)
    local s = State.Get(player)
    if not s then return end
    for key, value in pairs({Coins=s.Coins, Level=s.Level, Clears=s.Clears, Course=s.Course or "", Started=s.Started or 0, Progress=s.Progress or 0}) do
        player:SetAttribute(key, value)
    end
    for _, course in ipairs({"A", "B"}) do
        local record = s.Best[course]
        player:SetAttribute("Best"..course, record and record.Ticks or 0)
        player:SetAttribute("BestLevel"..course, record and record.Level or 0)
    end
    if player:FindFirstChild("leaderstats") then player.leaderstats["완주"].Value = s.Clears end
end
function State.ApplyJump(player)
    local s = State.Get(player)
    local humanoid = player.Character and player.Character:FindFirstChildOfClass("Humanoid")
    if s and humanoid then
        humanoid.UseJumpPower = false
        humanoid.JumpHeight = Config.JumpHeights[s.Level + 1]
        humanoid.WalkSpeed = Config.WalkSpeed
    end
end
function State.AliveNear(player, part, margin)
    local char = player.Character
    local hum = char and char:FindFirstChildOfClass("Humanoid")
    local root = char and char:FindFirstChild("HumanoidRootPart")
    if not hum or hum.Health <= 0 or not root then return false end
    local offset = part.CFrame:PointToObjectSpace(root.Position)
    local half = part.Size / 2
    margin = margin or 5
    return math.abs(offset.X) <= half.X + margin and math.abs(offset.Y) <= half.Y + margin and math.abs(offset.Z) <= half.Z + margin
end
function State.Return(player)
    if player.Character then
        player.Character:PivotTo(workspace.JumpUpWorld.Village.Spawn.CFrame + Vector3.new(0, 4, 0))
        local root = player.Character:FindFirstChild("HumanoidRootPart")
        if root then root.AssemblyLinearVelocity = Vector3.zero; root.AssemblyAngularVelocity = Vector3.zero end
    end
end
function State.ClearRun(player)
    local s = State.Get(player)
    if s then s.Course=nil; s.Started=nil; s.Checkpoint=false; s.Progress=0; State.Sync(player) end
end
function State.Add(player)
    if State.Get(player) then return end
    State.Players[player] = {Coins=0,Level=0,Clears=0,Best={},LastTrain=-math.huge,LastBuy=-math.huge,Progress=0}
    local stats = Instance.new("Folder"); stats.Name="leaderstats"; stats.Parent=player
    local clears = Instance.new("IntValue"); clears.Name="완주"; clears.Parent=stats
    State.Sync(player)
end
function State.Remove(player) State.Players[player] = nil end
return State
