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
