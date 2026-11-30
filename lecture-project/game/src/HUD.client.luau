-- 강사 제공 UI. 4일차 실습: 목표 문구, 색, 기록 표시를 수정하세요.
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
