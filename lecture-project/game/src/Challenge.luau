-- 3일차: 출발 → 중간 순서 확인 → 완주. 중간 지점은 부활 지점이 아닙니다.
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
