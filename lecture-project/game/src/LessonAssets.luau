-- 강사 제공 메시/텍스처 비교 소품. 실행 스크립트 없이 검토한 MeshPart만 생성합니다.
-- Creator Store의 무료 제공 모델을 사용합니다. 기하학과 TextureID를 따로 관찰하세요.
local definitions={
    {Name="TexturedCrate",Mesh="rbxassetid://138692917631157",Texture="rbxassetid://134137530577562",Size=Vector3.new(5.8,4.2184,5.7662),X=34,Creator="FelinG0re",AssetId="115810242322588"},
    {Name="TexturedMushroom",Mesh="rbxassetid://5312376268",Texture="rbxassetid://5331383041",Size=Vector3.new(6,5.6537,5.9902),X=49,Creator="GibsonKid64",AssetId="5333522982"},
}
local storage=game:GetService("ServerStorage")
local library=storage:FindFirstChild("JumpUpLessonLibrary")
if not library then library=Instance.new("Folder");library.Name="JumpUpLessonLibrary";library.Parent=storage end
local examples=workspace.JumpUpWorld:WaitForChild("AssetExamples")
for _,d in ipairs(definitions) do
    local cached=library:FindFirstChild(d.Name)
    if not cached then
        local ok,mesh=pcall(function()
            return game:GetService("AssetService"):CreateMeshPartAsync(Content.fromUri(d.Mesh),{CollisionFidelity=Enum.CollisionFidelity.Box,RenderFidelity=Enum.RenderFidelity.Automatic})
        end)
        assert(ok and mesh,"교육용 메시를 불러오지 못했습니다: "..d.Name.." / "..tostring(mesh))
        mesh.Name=d.Name;mesh.TextureID=d.Texture;mesh.Size=d.Size;mesh.Color=Color3.new(1,1,1)
        mesh.Material=Enum.Material.SmoothPlastic;mesh.Anchored=true;mesh.CanCollide=false;mesh.CanTouch=false;mesh.CanQuery=true
        mesh.CFrame=CFrame.new();mesh.Parent=library;cached=mesh
    end
    local old=examples:FindFirstChild(d.Name);if old then old:Destroy() end
    local model=Instance.new("Model");model.Name=d.Name
    model:SetAttribute("AssetKind","MeshPart + TextureID");model:SetAttribute("LessonDay",1)
    model:SetAttribute("Creator",d.Creator);model:SetAttribute("SourceUrl","https://create.roblox.com/store/asset/"..d.AssetId)
    model:SetAttribute("LearningGoal","메시는 모양, 텍스처는 표면 이미지: 위치/회전/크기를 바꾸고 TextureID를 관찰하세요.")
    local part=cached:Clone();part.Name="MeshWithTexture";part.Size=d.Size;part.CFrame=CFrame.new(d.X,.68+d.Size.Y/2,77);part.Parent=model
    model.PrimaryPart=part;model.Parent=examples
    task.wait()
end
return "Two reviewed mesh + texture examples installed"
