-- 점프업 타워 마을 · Day 3 누적 설치본
-- Studio 편집 모드의 Command Bar에 전체를 붙여 넣어 실행합니다.
assert(not game:GetService("RunService"):IsRunning(), "플레이를 중지하고 설치하세요.")
local INSTALL_DAY = 3
local SS=game:GetService("ServerStorage")
local backup=SS:FindFirstChild("JumpUpOriginalBackup") or Instance.new("Folder")
backup.Name="JumpUpOriginalBackup"; backup.Parent=SS
for _,name in ipairs({"Baseplate","SpawnLocation"}) do
    local obj=workspace:FindFirstChild(name)
    if obj then obj.Parent=backup end
end
for _,pair in ipairs({{workspace,"JumpUpWorld"},{game.ReplicatedStorage,"JumpUp"},{game.ServerScriptService,"JumpUpServer"},{game.StarterPlayer.StarterPlayerScripts,"JumpUpClient"}}) do
    local old=pair[1]:FindFirstChild(pair[2]); if old then old:Destroy() end
end
for _,name in ipairs({"JumpUpAtmosphere","JumpUpBloom"}) do local o=game.Lighting:FindFirstChild(name); if o then o:Destroy() end end
local shared=Instance.new("Folder"); shared.Name="JumpUp"; shared.Parent=game.ReplicatedStorage
local server=Instance.new("Folder"); server.Name="JumpUpServer"; server.Parent=game.ServerScriptService
local function source(class,name,parent,code)
    local s=Instance.new(class); s.Name=name; s.Source=code; s.Parent=parent; return s
end

