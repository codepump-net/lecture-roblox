-- 위치: Workspace -> MovingPad (Part, Anchored=true) -> MoveScript (Script)
local TweenService = game:GetService("TweenService")
local pad = script.Parent

local info = TweenInfo.new(2, Enum.EasingStyle.Sine, Enum.EasingDirection.InOut, -1, true)
local goal = { Position = pad.Position + Vector3.new(12, 0, 0) }
TweenService:Create(pad, info, goal):Play()
