-- 위치: StarterPlayer -> StarterPlayerScripts -> BgmClient (LocalScript)
local SoundService = game:GetService("SoundService")
local bgm = SoundService:FindFirstChild("BGM")

if bgm and bgm:IsA("Sound") then
	bgm.Looped = true
	if not bgm.IsPlaying then
		bgm:Play()
	end
end
