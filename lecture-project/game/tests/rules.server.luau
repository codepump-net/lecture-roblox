-- 일시적인 Studio 통합 테스트. 게시본에는 설치하지 않습니다.
local Players=game:GetService("Players")
local S=game.ServerScriptService:WaitForChild("JumpUpServer")
local State=require(S.State); local Economy=require(S.Economy); local Challenge=require(S.Challenge); local Records=require(S.Records)
local World=workspace.JumpUpWorld
local report={}
local function check(name,condition) table.insert(report,{Name=name,Passed=condition==true}); workspace:SetAttribute("QAStage",name); print("QA",name,condition); assert(condition,name) end
local function move(p,part)
    p.Character.HumanoidRootPart:SetNetworkOwner(nil)
    p.Character:PivotTo(part.CFrame+Vector3.new(0,4,0))
    p.Character.HumanoidRootPart.AssemblyLinearVelocity=Vector3.zero
end
local function run()
    local deadline=os.clock()+60
    repeat task.wait(.2) until #Players:GetPlayers()>=2 or os.clock()>deadline
    check("Two real clients connected",#Players:GetPlayers()>=2)
    local ps=Players:GetPlayers(); local a,b=ps[1],ps[2]
    for _,p in ipairs({a,b}) do
        if not p.Character then p.CharacterAdded:Wait() end
        p.Character:WaitForChild("HumanoidRootPart"); p.Character:WaitForChild("Humanoid"); task.wait(.2)
    end
    local sa,sb=State.Get(a),State.Get(b)
    check("P01 fresh sessions",sa.Coins==0 and sb.Coins==0 and sa.Level==0 and sb.Level==0)
    move(a,World.Courses.B.Start); check("P02 B locked",not Challenge.Start(a,"B") and not sa.Course)
    move(a,World.Village.Upgrade); check("P04 insufficient balance",not Economy.Buy(a) and sa.Coins==0 and sa.Level==0)
    move(a,World.Village.Training)
    for i=1,4 do check("P03 train "..i,Economy.Train(a)); check("Training cooldown "..i,not Economy.Train(a)); task.wait(2.05) end
    check("P03 independent coins",sa.Coins==20 and sb.Coins==0)
    move(a,World.Village.Upgrade); check("P04 purchase",Economy.Buy(a) and sa.Coins==0 and sa.Level==1 and a.Character.Humanoid.JumpHeight==9)
    check("Purchase debounce",not Economy.Buy(a))
    move(a,World.Courses.A.Finish); check("P07 no start",not Challenge.Finish(a,"A") and sa.Clears==0)
    move(a,World.Courses.A.Start); Challenge.Start(a,"A"); local started=sa.Started
    check("P08 duplicate start",not Challenge.Start(a,"A") and started==sa.Started)
    move(a,World.Courses.B.Start); check("P08 other start",not Challenge.Start(a,"B") and sa.Course=="A")
    move(a,World.Village.Training); check("P08 train blocked",not Economy.Train(a) and sa.Coins==0)
    move(a,World.Village.Upgrade); check("P08 buy blocked",not Economy.Buy(a) and sa.Level==1)
    move(a,World.Courses.A.Finish); check("P07 no checkpoint",not Challenge.Finish(a,"A") and sa.Clears==0)
    Challenge.Cancel(a); check("P09 cancel",not sa.Course and sa.Level==1)
    -- 같은 코스의 동시 출발/중간/완주: 위치 이동은 규칙 검증용이며 점프 검증은 별도입니다.
    for _,p in ipairs({a,b}) do move(p,World.Courses.A.Start); Challenge.Start(p,"A") end
    task.wait(2)
    for _,p in ipairs({a,b}) do move(p,World.Courses.A.Pad3); Challenge.Pad(p,"A",3) end
    task.wait(1.2)
    for _,p in ipairs({a,b}) do move(p,World.Courses.A.Finish); Challenge.Finish(p,"A") end
    check("P11 simultaneous independent rewards",sa.Coins==10 and sb.Coins==10 and sa.Clears==1 and sb.Clears==1)
    check("P06 finish is idempotent",not Challenge.Finish(a,"A") and sa.Coins==10 and sa.Clears==1)
    -- B 정상 보상 및 기록 당시 단계.
    move(a,World.Courses.B.Start); Challenge.Start(a,"B"); task.wait(2)
    move(a,World.Courses.B.Pad3); Challenge.Pad(a,"B",3); task.wait(1.2)
    move(a,World.Courses.B.Finish); Challenge.Finish(a,"B")
    check("P05 B reward and record",sa.Coins==30 and sa.Clears==2 and sa.Best.B.Level==1)
    move(a,World.Courses.A.Start); Challenge.Start(a,"A"); a.Character.Humanoid.Health=0
    task.wait(.5); check("P09 death clears run",not sa.Course and sa.Level==1 and sa.Coins==30)
    local respawnDeadline=os.clock()+15
    repeat task.wait(.2) until (a.Character and a.Character:FindFirstChild("Humanoid") and a.Character.Humanoid.Health>0) or os.clock()>respawnDeadline
    a.Character:WaitForChild("HumanoidRootPart",5); task.wait(.5)
    check("P09 respawn reapplies jump",a.Character.Humanoid.JumpHeight==9)
    sa.Coins=200; move(a,World.Village.Upgrade); Economy.Buy(a); task.wait(.6); Economy.Buy(a); task.wait(.6)
    local balance=sa.Coins
    check("P10 maximum level",sa.Level==3 and not Economy.Buy(a) and sa.Coins==balance)
    -- 동점/미완주/개선은 실제 두 접속자의 기록 데이터를 고정해 결정적으로 확인합니다.
    sa.Best.A=nil; sb.Best.A=nil
    check("P12 unfinished excluded",#Records.Board("A")==0)
    Records.Update(sa,"A",10.04,1); Records.Update(sb,"A",10.02,0)
    local list=Records.Board("A"); check("P12 shared rank",list[1].Rank==1 and list[2].Rank==1 and list[1].Ticks==100)
    local _,improved=Records.Update(sa,"A",10.01,3); check("P12 equal retains level",not improved and sa.Best.A.Level==1)
    Records.Update(sa,"A",9.94,2); check("P12 improvement",sa.Best.A.Ticks==99 and sa.Best.A.Level==2 and Records.Board("A")[1].UserId==a.UserId)
    workspace:SetAttribute("QAExitUser",b.UserId)
    local leaveDeadline=os.clock()+20
    repeat task.wait(.2) until State.Get(b)==nil or os.clock()>leaveDeadline
    check("P12 departed removed",#Records.Board("A")==1 and State.Get(b)==nil)
end
local ok,err=xpcall(run,debug.traceback)
local json=game:GetService("HttpService"):JSONEncode({Passed=ok,Error=not ok and tostring(err) or nil,Checks=report})
print("JUMPUP_QA_RESULT "..json)
workspace:SetAttribute("JumpUpQA",json)
-- EndTest permits the controlling edit context to obtain the test report.
task.wait(2)
game:GetService("StudioTestService"):EndTest(json)