source("ModuleScript","Config",shared,[=[-- 수강생 수정 영역: 2일차 보상/가격/점프, 3일차 코스 조건.
local Config = {
    Title = "점프업 타워 마을",
    Day = 3, -- 설치 파일이 해당 일차로 지정합니다.
    TrainingReward = 5,
    TrainingCooldown = 2,
    UpgradeCosts = {20, 40, 80},
    JumpHeights = {7, 9, 11, 13},
    WalkSpeed = 16,
    Courses = {
        A = {Name = "첫 등반", Reward = 10, RequiredLevel = 0, Color = Color3.fromRGB(48, 169, 235)},
        B = {Name = "성장 등반", Reward = 20, RequiredLevel = 1, Color = Color3.fromRGB(157, 109, 239)},
    },
}
return Config
]=])
local ev=Instance.new("RemoteEvent"); ev.Name="Action"; ev.Parent=shared
local ev=Instance.new("RemoteEvent"); ev.Name="Event"; ev.Parent=shared
source("ModuleScript","State",server,[=[-- 강사 제공: 플레이어별 접속 세션 상태. 영구 저장을 사용하지 않습니다.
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
]=])
source("ModuleScript","Economy",server,[=[-- 2일차: 입력 → 조건 확인 → 변수 변경 → 결과 표시.
local Config = require(game.ReplicatedStorage.JumpUp.Config)
local State = require(script.Parent.State)
local Economy = {}
function Economy.Train(player)
    local s = State.Get(player)
    if not s or not State.AliveNear(player, workspace.JumpUpWorld.Village.Training, 9) then return false end
    if s.Course then State.Notify(player,"도전을 취소한 뒤 훈련할 수 있어요."); return false end
    local now = workspace:GetServerTimeNow()
    if now - s.LastTrain < Config.TrainingCooldown then return false end
    s.LastTrain = now
    s.Coins += Config.TrainingReward -- 실습: 획득량은 Config에서 수정합니다.
    State.Sync(player)
    State.Notify(player,"훈련 성공! +"..Config.TrainingReward.."코인", "coin")
    return true
end
function Economy.Buy(player)
    local s = State.Get(player)
    if not s or not State.AliveNear(player, workspace.JumpUpWorld.Village.Upgrade, 9) then return false end
    if s.Course then State.Notify(player,"도전을 취소한 뒤 업그레이드할 수 있어요."); return false end
    local now = workspace:GetServerTimeNow()
    if now - s.LastBuy < 0.5 then return false end
    s.LastBuy = now
    local price = Config.UpgradeCosts[s.Level + 1]
    if not price then State.Notify(player,"최대 단계예요! 이제 최고 기록에 도전하세요."); return false end
    if s.Coins < price then State.Notify(player,"코인이 부족해요. 훈련하거나 A 코스를 완주해 보세요."); return false end
    -- 서버에서 중간 대기 없이 한 번에 처리: 중복 구매와 음수 잔액 방지.
    s.Coins -= price
    s.Level += 1
    State.ApplyJump(player)
    State.Sync(player)
    State.Notify(player,"점프 "..s.Level.."단계! 높이 "..Config.JumpHeights[s.Level+1].." studs", "upgrade")
    return true
end
return Economy
]=])
source("ModuleScript","Records",server,[=[-- 4일차 강사 제공: 정수 0.1초 단위로 비교해서 부동소수 동점 오차를 피합니다.
local State = require(script.Parent.State)
local Records = {}
function Records.Update(s, course, seconds, level)
    local ticks = math.floor(seconds * 10 + 0.5)
    local old = s.Best[course]
    local improved = not old or ticks < old.Ticks
    if improved then s.Best[course] = {Ticks=ticks, Level=level} end
    return ticks, improved
end
function Records.Board(course)
    local list = {}
    for player, s in pairs(State.Players) do
        local best=s.Best[course]
        if best then table.insert(list,{UserId=player.UserId,Name=player.DisplayName,Username=player.Name,Ticks=best.Ticks,Level=best.Level}) end
    end
    table.sort(list,function(a,b) if a.Ticks==b.Ticks then return a.UserId < b.UserId end return a.Ticks < b.Ticks end)
    local rank=0
    for i,row in ipairs(list) do
        if i==1 or row.Ticks~=list[i-1].Ticks then rank=i end
        row.Rank=rank
    end
    return list
end
return Records
]=])
source("ModuleScript","Challenge",server,[=[-- 3일차: 출발 → 중간 순서 확인 → 완주. 중간 지점은 부활 지점이 아닙니다.
local Config = require(game.ReplicatedStorage.JumpUp.Config)
local State = require(script.Parent.State)
local Records = require(script.Parent.Records)
local Event = game.ReplicatedStorage.JumpUp.Event
local Challenge = {}
function Challenge.Start(player, course)
    local s=State.Get(player)
    local data=Config.Courses[course]
    if not s or not data then return false end
    local model=workspace.JumpUpWorld.Courses:FindFirstChild(course)
    if not model or not State.AliveNear(player,model.Start,4) then return false end
    if s.Course then
        if s.Course~=course then State.Notify(player,"먼저 현재 도전을 취소해 주세요.") end
        return false
    end
    if s.Level < data.RequiredLevel then State.Notify(player,"점프 "..data.RequiredLevel.."단계부터 도전할 수 있어요."); return false end
    s.Course=course; s.Started=workspace:GetServerTimeNow(); s.RunLevel=s.Level; s.Checkpoint=false; s.Progress=0
    State.Sync(player); State.Notify(player,course.." · "..data.Name.." 시작! ③ 순서 확인 지점을 지나 정상으로!")
    return true
end
function Challenge.Pad(player,course,index)
    local s=State.Get(player)
    if not s or s.Course~=course then return false end
    local part=workspace.JumpUpWorld.Courses[course]:FindFirstChild("Pad"..index)
    if not part or not State.AliveNear(player,part,4) then return false end
    local elapsed=workspace:GetServerTimeNow()-s.Started
    -- 입문 템플릿 검증 범위: 서버 위치/생존/순서/최소 이동 시간. 완전한 이동 안티치트는 아닙니다.
    if index==3 then
        if elapsed<1.5 then return false end
        if not s.Checkpoint then State.Notify(player,"순서 확인 완료! 정상까지 계속 올라가세요.","checkpoint") end
        s.Checkpoint=true; s.CheckedAt=workspace:GetServerTimeNow()
    end
    s.Progress=math.max(s.Progress,index)
    State.Sync(player)
    return true
end
function Challenge.Finish(player,course)
    local s=State.Get(player)
    if not s or s.Course~=course then return false end
    local part=workspace.JumpUpWorld.Courses[course].Finish
    if not State.AliveNear(player,part,4) then return false end
    local elapsed=workspace:GetServerTimeNow()-s.Started
    if not s.Checkpoint then State.Notify(player,"③ 순서 확인 지점을 먼저 지나야 완주할 수 있어요."); return false end
    if elapsed<3 or workspace:GetServerTimeNow()-s.CheckedAt<0.7 then return false end
    local level=s.RunLevel
    -- 먼저 진행 종료: 여러 신체 파트가 도착해도 보상을 한 번만 지급합니다.
    State.ClearRun(player)
    s.Coins+=Config.Courses[course].Reward; s.Clears+=1
    local ticks, improved
    if Config.Day>=4 then ticks,improved=Records.Update(s,course,elapsed,level) else ticks=math.floor(elapsed*10+0.5); improved=false end
    State.Sync(player)
    Event:FireClient(player,"Finish",{Course=course,Ticks=ticks,Reward=Config.Courses[course].Reward,Improved=improved,Level=level})
    return true
end
function Challenge.Cancel(player,reason)
    local s=State.Get(player)
    if not s then return end
    State.ClearRun(player)
    State.Return(player)
    State.Notify(player,reason or "도전 취소. 마을에서 다시 출발해 보세요.")
end
return Challenge
]=])
source("Script","Bootstrap",server,[=[-- 강사 제공 연결부. 수업별 기능 활성화는 Config.Day로 결정합니다.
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
]=])
source("LocalScript","JumpUpClient",game.StarterPlayer.StarterPlayerScripts,[=[-- 강사 제공 UI. 4일차 실습: 목표 문구, 색, 기록 표시를 수정하세요.
local Players=game:GetService("Players")
local RS=game:GetService("ReplicatedStorage")
local RunService=game:GetService("RunService")
local TweenService=game:GetService("TweenService")
local player=Players.LocalPlayer
local network=RS:WaitForChild("JumpUp")
local Config=require(network:WaitForChild("Config"))
local action=network:WaitForChild("Action")
local event=network:WaitForChild("Event")
local gui=Instance.new("ScreenGui"); gui.Name="JumpUpHUD"; gui.ResetOnSpawn=false; gui.ZIndexBehavior=Enum.ZIndexBehavior.Sibling; gui.Parent=player:WaitForChild("PlayerGui")
local palette={Dark=Color3.fromRGB(24,43,56),White=Color3.fromRGB(248,245,230),Muted=Color3.fromRGB(180,204,210),Gold=Color3.fromRGB(255,205,89),Blue=Config.Courses.A.Color,Purple=Config.Courses.B.Color}
local function round(o,r) local c=Instance.new("UICorner"); c.CornerRadius=UDim.new(0,r or 14); c.Parent=o end
local function frame(name,parent,size,position)
    local f=Instance.new("Frame"); f.Name=name; f.Size=size; f.Position=position; f.BackgroundColor3=palette.Dark; f.BackgroundTransparency=.08; f.BorderSizePixel=0; f.Parent=parent; round(f); return f
end
local function label(name,parent,text,size,pos,fontSize,color)
    local t=Instance.new("TextLabel"); t.Name=name; t.BackgroundTransparency=1; t.Size=size; t.Position=pos; t.Text=text; t.Font=Enum.Font.GothamMedium; t.TextSize=fontSize or 16; t.TextColor3=color or palette.White; t.TextXAlignment=Enum.TextXAlignment.Left; t.TextWrapped=true; t.Parent=parent; return t
end
local function button(name,parent,text,size,pos,color)
    local b=Instance.new("TextButton"); b.Name=name; b.Size=size; b.Position=pos; b.Text=text; b.Font=Enum.Font.GothamBold; b.TextSize=15; b.TextColor3=palette.Dark; b.BackgroundColor3=color or palette.Gold; b.BorderSizePixel=0; b.Parent=parent; round(b,10); return b
end
local status=frame("Status",gui,UDim2.fromOffset(278,173),UDim2.fromOffset(16,16))
label("Brand",status,"JUMP UP  /  타워 마을",UDim2.new(1,-24,0,24),UDim2.fromOffset(12,9),14,palette.Muted)
local coins=label("Coins",status,"",UDim2.new(1,-24,0,35),UDim2.fromOffset(12,37),27,palette.Gold)
local level=label("Level",status,"",UDim2.new(1,-24,0,25),UDim2.fromOffset(12,76),16)
local price=label("Price",status,"",UDim2.new(1,-24,0,22),UDim2.fromOffset(12,102),14,palette.Muted)
local meter=frame("Meter",status,UDim2.new(1,-24,0,5),UDim2.fromOffset(12,135)); meter.BackgroundColor3=Color3.fromRGB(61,79,89)
local fill=frame("Fill",meter,UDim2.fromScale(0,1),UDim2.new()); fill.BackgroundColor3=palette.Gold
label("Session",status,"이번 접속 동안만 성장·기록이 유지돼요",UDim2.new(1,-24,0,19),UDim2.fromOffset(12,147),11,palette.Muted)
local objective=frame("Objective",gui,UDim2.fromOffset(278,90),UDim2.fromOffset(16,199))
label("Heading",objective,"다음 목표",UDim2.new(1,-24,0,20),UDim2.fromOffset(12,8),12,palette.Gold)
local goal=label("Goal",objective,"",UDim2.new(1,-24,0,51),UDim2.fromOffset(12,30),15)
local recordsButton=button("RecordsButton",gui,"서버 기록  ≡",UDim2.fromOffset(130,38),UDim2.new(1,-146,0,16),palette.White); recordsButton.Visible=Config.Day>=4
local helpButton=button("HelpButton",gui,"플레이 안내  ?",UDim2.fromOffset(130,34),UDim2.new(1,-146,0,64),palette.White)
local run=frame("Run",gui,UDim2.fromOffset(328,98),UDim2.new(.5,-164,0,16)); run.Visible=false
local runTitle=label("Title",run,"",UDim2.new(1,-24,0,22),UDim2.fromOffset(12,10),15)
local timer=label("Timer",run,"0.0초",UDim2.fromOffset(160,32),UDim2.fromOffset(12,35),26,palette.Gold)
local progress=label("Progress",run,"",UDim2.new(1,-24,0,18),UDim2.fromOffset(12,74),12,palette.Muted)
local cancel=button("Cancel",run,"취소 · 마을",UDim2.fromOffset(112,33),UDim2.new(1,-124,0,37),palette.White)
cancel.Activated:Connect(function() action:FireServer("Cancel") end)
local notice=frame("Notice",gui,UDim2.new(0,540,0,54),UDim2.new(.5,-270,1,-88)); notice.Visible=false
local noticeText=label("Text",notice,"",UDim2.new(1,-28,1,-10),UDim2.fromOffset(14,5),16); noticeText.TextXAlignment=Enum.TextXAlignment.Center
local result=frame("Result",gui,UDim2.fromOffset(302,170),UDim2.new(1,-318,.5,-70)); result.Visible=false
local resultTitle=label("Title",result,"",UDim2.new(1,-28,0,30),UDim2.fromOffset(14,12),22,palette.Gold)
local resultText=label("Text",result,"",UDim2.new(1,-28,0,70),UDim2.fromOffset(14,46),16)
local returnButton=button("Return",result,"마을에서 다시 도전",UDim2.new(1,-28,0,34),UDim2.fromOffset(14,122))
returnButton.Activated:Connect(function() result.Visible=false; action:FireServer("Cancel") end)
local board=frame("Records",gui,UDim2.fromOffset(570,394),UDim2.new(.5,-285,.5,-197)); board.Visible=false
label("Title",board,"현재 서버 · 최고 기록",UDim2.new(1,-70,0,30),UDim2.fromOffset(18,12),22)
local close=button("Close",board,"×",UDim2.fromOffset(32,30),UDim2.new(1,-46,0,12),palette.White)
local tabA=button("TabA",board,"A · 첫 등반",UDim2.fromOffset(210,34),UDim2.fromOffset(18,54),palette.Blue)
local tabB=button("TabB",board,"B · 성장 등반",UDim2.fromOffset(210,34),UDim2.fromOffset(238,54),palette.Purple)
local personal=label("Personal",board,"",UDim2.new(1,-36,0,28),UDim2.fromOffset(18,98),14,palette.Gold)
label("Columns",board,"순위     플레이어                                  시간 / 단계",UDim2.new(1,-36,0,24),UDim2.fromOffset(18,132),13,palette.Muted)
local rows=Instance.new("ScrollingFrame"); rows.Name="Rows"; rows.Size=UDim2.new(1,-36,0,188); rows.Position=UDim2.fromOffset(18,160); rows.BackgroundTransparency=1; rows.BorderSizePixel=0; rows.ScrollBarThickness=5; rows.AutomaticCanvasSize=Enum.AutomaticSize.Y; rows.CanvasSize=UDim2.new(); rows.Parent=board
local layout=Instance.new("UIListLayout"); layout.Padding=UDim.new(0,5); layout.Parent=rows
label("Foot",board,"동점은 공동 순위 · 기록 당시 단계 표시 · 퇴장 시 제외",UDim2.new(1,-36,0,24),UDim2.fromOffset(18,360),12,palette.Muted)
local help=frame("Help",gui,UDim2.fromOffset(440,297),UDim2.new(.5,-220,.5,-148)); help.Visible=false
label("Title",help,"작은 점프가 큰 도전으로",UDim2.new(1,-36,0,34),UDim2.fromOffset(18,14),23,palette.Gold)
label("Body",help,"W A S D  이동     SPACE  점프     E  시설 이용\n\n① 파란 A 코스는 지금 바로 도전할 수 있어요.\n② 훈련 또는 완주로 "..Config.UpgradeCosts[1].."코인을 모으세요.\n③ 점프 공방에서 1단계 구매 → 보라색 B에 도전!\n\n③번 발판을 지나 별이 있는 정상까지 올라가세요.\n실패해도 코인과 성장은 유지돼요.\n접속을 종료하면 성장과 기록은 초기화돼요.",UDim2.new(1,-36,0,190),UDim2.fromOffset(18,52),15)
local helpClose=button("Close",help,"도전하러 가기",UDim2.new(1,-36,0,33),UDim2.fromOffset(18,249))
helpClose.Activated:Connect(function() help.Visible=false end)
helpButton.Activated:Connect(function() help.Visible=not help.Visible; board.Visible=false end)
local boardData={A={},B={}}; local selected="A"
local function renderBoard()
    for _,child in rows:GetChildren() do if child:IsA("GuiObject") then child:Destroy() end end
    local ticks=player:GetAttribute("Best"..selected) or 0
    personal.Text="내 "..selected.." 기록: "..(ticks>0 and string.format("%.1f초 · %d단계",ticks/10,player:GetAttribute("BestLevel"..selected) or 0) or "미완주")
    local list=boardData[selected]
    if #list==0 then label("Empty",rows,"아직 완주 기록이 없어요. 첫 기록의 주인공이 되어 보세요!",UDim2.new(1,-8,0,55),UDim2.new(),15,palette.Muted) end
    for i,row in ipairs(list) do
        local line=frame("Row"..i,rows,UDim2.new(1,-8,0,38),UDim2.new()); line.LayoutOrder=i; line.BackgroundColor3=Color3.fromRGB(42,64,76)
        label("Rank",line,tostring(row.Rank),UDim2.fromOffset(45,38),UDim2.fromOffset(10,0),17,palette.Gold)
        local name=label("Name",line,row.Name.." (@"..row.Username..")",UDim2.new(1,-210,1,0),UDim2.fromOffset(55,0),14); name.TextTruncate=Enum.TextTruncate.AtEnd; name.TextWrapped=false
        local time=label("Time",line,string.format("%.1f초 / %d단계",row.Ticks/10,row.Level),UDim2.fromOffset(142,38),UDim2.new(1,-148,0,0),14); time.TextXAlignment=Enum.TextXAlignment.Right
    end
end
recordsButton.Activated:Connect(function() board.Visible=not board.Visible; help.Visible=false; if board.Visible then action:FireServer("Records") end end)
close.Activated:Connect(function() board.Visible=false end)
tabA.Activated:Connect(function() selected="A"; renderBoard() end)
tabB.Activated:Connect(function() selected="B"; renderBoard() end)
local function update()
    local cash=player:GetAttribute("Coins") or 0; local lv=player:GetAttribute("Level") or 0
    local course=player:GetAttribute("Course") or ""
    local cost=Config.UpgradeCosts[lv+1]
    coins.Text=tostring(cash).."  코인"
    level.Text=string.format("점프 %d단계  ·  높이 %d",lv,Config.JumpHeights[lv+1])
    price.Text=cost and ("다음 강화 "..cost.."코인  ·  공방에서 E") or "최대 단계 · 최고 기록에 도전하세요"
    fill.Size=UDim2.fromScale(cost and math.clamp(cash/cost,0,1) or 1,1)
    run.Visible=course~=""
    if course~="" then
        runTitle.Text=course.."  /  "..Config.Courses[course].Name
        progress.Text=(player:GetAttribute("Progress") or 0)>=3 and "③ 통과 완료 → ★ 정상으로!" or "③ 순서 확인 지점을 지나세요"
        goal.Text="발판 끝에서 다음 발판을 향해 점프!\n실패해도 코인과 성장은 그대로예요."
        result.Visible=false
    elseif Config.Day==1 then goal.Text="파란 A 코스에서 이동과 점프를 익혀 보세요."
    elseif Config.Day==2 then goal.Text="초록 훈련장에서 코인을 모아\n노란 공방에서 점프를 강화하세요."
    elseif lv==0 and cash<(cost or Config.UpgradeCosts[1]) then goal.Text="훈련하거나 A를 완주해\n첫 강화에 필요한 "..Config.UpgradeCosts[1].."코인을 모으세요."
    elseif lv==0 then goal.Text=Config.UpgradeCosts[1].."코인 달성! 노란 점프 공방에서\nE를 눌러 1단계를 구매하세요."
    elseif (player:GetAttribute("BestB") or 0)==0 then goal.Text="보라색 B 코스에 도전하세요!\n성장한 점프로 정상까지 올라가세요."
    else goal.Text="두 코스 완주 성공! 더 높이 성장하고\n서버 최고 기록에 도전해 보세요." end
    if Config.Day==1 then coins.Text="DAY 1 · 첫 점프"; level.Text="이동 · 점프 · 착지"; price.Text="WASD 이동 / SPACE 점프" end
end
player.AttributeChanged:Connect(update); update()
local noticeId=0; local resultId=0
local function showNotice(text,kind)
    noticeId+=1; local token=noticeId
    noticeText.Text=text
    -- 항상 Color3를 사용합니다.
    noticeText.TextColor3=(kind=="coin" or kind=="upgrade") and palette.Gold or palette.White
    notice.Visible=true
    task.delay(4,function() if noticeId==token then notice.Visible=false end end)
end
event.OnClientEvent:Connect(function(kind,data)
    if kind=="Notice" then showNotice(data.Text,data.Kind)
    elseif kind=="Finish" then
        resultId+=1; local token=resultId
        result.Visible=true; resultTitle.Text=data.Course.." 코스 완주!"
        resultText.Text=string.format("%.1f초   ·   +%d코인\n%s\n정상의 E 또는 아래 버튼으로 귀환",data.Ticks/10,data.Reward,data.Improved and "★ 새로운 최고 기록!" or "성공! 다음 기록에도 도전해 보세요.")
        -- UI 안에서만 작은 축하 효과를 재생해 착지 시야를 가리지 않습니다.
        for i=1,14 do
            local dot=frame("Confetti",result,UDim2.fromOffset(5,7),UDim2.fromScale(i/15,.05)); dot.BackgroundColor3=i%2==0 and palette.Gold or palette.Blue; dot.Rotation=i*27
            TweenService:Create(dot,TweenInfo.new(1.2),{Position=UDim2.fromScale(i/15,.8),BackgroundTransparency=1}):Play()
            task.delay(1.3,function() dot:Destroy() end)
        end
        task.delay(14,function() if resultId==token then result.Visible=false end end)
    elseif kind=="Records" then boardData=data; renderBoard() end
end)
local refresh=0
RunService.RenderStepped:Connect(function(dt)
    if run.Visible then timer.Text=string.format("%.1f초",math.max(0,workspace:GetServerTimeNow()-(player:GetAttribute("Started") or 0))) end
    refresh+=dt
    if refresh>=2 then refresh=0; if board.Visible then action:FireServer("Records") end end
end)
-- 시작 카메라: 타워가 전방에 보이도록 한 번만 방향을 맞춥니다.
task.spawn(function()
    local char=player.Character or player.CharacterAdded:Wait()
    local root=char:WaitForChild("HumanoidRootPart")
    task.wait(.3)
    workspace.CurrentCamera.CFrame=CFrame.lookAt(root.Position+Vector3.new(0,15,23),root.Position+Vector3.new(0,5,-18))
    showNotice("코스를 완주하거나 훈련하여 코인을 모으고 점프를 강화하세요.")
end)
]=])
local function buildWorld()
-- 1일차 공간 템플릿. 설치 시 실행되어 편집 가능한 Part를 만듭니다.
-- Day 3: B는 A와 같은 구조에 높이/색/입장 조건을 바꾼 코스입니다.
local day = INSTALL_DAY or 4
local Config=require(game.ReplicatedStorage.JumpUp.Config)
local Lighting=game:GetService("Lighting")
local root=Instance.new("Model"); root.Name="JumpUpWorld"; root:SetAttribute("LectureDay",day); root.Parent=workspace
local function folder(name) local f=Instance.new("Folder"); f.Name=name; f.Parent=root; return f end
local village=folder("Village"); local decor=folder("Scenery"); local courses=folder("Courses"); local hazards=folder("Hazards")
local C={Cream=Color3.fromRGB(249,238,206),Green=Color3.fromRGB(113,172,105),Dark=Color3.fromRGB(39,65,78),Gold=Color3.fromRGB(255,195,72),Blue=Color3.fromRGB(48,169,235),Purple=Color3.fromRGB(157,109,239)}
local function part(parent,name,size,pos,color,material,shape)
    local p=Instance.new("Part"); p.Name=name; p.Size=size; p.CFrame=CFrame.new(pos); p.Color=color; p.Material=material or Enum.Material.SmoothPlastic; p.Anchored=true
    p.TopSurface=Enum.SurfaceType.Smooth; p.BottomSurface=Enum.SurfaceType.Smooth
    if shape then p.Shape=shape end
    p.Parent=parent; return p
