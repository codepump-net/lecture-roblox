-- 수강생 수정 영역: 2일차 보상/가격/점프, 3일차 코스 조건.
local Config = {
    Title = "점프업 타워 마을",
    Day = 4, -- 설치 파일이 해당 일차로 지정합니다.
    TrainingReward = 5,
    TrainingCooldown = 2,
    UpgradeCosts = {20, 40, 80},
    JumpHeights = {7, 9, 11, 13},
    WalkSpeed = 16,
    Courses = {
        A = {Name = "첫 등반", Reward = 10, RequiredLevel = 0, Color = Color3.fromRGB(48, 169, 235)},
        B = {Name = "성장 등반", Reward = 20, RequiredLevel = 1, Color = Color3.fromRGB(157, 109, 239)},
    },
}
return Config
