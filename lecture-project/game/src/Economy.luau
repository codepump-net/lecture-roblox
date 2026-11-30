-- 2일차: 입력 → 조건 확인 → 변수 변경 → 결과 표시.
local Config = require(game.ReplicatedStorage.JumpUp.Config)
local State = require(script.Parent.State)
local Economy = {}
function Economy.Train(player)
    local s = State.Get(player)
    if not s or not State.AliveNear(player, workspace.JumpUpWorld.Village.Training, 9) then return false end
    if s.Course then State.Notify(player,"도전을 취소한 뒤 훈련할 수 있어요."); return false end
    local now = workspace:GetServerTimeNow()
    if now - s.LastTrain < Config.TrainingCooldown then return false end
    s.LastTrain = now
    s.Coins += Config.TrainingReward -- 실습: 획득량은 Config에서 수정합니다.
    State.Sync(player)
    State.Notify(player,"훈련 성공! +"..Config.TrainingReward.."코인", "coin")
    return true
end
function Economy.Buy(player)
    local s = State.Get(player)
    if not s or not State.AliveNear(player, workspace.JumpUpWorld.Village.Upgrade, 9) then return false end
    if s.Course then State.Notify(player,"도전을 취소한 뒤 업그레이드할 수 있어요."); return false end
    local now = workspace:GetServerTimeNow()
    if now - s.LastBuy < 0.5 then return false end
    s.LastBuy = now
    local price = Config.UpgradeCosts[s.Level + 1]
    if not price then State.Notify(player,"최대 단계예요! 이제 최고 기록에 도전하세요."); return false end
    if s.Coins < price then State.Notify(player,"코인이 부족해요. 훈련하거나 A 코스를 완주해 보세요."); return false end
    -- 서버에서 중간 대기 없이 한 번에 처리: 중복 구매와 음수 잔액 방지.
    s.Coins -= price
    s.Level += 1
    State.ApplyJump(player)
    State.Sync(player)
    State.Notify(player,"점프 "..s.Level.."단계! 높이 "..Config.JumpHeights[s.Level+1].." studs", "upgrade")
    return true
end
return Economy