end
local function sign(parent,name,pos,title,sub,color,width)
    local post=part(parent,name,Vector3.new(1,5,1),pos,C.Dark,Enum.Material.Wood)
    local board=part(parent,name.."Board",Vector3.new(width or 14,5,.6),pos+Vector3.new(0,4,0),color)
    local gui=Instance.new("SurfaceGui"); gui.Face=Enum.NormalId.Front; gui.CanvasSize=Vector2.new(700,250); gui.Parent=board
    local text=Instance.new("TextLabel"); text.Size=UDim2.fromScale(.94,.5); text.Position=UDim2.fromScale(.03,.07); text.BackgroundTransparency=1; text.Text=title; text.Font=Enum.Font.GothamBold; text.TextSize=48; text.TextColor3=C.Cream; text.Parent=gui
    local desc=text:Clone(); desc.Position=UDim2.fromScale(.03,.57); desc.Size=UDim2.fromScale(.94,.32); desc.Font=Enum.Font.Gotham; desc.TextSize=26; desc.Text=sub; desc.Parent=gui
    -- Front is -Z; rotate so village arrivals (+Z) see the board.
    board.CFrame*=CFrame.Angles(0,math.pi,0)
    return post
end
local function label(p,text,color)
    local gui=Instance.new("BillboardGui"); gui.Name="Label"; gui.Size=UDim2.fromOffset(220,55); gui.StudsOffset=Vector3.new(0,3,0); gui.MaxDistance=65; gui.AlwaysOnTop=false; gui.Parent=p
    local l=Instance.new("TextLabel"); l.Size=UDim2.fromScale(1,1); l.BackgroundColor3=C.Dark; l.BackgroundTransparency=.15; l.TextColor3=color or C.Cream; l.Text=text; l.TextSize=17; l.Font=Enum.Font.GothamBold; l.TextWrapped=true; l.Parent=gui
    local corner=Instance.new("UICorner"); corner.CornerRadius=UDim.new(0,10); corner.Parent=l
