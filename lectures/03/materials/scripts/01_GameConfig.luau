-- 위치: ReplicatedStorage -> GameConfig (ModuleScript)
-- 역할: 여러 스크립트가 함께 읽는 보상·구간·업그레이드 수치 단일 관리

local GameConfig = {
	-- 1단계: 기본 진행 및 완주 보상
	FinishReward = 10,
	TotalStages = 3,
	RespawnOffset = Vector3.new(0, 4, 0),

	-- 2단계: 점프·스피드 능력 업그레이드 표 (0~3단계)
	Upgrades = {
		Jump = {
			Label = "점프",
			Costs = { 10, 20, 40 },
			Values = { 7.2, 9, 11, 13 },
		},
		Speed = {
			Label = "스피드",
			Costs = { 10, 20, 40 },
			Values = { 16, 20, 24, 28 },
		},
	},
}

return GameConfig
