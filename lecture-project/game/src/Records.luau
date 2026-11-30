-- 4일차 강사 제공: 정수 0.1초 단위로 비교해서 부동소수 동점 오차를 피합니다.
local State = require(script.Parent.State)
local Records = {}
function Records.Update(s, course, seconds, level)
    local ticks = math.floor(seconds * 10 + 0.5)
    local old = s.Best[course]
    local improved = not old or ticks < old.Ticks
    if improved then s.Best[course] = {Ticks=ticks, Level=level} end
    return ticks, improved
end
function Records.Board(course)
    local list = {}
    for player, s in pairs(State.Players) do
        local best=s.Best[course]
        if best then table.insert(list,{UserId=player.UserId,Name=player.DisplayName,Username=player.Name,Ticks=best.Ticks,Level=best.Level}) end
    end
    table.sort(list,function(a,b) if a.Ticks==b.Ticks then return a.UserId < b.UserId end return a.Ticks < b.Ticks end)
    local rank=0
    for i,row in ipairs(list) do
        if i==1 or row.Ticks~=list[i-1].Ticks then rank=i end
        row.Rank=rank
    end
    return list
end
return Records
