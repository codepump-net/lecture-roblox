-- Studio Client Command Bar only. Initial placement must be made on the SERVER and allowed to settle; all five jumps use Humanoid movement.
local player=game.Players.LocalPlayer
local char=player.Character
local hum=char.Humanoid
local root=char.HumanoidRootPart

local RS=game:GetService("RunService")
local moveTarget=nil
local jumpUntil=0
RS:BindToRenderStep("JumpUpPhysical",Enum.RenderPriority.Last.Value+1,function()
    hum.Jump=os.clock()<jumpUntil
    if moveTarget then
        local delta=Vector3.new(moveTarget.X-root.Position.X,0,moveTarget.Z-root.Position.Z)
        hum:Move(delta.Magnitude>.3 and delta.Unit or Vector3.zero,false)
    end
end)
local course=workspace.JumpUpWorld.Courses[TEST_COURSE or "A"]
_G.JumpUpPhysical={}
task.spawn(function()
    local previous=course.Start
    for i=1,5 do
        local target=i==5 and course.Finish or course["Pad"..i]
        local delta=Vector3.new(target.Position.X-previous.Position.X,0,target.Position.Z-previous.Position.Z)
        local direction=delta.Unit
        local takeoff=previous.Position+direction*4.0
        moveTarget=takeoff
        local deadline=os.clock()+3
        repeat task.wait(.03) until (Vector3.new(root.Position.X,0,root.Position.Z)-Vector3.new(takeoff.X,0,takeoff.Z)).Magnitude<.7 or os.clock()>deadline
        jumpUntil=os.clock()+.16
        moveTarget=root.Position
        task.wait(.08)
        local landing=target.Position-direction*3
        moveTarget=landing
        task.wait(.65)
        local offset=target.CFrame:PointToObjectSpace(root.Position)
        local passed=hum.Health>0 and math.abs(offset.X)<7 and math.abs(offset.Z)<6.5 and offset.Y>1 and offset.Y<7
        table.insert(_G.JumpUpPhysical,{Step=i,Passed=passed,Position=tostring(root.Position),Health=hum.Health})
        if not passed then break end
        previous=target
        task.wait(.15)
    end
    RS:UnbindFromRenderStep("JumpUpPhysical")
    hum.Jump=false
    hum:Move(Vector3.zero)
end)
return "Physical course test running"