end
local function prompt(p,action,object)
    local pp=Instance.new("ProximityPrompt"); pp.ActionText=action; pp.ObjectText=object; pp.MaxActivationDistance=10; pp.RequiresLineOfSight=false; pp.HoldDuration=.2; pp.Parent=p
end
part(decor,"Island",Vector3.new(142,12,156),Vector3.new(0,-6,10),C.Green,Enum.Material.Grass)
part(decor,"IslandRock",Vector3.new(132,18,145),Vector3.new(0,-20,10),Color3.fromRGB(101,117,122),Enum.Material.Slate)
part(village,"MainPath",Vector3.new(16,.15,86),Vector3.new(0,.08,36),C.Cream,Enum.Material.Sandstone)
part(village,"CrossPath",Vector3.new(110,.16,12),Vector3.new(0,.1,32),C.Cream,Enum.Material.Sandstone)
local plaza=part(village,"Plaza",Vector3.new(.2,40,40),Vector3.new(0,.15,48),C.Cream,Enum.Material.Sandstone,Enum.PartType.Cylinder); plaza.CFrame*=CFrame.Angles(0,0,math.pi/2)
local spawn=Instance.new("SpawnLocation"); spawn.Name="Spawn"; spawn.Size=Vector3.new(9,.3,9); spawn.Position=Vector3.new(0,.4,60); spawn.Anchored=true; spawn.Neutral=true; spawn.Duration=0; spawn.Transparency=1; spawn.Parent=village
sign(village,"Welcome",Vector3.new(0,2.5,72),"점프업 타워 마을","훈련 → 점프 강화 → 두 코스 완주",C.Dark,25)
for _,x in ipairs({-42,42}) do
    local color=x<0 and Color3.fromRGB(218,142,100) or Color3.fromRGB(117,170,191)
    part(decor,"Cottage",Vector3.new(20,13,17),Vector3.new(x,6.5,53),C.Cream,Enum.Material.Plaster)
    local roof=part(decor,"Roof",Vector3.new(24,4,21),Vector3.new(x,14.5,53),color,Enum.Material.Slate)
    part(decor,"Door",Vector3.new(4,7,.3),Vector3.new(x,3.5,44.4),C.Dark,Enum.Material.Wood)
    for _,dx in ipairs({-6,6}) do part(decor,"Window",Vector3.new(3,4,.4),Vector3.new(x+dx,7,44.3),Color3.fromRGB(187,230,235),Enum.Material.Glass) end
    for _,dx in ipairs({-9,9}) do part(decor,"PorchPost",Vector3.new(.6,10,.6),Vector3.new(x+dx,5,41),color,Enum.Material.Wood) end
    part(decor,"Porch",Vector3.new(22,1,6),Vector3.new(x,.5,42),color)
