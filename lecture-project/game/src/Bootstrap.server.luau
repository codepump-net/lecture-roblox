-- 강사 제공 연결부. 수업별 기능 활성화는 Config.Day로 결정합니다.
local Players=game:GetService("Players")
local PhysicsService=game:GetService("PhysicsService")
local RS=game:GetService("ReplicatedStorage")
local Config=require(RS.JumpUp.Config)
local State=require(script.Parent.State)
local Economy=require(script.Parent.Economy)
local Challenge=require(script.Parent.Challenge)
local Records=require(script.Parent.Records)
local World=workspace:WaitForChild("JumpUpWorld")
pcall(function() PhysicsService:RegisterCollisionGroup("JumpUpPlayers") end)
PhysicsService:CollisionGroupSetCollidable("JumpUpPlayers","JumpUpPlayers",false)
local function playerFromHit(hit)
    local model=hit:FindFirstAncestorOfClass("Model")
    return model and Players:GetPlayerFromCharacter(model)
end
local function characterAdded(player,char)
    local hum=char:WaitForChild("Humanoid")
    char:WaitForChild("HumanoidRootPart")
    State.ClearRun(player); State.ApplyJump(player)
    local function collision(part) if part:IsA("BasePart") then part.CollisionGroup="JumpUpPlayers" end end
    for _,d in char:GetDescendants() do collision(d) end
    char.DescendantAdded:Connect(collision)
    hum.Died:Connect(function()
        local s=State.Get(player)
        if s and s.Course then State.ClearRun(player); State.Notify(player,"아쉬워요! 성장과 코인은 그대로예요. 다시 도전해 보세요.","fail") end
    end)
end
local function added(player)
    State.Add(player)
    player.RespawnLocation=World.Village.Spawn
    player.CharacterAdded:Connect(function(char) characterAdded(player,char) end)
    if player.Character then task.spawn(characterAdded,player,player.Character) end
end
Players.PlayerAdded:Connect(added)
Players.PlayerRemoving:Connect(State.Remove)
for _,player in Players:GetPlayers() do added(player) end
if Config.Day>=2 then
    World.Village.Training.ProximityPrompt.Triggered:Connect(Economy.Train)
    World.Village.Upgrade.ProximityPrompt.Triggered:Connect(Economy.Buy)
end
for _,hazard in World.Hazards:GetChildren() do
    hazard.Touched:Connect(function(hit)
        local player=playerFromHit(hit)
        if player and State.AliveNear(player,hazard,5) then
            local hum=player.Character:FindFirstChildOfClass("Humanoid")
            if hum then hum.Health=0 end
        end
    end)
end
for _,course in World.Courses:GetChildren() do
    if Config.Day>=3 then
        course.Start.Touched:Connect(function(hit) local p=playerFromHit(hit); if p then Challenge.Start(p,course.Name) end end)
        for i=1,4 do
            course["Pad"..i].Touched:Connect(function(hit) local p=playerFromHit(hit); if p then Challenge.Pad(p,course.Name,i) end end)
        end
        course.Finish.Touched:Connect(function(hit) local p=playerFromHit(hit); if p then Challenge.Finish(p,course.Name) end end)
    end
    course.Return.ProximityPrompt.Triggered:Connect(function(player)
        if State.AliveNear(player,course.Return,9) then Challenge.Cancel(player,"마을로 돌아왔어요. 다시 도전하거나 점프를 강화하세요.") end
    end)
end
local lastRequest={}
RS.JumpUp.Action.OnServerEvent:Connect(function(player,action)
    if typeof(action)~="string" then return end
    local now=os.clock()
    if now-(lastRequest[player] or 0)<0.3 then return end
    lastRequest[player]=now
    if action=="Cancel" then Challenge.Cancel(player)
    elseif action=="Records" and Config.Day>=4 then
        RS.JumpUp.Event:FireClient(player,"Records",{A=Records.Board("A"),B=Records.Board("B")})
    end
end)
Players.PlayerRemoving:Connect(function(player) lastRequest[player]=nil end)
print("[JumpUp] Day "..Config.Day.." ready — session-only, server-authoritative")
