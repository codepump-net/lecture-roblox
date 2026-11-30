-- rules.server.luau와 함께 Studio 테스트에서만 설치합니다.
workspace:GetAttributeChangedSignal("QAExitUser"):Connect(function()
    if workspace:GetAttribute("QAExitUser")==game.Players.LocalPlayer.UserId then
        game:GetService("StudioTestService"):LeaveTest()
    end
end)