end
-- 중앙 타워는 코스의 기준점. 장식이 착지 경로를 침범하지 않습니다.
part(decor,"Tower",Vector3.new(15,39,15),Vector3.new(0,19.5,-25),Color3.fromRGB(232,222,197),Enum.Material.Limestone)
for y=0,40,8 do part(decor,"TowerBand",Vector3.new(17,1,17),Vector3.new(0,y,-25),C.Dark) end
part(decor,"Crown",Vector3.new(19,3,19),Vector3.new(0,41,-25),C.Gold,Enum.Material.Metal)
local beacon=part(decor,"Beacon",Vector3.new(5,9,5),Vector3.new(0,47,-25),C.Gold,Enum.Material.Neon); beacon.CanCollide=false
local light=Instance.new("PointLight"); light.Color=C.Gold; light.Range=30; light.Brightness=1; light.Parent=beacon
for _,side in ipairs({-1,1}) do
    for z=-50,75,25 do
        local x=side*63
        part(decor,"Trunk",Vector3.new(2,6,2),Vector3.new(x,3,z),Color3.fromRGB(128,91,61),Enum.Material.Wood)
        part(decor,"Tree",Vector3.new(9,11,9),Vector3.new(x,10,z),Color3.fromRGB(62,132,101),Enum.Material.Grass,Enum.PartType.Ball)
    end
