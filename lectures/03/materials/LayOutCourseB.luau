-- Studio 편집 모드에서 A를 복제하고 복사본 이름을 B로 바꾼 뒤 실행합니다.
assert(game:GetService("RunService"):IsEdit(), "Stop the playtest before laying out B.")

local world = workspace:FindFirstChild("JumpUpWorld")
assert(world, "Open Village-Course-A or Village-Rewards-Start first.")

local courses = world.Courses
local courseB = courses:FindFirstChild("B")
assert(courseB and courseB:IsA("Model"), "Duplicate Courses.A and name the copy B.")

local start = courseB.Start
local finish = courseB.Finish
local deck = courseB.SummitDeck
local returnPost = courseB.Return
local entrance = start.Label.TextLabel
local returnPrompt = returnPost.ProximityPrompt
local returnLabel = returnPost.Label.TextLabel
local approachTemplate = world.Village.ApproachA

-- Read the original deck center before moving its rails.
local deckCenterX = deck.Position.X
local rails = {}
for _, part in ipairs(courseB:GetChildren()) do
    if part.Name == "SummitRail" then
        rails[part] = part.Position.X < deckCenterX and -6 or 6
    end
end

local pads = {courseB.Pad1, courseB.Pad2, courseB.Pad3, courseB.Pad4, finish}
local edges = {courseB.Edge1, courseB.Edge2, courseB.Edge3, courseB.Edge4, courseB.Edge5}
local purple = Color3.fromRGB(157, 109, 239)
courseB:SetAttribute("LessonDay", 3)
start.Position = Vector3.new(29, 0.6, 10)
start.Color = purple
entrance.Text = "B · 성장 등반\n1단계 · 완주 +20코인"
entrance.TextColor3 = purple

for index, pad in ipairs(pads) do
    local x = index % 2 == 0 and 40 or 29
    pad.Position = Vector3.new(x, 1 + 6 * index, 10 - 11 * index)
    pad.Color = purple
    pad:SetAttribute("Rise", 6)
    edges[index].Position = pad.Position + Vector3.new(0, 0.76, 5.7)
end

deck.Position = finish.Position + Vector3.new(0, 0, -11)
returnPost.Position = deck.Position + Vector3.new(0, 3, 0)
returnPrompt.ObjectText = "B 정상 · 완주 후 재도전"
returnLabel.Text = "B 정상\nE · 마을로 귀환"
for rail, offset in pairs(rails) do
    rail.Position = deck.Position + Vector3.new(offset, 2, 0)
    rail.Color = purple
end

local approach = world.Village:FindFirstChild("ApproachB")
if not approach then
    approach = approachTemplate:Clone()
    approach.Name = "ApproachB"
    approach.Parent = world.Village
end
approach.Position = Vector3.new(29, approachTemplate.Position.Y, approachTemplate.Position.Z)

print("B layout ready. Edit Pad1 and update the reward and entrance sign.")
