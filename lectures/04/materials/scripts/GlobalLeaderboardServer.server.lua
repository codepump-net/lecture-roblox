-- 위치: ServerScriptService -> GlobalLeaderboardServer (Script)
-- 역할: 완주 횟수를 OrderedDataStore에 저장하고 상위 10명을 로비 게시판에 표시

local DataStoreService = game:GetService("DataStoreService")
local Players = game:GetService("Players")
local UserService = game:GetService("UserService")

local rankStore = DataStoreService:GetOrderedDataStore("MyTowerClearsRank_v1")
local rankList = workspace:WaitForChild("Top10Board"):WaitForChild("BoardGui"):WaitForChild("Container"):WaitForChild("RankList")

local nameCache = {} -- 한 번 찾은 이름은 다시 묻지 않음

-- 1. 사용자 ID로 표시 이름 찾기
local function getPlayerName(userId)
	if nameCache[userId] then return nameCache[userId] end
	local name = "Player_" .. userId -- 찾지 못했을 때 쓸 임시 이름
	local ok, infos = pcall(function()
		return UserService:GetUserInfosByUserIdsAsync({ userId })
	end)
	if ok and infos[1] then
		name = infos[1].DisplayName
	end
	nameCache[userId] = name
	return name
end

-- 2. 플레이어의 누적 완주 횟수를 순위 저장소에 저장
local function syncPlayerRank(player)
	if not player:GetAttribute("DataLoaded") then return end -- 기록을 불러오기 전에는 저장하지 않음
	if player.UserId <= 0 then return end -- Server & Clients 테스트 계정 제외
	local clears = player.leaderstats.Clears.Value
	if clears <= 0 then return end

	local ok, err = pcall(function()
		rankStore:SetAsync(tostring(player.UserId), clears)
	end)
	if not ok then
		warn("[Top10] 랭킹 저장 실패:", player.Name, err)
	end
end

-- 3. 게시판 한 줄에 글자 붙이기
local function addText(row, text, x, width, align, color)
	local label = Instance.new("TextLabel")
	label.Position = UDim2.fromScale(x, 0)
	label.Size = UDim2.fromScale(width, 1)
	label.BackgroundTransparency = 1
	label.Font = Enum.Font.GothamBold
	label.TextSize = 24
	label.Text = text
	label.TextColor3 = color
	label.TextXAlignment = align
	label.Parent = row
end

-- 4. 상위 10명을 조회해 게시판 다시 그리기 (게시판에 10줄이 모두 보임)
local function drawBoard()
	local ok, pages = pcall(function()
		return rankStore:GetSortedAsync(false, 10)
	end)
	if not ok then
		warn("[Top10] 랭킹 조회 실패:", pages)
		return
	end
	local entries = pages:GetCurrentPage()

	-- 이름 찾기처럼 기다리는 일을 먼저 끝내고, 지우기와 그리기는 한 번에 한다
	-- 그래서 갱신이 겹쳐도 줄이 두 번 생기지 않는다
	local names = {}
	for rank, entry in ipairs(entries) do
		names[rank] = getPlayerName(tonumber(entry.key))
	end

	for _, child in rankList:GetChildren() do
		if child:IsA("Frame") then child:Destroy() end
	end

	for rank, entry in ipairs(entries) do
		local row = Instance.new("Frame")
		row.LayoutOrder = rank
		row.Size = UDim2.new(1, -12, 0, 50)
		row.BackgroundColor3 = if rank <= 3 then Color3.fromRGB(34, 72, 53) else Color3.fromRGB(32, 44, 38)
		row.BorderSizePixel = 0
		row.Parent = rankList

		local rankColor = if rank == 1 then Color3.fromRGB(255, 215, 90) else Color3.fromRGB(235, 245, 240)
		addText(row, "#" .. rank, 0.03, 0.18, Enum.TextXAlignment.Left, rankColor)
		addText(row, names[rank], 0.22, 0.52, Enum.TextXAlignment.Left, Color3.fromRGB(255, 255, 255))
		addText(row, entry.value .. "회", 0.74, 0.23, Enum.TextXAlignment.Right, Color3.fromRGB(156, 226, 185))
	end
end

-- 5. 기록을 불러왔을 때와 완주했을 때: 내 기록을 저장한 뒤 바로 다시 그리기
local function watch(player)
	local function update()
		syncPlayerRank(player)
		drawBoard()
	end
	player:GetAttributeChangedSignal("DataLoaded"):Connect(update)
	player:GetAttributeChangedSignal("Finished"):Connect(update)
end

Players.PlayerAdded:Connect(watch)
for _, player in Players:GetPlayers() do -- 이 스크립트보다 먼저 들어온 플레이어
	watch(player)
end

-- 6. 다른 서버의 기록도 보이도록 60초마다 다시 그리기
while true do
	drawBoard()
	task.wait(60)
end