end
task.wait()
-- 2일차 시설: E 상호작용. 1일차에는 아직 설치하지 않습니다.
if day>=2 then
    part(village,"TrainingMat",Vector3.new(18,.4,15),Vector3.new(-28,.3,32),Color3.fromRGB(70,164,121))
    local training=part(village,"Training",Vector3.new(4,4,4),Vector3.new(-28,2.5,32),Color3.fromRGB(120,237,162),Enum.Material.Neon,Enum.PartType.Ball)
    prompt(training,"훈련하기 · +"..Config.TrainingReward.."코인","점프 연구소 · "..Config.TrainingCooldown.."초 간격")
    sign(village,"TrainingSign",Vector3.new(-28,2.5,23),"01  훈련장","E · +"..Config.TrainingReward.."코인 / "..Config.TrainingCooldown.."초 간격",Color3.fromRGB(40,112,87),19)
    part(village,"UpgradeMat",Vector3.new(18,.4,15),Vector3.new(28,.3,32),C.Gold)
    local upgrade=part(village,"Upgrade",Vector3.new(4,5,4),Vector3.new(28,3,32),C.Gold,Enum.Material.Neon)
    prompt(upgrade,"점프 강화","점프 공방 · 가격은 화면 확인")
    sign(village,"UpgradeSign",Vector3.new(28,2.5,23),"02  점프 공방","1단계부터 B 코스 해금",Color3.fromRGB(151,103,38),19)
    -- 높이 8: 0단계(7)는 닿기 어렵고 1단계(9)부터 올라갈 수 있는 연습대.
    local practice=part(village,"Practice8",Vector3.new(10,8,8),Vector3.new(51,4,27),C.Gold)
    label(practice,"성장 체험대\n높이 8 · 1단계로 점프!",C.Gold)
end
local function course(id,side,rise,color)
    local model=Instance.new("Model"); model.Name=id; model:SetAttribute("LessonDay",id=="A" and 1 or 3); model.Parent=courses
    local sx=side*29
    part(village,"Approach"..id,Vector3.new(13,.2,16),Vector3.new(sx,.2,16),C.Cream,Enum.Material.Sandstone)
    local start=part(model,"Start",Vector3.new(13,1,12),Vector3.new(sx,.6,10),color)
    label(start,id.." · "..Config.Courses[id].Name.."\n"..Config.Courses[id].RequiredLevel.."단계 · "..(day>=3 and "완주 +"..Config.Courses[id].Reward or "점프 연습"),color)
    for i=1,5 do
        local x=sx+(i%2==0 and side*11 or 0)
        local pos=Vector3.new(x,1+rise*i,10-i*11)
        local p=part(model,i==5 and "Finish" or "Pad"..i,Vector3.new(13,1.4,12),pos,color)
        p:SetAttribute("Step",i); p:SetAttribute("Rise",rise)
        local trim=part(model,"Edge"..i,Vector3.new(13,.12,.4),pos+Vector3.new(0,.76,5.7),C.Cream,Enum.Material.Neon); trim.CanCollide=false
        local gui=Instance.new("SurfaceGui"); gui.Face=Enum.NormalId.Top; gui.CanvasSize=Vector2.new(300,300); gui.Parent=p
        local text=Instance.new("TextLabel"); text.Size=UDim2.fromScale(1,1); text.BackgroundTransparency=1; text.Text=i==5 and "★" or tostring(i); text.TextColor3=C.Cream; text.TextSize=150; text.Font=Enum.Font.GothamBold; text.Parent=gui
        if i==3 then label(p,"③ 순서 확인\n지나서 정상으로!",C.Cream) end
        if i==5 then
            -- 도착 옆 귀환 데크는 충분히 넓어 결과 확인 중 떨어지지 않습니다.
            local deck=part(model,"SummitDeck",Vector3.new(13,1.4,10),pos+Vector3.new(0,0,-11),C.Cream)
            local back=part(model,"Return",Vector3.new(3,5,3),deck.Position+Vector3.new(0,3,0),C.Gold,Enum.Material.Neon)
            prompt(back,"마을로 돌아가기",id.." 정상 · 완주 후 재도전")
            label(back,id.." 정상\nE · 마을로 귀환",C.Gold)
            for _,dx in ipairs({-6,6}) do part(model,"SummitRail",Vector3.new(.4,3,10),deck.Position+Vector3.new(dx,2,0),color) end
        end
    end
    local lava=part(hazards,"Lava"..id,Vector3.new(36,.4,60),Vector3.new(side*33,.3,-27),Color3.fromRGB(237,92,65),Enum.Material.Neon)
    for z=-53,3,8 do part(decor,"LavaCrust",Vector3.new(34,.16,1),Vector3.new(side*33,.6,z),Color3.fromRGB(255,175,69),Enum.Material.Neon).CanCollide=false end
    sign(decor,"Danger"..id,Vector3.new(side*52,2.5,7),"! 낙하 주의","실패해도 성장 유지",Color3.fromRGB(164,65,49),13)
end
course("A",-1,3.5,C.Blue)
if day>=3 then course("B",1,6,C.Purple) end
-- 낙사 안전망: 섬 밖으로 나가면 즉시 마을에서 재시작합니다.
local void=part(hazards,"Void",Vector3.new(450,2,450),Vector3.new(0,-32,0),C.Dark); void.Transparency=1
Lighting.ClockTime=13.5; Lighting.Brightness=2.5; Lighting.Ambient=Color3.fromRGB(137,151,168); Lighting.OutdoorAmbient=Color3.fromRGB(160,177,185)
Lighting.GlobalShadows=true
local atmosphere=Instance.new("Atmosphere"); atmosphere.Name="JumpUpAtmosphere"; atmosphere.Density=.23; atmosphere.Offset=.15; atmosphere.Color=Color3.fromRGB(199,225,246); atmosphere.Parent=Lighting
local bloom=Instance.new("BloomEffect"); bloom.Name="JumpUpBloom"; bloom.Intensity=.15; bloom.Size=24; bloom.Threshold=1.5; bloom.Parent=Lighting
workspace.Gravity=196.2
workspace.FallenPartsDestroyHeight=-80
local sp=game:GetService("StarterPlayer"); sp.CharacterUseJumpPower=false; sp.CharacterJumpHeight=7; sp.CharacterWalkSpeed=16; sp.CameraMaxZoomDistance=70; sp.CameraMinZoomDistance=8
workspace.CurrentCamera.CFrame=CFrame.lookAt(Vector3.new(105,83,135),Vector3.new(0,10,0))
return "World built: day "..day..", "..#root:GetDescendants().." objects"

