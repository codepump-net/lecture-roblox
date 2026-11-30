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
