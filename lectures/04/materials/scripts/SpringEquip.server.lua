local spring = workspace:WaitForChild("Spring")
local prompt = spring:WaitForChild("ProximityPrompt")

local function wear(char) -- 팔에 액세서리 끼우기
    local arm = char:FindFirstChild("RightUpperArm")
        or char["Right Arm"] -- R6
    local handle = spring:Clone()
    handle:ClearAllChildren() -- 복사본의 프롬프트 제거
    handle.Name = "Handle"
    handle.Size = Vector3.new(1.4, 1.1, 1.4) -- 팔 둘레에 맞춤
    handle.Anchored = false
    handle.CanCollide = false
    handle.Massless = true
    -- 같은 이름끼리 결합
    arm.RightShoulderAttachment:Clone().Parent = handle
    local accessory = Instance.new("Accessory")
    accessory.Name = "ArmSpring"
    handle.Parent = accessory
    char.Humanoid:AddAccessory(accessory)
    return accessory
end

local function makeTool(player) -- 핫바 칸 만들기
    local tool = Instance.new("Tool")
    tool.Name = "스프링"
    tool.RequiresHandle = false -- 손에는 들지 않음
    local accessory
    tool.Equipped:Connect(function() -- 착용
        accessory = wear(player.Character)
    end)
    tool.Unequipped:Connect(function() -- 미착용
        accessory:Destroy()
    end)
    tool.Parent = player.Backpack
    return tool
end

prompt.Triggered:Connect(function(player)
    if not player:GetAttribute("HasSpring") then return end
    local char, bag = player.Character, player.Backpack
    local tool = char:FindFirstChild("스프링")
        or bag:FindFirstChild("스프링") or makeTool(player)
    char.Humanoid:EquipTool(tool)
end)