end
print(buildWorld())
do
local function applyAssets()
-- 강사 제공 외형 패스. 편집 모드에서 실행하며 수강생이 개별 Part를 수정할 수 있습니다.
-- Roblox의 사각 Studs 표면입니다. 기존 발판의 크기/높이/충돌은 바꾸지 않습니다.
local world=workspace:WaitForChild("JumpUpWorld")
local old=world:FindFirstChild("StudDetails")
if old then old:Destroy() end
local details=Instance.new("Folder"); details.Name="StudDetails"; details.Parent=world
local C={Cream=Color3.fromRGB(251,235,197),Dark=Color3.fromRGB(41,69,87),Gold=Color3.fromRGB(255,196,60),Mint=Color3.fromRGB(86,178,114)}
local created=0
local function block(parent,name,size,cf,color)
    local p=Instance.new("Part"); p.Name=name; p.Size=size; p.CFrame=cf; p.Color=color
    p.Material=Enum.Material.SmoothPlastic; p.Anchored=true; p.CanCollide=false; p.CanTouch=false; p.CanQuery=false; p.CastShadow=true
    p.TopSurface=Enum.SurfaceType.Smooth; p.BottomSurface=Enum.SurfaceType.Smooth; p.Parent=parent
    return p
end
-- Roblox 고유의 사각 스터드 표면. 원기둥/개별 돌기 Part를 생성하지 않습니다.
-- SurfaceType.Studs는 정사각형 패턴, Inlet은 사각 홈 패턴입니다.
local function studSurface(base,face)
    base.Material=Enum.Material.Plastic
    base[(face or "Top").."Surface"]=Enum.SurfaceType.Studs
    base:SetAttribute("SurfaceStyle","RobloxSquareStuds")
    created+=1
end
local originals=world:GetDescendants()
for _,p in ipairs(originals) do
    if not p:IsA("Part") then continue end
    local n=p.Name
    if n=="Island" then
        p.Material=Enum.Material.SmoothPlastic; p.Color=Color3.fromRGB(110,184,112)
        studSurface(p)
    elseif n=="IslandRock" then p.Material=Enum.Material.SmoothPlastic; p.Color=Color3.fromRGB(74,106,122)
    elseif n=="MainPath" or n=="CrossPath" or n:match("^Approach") then
        p.Material=Enum.Material.SmoothPlastic; p.Color=C.Cream; studSurface(p)
    elseif n=="Cottage" then
        p.Material=Enum.Material.SmoothPlastic; p.Color=C.Cream
        -- 건물 앞면의 얕은 블록 줄눈. 출입 경로와 충돌하지 않는 외형입니다.
        local facade=Instance.new("Model"); facade.Name=(p.Position.X<0 and "TrainingHouse" or "JumpWorkshop").."_Brickwork"
        for row=1,5 do for column=1,5 do
            local dx=(column-3)*3.9
            if not (math.abs(dx)<3 and row<4) then
                block(facade,"WallBrick",Vector3.new(3.7,2.3,.18),CFrame.new(p.Position.X+dx,1.3+(row-1)*2.5,p.Position.Z-8.6),row%2==0 and C.Cream or Color3.fromRGB(240,218,174))
            end
        end end
        facade.Parent=details; task.wait()
    elseif n=="Roof" then
        p.Material=Enum.Material.SmoothPlastic
        studSurface(p)
        local roof=Instance.new("Model");roof.Name="SteppedBlockRoof"
        for level=1,3 do
            local b=block(roof,"RoofBrick"..level,Vector3.new(p.Size.X-level*4,1.2,p.Size.Z-level*3),p.CFrame*CFrame.new(0,p.Size.Y/2+(level-.5)*1.2,0),p.Color)
            studSurface(b)
        end
        roof.Parent=details; task.wait()
    elseif n=="Tower" then
        p.Material=Enum.Material.SmoothPlastic; p.Color=C.Cream
        studSurface(p,"Front"); studSurface(p,"Back"); studSurface(p,"Left"); studSurface(p,"Right")
        local wall=Instance.new("Model");wall.Name="TowerBlockCourses"
        local colors={Color3.fromRGB(239,151,88),Color3.fromRGB(81,172,207),Color3.fromRGB(150,126,216),C.Gold,Color3.fromRGB(91,184,143)}
        for level=1,5 do
            local y=3.6+(level-1)*8
            for _,side in ipairs({-1,1}) do
                block(wall,"CornerBrick",Vector3.new(2,6.7,2),CFrame.new(side*6.65,y,-18.35),colors[level])
            end
        end
        wall.Parent=details;task.wait()
    elseif n=="TowerBand" or n=="Crown" then
        p.Material=Enum.Material.SmoothPlastic
        studSurface(p)
    elseif n=="Tree" then
        -- 구형 수관을 계단형 블록 수관으로 변경: 선택/크기 변경을 직접 연습할 수 있습니다.
        p.Shape=Enum.PartType.Block; p.Material=Enum.Material.SmoothPlastic; p.Size=Vector3.new(9,4,9); p.Position=Vector3.new(p.Position.X,8,p.Position.Z)
        p.Color=C.Mint; studSurface(p)
        local leaves=Instance.new("Model");leaves.Name="BlockTreeCrown"
        for tier=1,2 do
            local leaf=block(leaves,"LeafBrick"..tier,Vector3.new(9-tier*2,2.5,9-tier*2),p.CFrame*CFrame.new(0,2+(tier-.5)*2.5,0),tier==1 and Color3.fromRGB(76,159,102) or Color3.fromRGB(135,202,118))
            studSurface(leaf)
        end
        leaves.Parent=details;task.wait()
    elseif n=="Trunk" or n=="Porch" or n=="PorchPost" then
        p.Material=Enum.Material.SmoothPlastic
        if n=="Porch" then studSurface(p) end
    elseif n=="TrainingMat" or n=="UpgradeMat" or n=="Practice8" then
        p.Material=Enum.Material.SmoothPlastic; studSurface(p)
    elseif n=="Training" then
        p.Shape=Enum.PartType.Block; p.Material=Enum.Material.SmoothPlastic; p.Color=Color3.fromRGB(101,222,139); studSurface(p)
    elseif n=="Upgrade" then
        p.Material=Enum.Material.SmoothPlastic; studSurface(p)
    elseif n=="Start" or n:match("^Pad%d") or n=="Finish" or n=="SummitDeck" then
        p.Material=Enum.Material.SmoothPlastic
        -- 번호/별 SurfaceGui는 그대로 유지합니다. 표면 패턴은 충돌 형태를 바꾸지 않습니다.
        studSurface(p)
    end
end
-- 수업 비교 코너: 실제 게임 경로에서 벗어난 마을의 남동쪽에 배치합니다.
local oldExamples=world:FindFirstChild("AssetExamples");if oldExamples then oldExamples:Destroy() end
local examples=Instance.new("Folder");examples.Name="AssetExamples";examples:SetAttribute("LessonDay",1);examples.Parent=world
local function plaque(name,x,title,subtitle)
    local pedestal=block(examples,name,Vector3.new(12,.6,11),CFrame.new(x,.35,77),C.Dark)
    studSurface(pedestal)
    local board=block(examples,name.."_Plaque",Vector3.new(12,3,.4),CFrame.new(x,2,70),C.Dark)
    local gui=Instance.new("SurfaceGui");gui.Face=Enum.NormalId.Front;gui.CanvasSize=Vector2.new(600,150);gui.Parent=board
    for i,text in ipairs({title,subtitle}) do
        local l=Instance.new("TextLabel");l.Size=UDim2.fromScale(.96,.46);l.Position=UDim2.fromScale(.02,(i-1)*.47);l.BackgroundTransparency=1;l.Text=text;l.Font=Enum.Font.GothamBold;l.TextSize=i==1 and 28 or 21;l.TextColor3=i==1 and C.Gold or C.Cream;l.Parent=gui
    end
end
plaque("BlockDisplay",19,"01  블록 상자","Part 조합 · 모양을 직접 수정")
plaque("MeshDisplay",34,"02  메시 상자","메시 + 텍스처 · 제공 모델")
plaque("NatureDisplay",49,"03  메시 소품","모양과 표면 표현 비교")
local crate=Instance.new("Model");crate.Name="StudCrate";crate:SetAttribute("AssetKind","PartAssembly");crate:SetAttribute("LearningGoal","Part를 조합하고 색/크기를 바꾸기");crate.Parent=examples
local body=block(crate,"CrateBody",Vector3.new(5,4.5,5),CFrame.new(19,2.9,77),Color3.fromRGB(217,147,72))
for _,x in ipairs({-2.3,2.3}) do for _,z in ipairs({-2.3,2.3}) do block(crate,"CornerBrick",Vector3.new(.6,5,.6),CFrame.new(19+x,3.15,77+z),C.Cream) end end
local lid=block(crate,"StudLid",Vector3.new(5.8,.6,5.8),CFrame.new(19,5.45,77),C.Gold);studSurface(lid)
world:SetAttribute("AssetStyle","RobloxSquareStudVillage_v3")
world:SetAttribute("StudCount",nil)
world:SetAttribute("StudSurfaceCount",created)
return "Roblox square stud style applied: "..created.." native surfaces, zero added stud parts"

end
print(applyAssets())
end
do
local function applyAssets()
-- 강사 제공 메시/텍스처 비교 소품. 실행 스크립트 없이 검토한 MeshPart만 생성합니다.
-- Creator Store의 무료 제공 모델을 사용합니다. 기하학과 TextureID를 따로 관찰하세요.
local definitions={
    {Name="TexturedCrate",Mesh="rbxassetid://138692917631157",Texture="rbxassetid://134137530577562",Size=Vector3.new(5.8,4.2184,5.7662),X=34,Creator="FelinG0re",AssetId="115810242322588"},
    {Name="TexturedMushroom",Mesh="rbxassetid://5312376268",Texture="rbxassetid://5331383041",Size=Vector3.new(6,5.6537,5.9902),X=49,Creator="GibsonKid64",AssetId="5333522982"},
}
local storage=game:GetService("ServerStorage")
local library=storage:FindFirstChild("JumpUpLessonLibrary")
if not library then library=Instance.new("Folder");library.Name="JumpUpLessonLibrary";library.Parent=storage end
local examples=workspace.JumpUpWorld:WaitForChild("AssetExamples")
for _,d in ipairs(definitions) do
    local cached=library:FindFirstChild(d.Name)
    if not cached then
        local ok,mesh=pcall(function()
            return game:GetService("AssetService"):CreateMeshPartAsync(Content.fromUri(d.Mesh),{CollisionFidelity=Enum.CollisionFidelity.Box,RenderFidelity=Enum.RenderFidelity.Automatic})
        end)
        assert(ok and mesh,"교육용 메시를 불러오지 못했습니다: "..d.Name.." / "..tostring(mesh))
        mesh.Name=d.Name;mesh.TextureID=d.Texture;mesh.Size=d.Size;mesh.Color=Color3.new(1,1,1)
        mesh.Material=Enum.Material.SmoothPlastic;mesh.Anchored=true;mesh.CanCollide=false;mesh.CanTouch=false;mesh.CanQuery=true
        mesh.CFrame=CFrame.new();mesh.Parent=library;cached=mesh
    end
    local old=examples:FindFirstChild(d.Name);if old then old:Destroy() end
    local model=Instance.new("Model");model.Name=d.Name
    model:SetAttribute("AssetKind","MeshPart + TextureID");model:SetAttribute("LessonDay",1)
    model:SetAttribute("Creator",d.Creator);model:SetAttribute("SourceUrl","https://create.roblox.com/store/asset/"..d.AssetId)
    model:SetAttribute("LearningGoal","메시는 모양, 텍스처는 표면 이미지: 위치/회전/크기를 바꾸고 TextureID를 관찰하세요.")
    local part=cached:Clone();part.Name="MeshWithTexture";part.Size=d.Size;part.CFrame=CFrame.new(d.X,.68+d.Size.Y/2,77);part.Parent=model
    model.PrimaryPart=part;model.Parent=examples
    task.wait()
end
return "Two reviewed mesh + texture examples installed"

end
print(applyAssets())
end
game:GetService("ChangeHistoryService"):SetWaypoint("JumpUp Day 3 installed")
