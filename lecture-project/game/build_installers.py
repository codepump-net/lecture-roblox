"""Build four standalone Command Bar installers from the reviewed Luau sources."""
from pathlib import Path
ROOT = Path(__file__).resolve().parent
SRC = ROOT / 'src'
def quote(source):
    for n in range(1,10):
        eq = '='*n
        if ']'+eq+']' not in source:
            return '['+eq+'['+source+']'+eq+']'
    raise ValueError('long bracket delimiter unavailable')
for day in range(1,5):
    lines = [f'''-- 점프업 타워 마을 · Day {day} 누적 설치본
-- Studio 편집 모드의 Command Bar에 전체를 붙여 넣어 실행합니다.
assert(not game:GetService("RunService"):IsRunning(), "플레이를 중지하고 설치하세요.")
local INSTALL_DAY = {day}
local SS=game:GetService("ServerStorage")
local backup=SS:FindFirstChild("JumpUpOriginalBackup") or Instance.new("Folder")
backup.Name="JumpUpOriginalBackup"; backup.Parent=SS
for _,name in ipairs({{"Baseplate","SpawnLocation"}}) do
    local obj=workspace:FindFirstChild(name)
    if obj then obj.Parent=backup end
end
for _,pair in ipairs({{{{workspace,"JumpUpWorld"}},{{game.ReplicatedStorage,"JumpUp"}},{{game.ServerScriptService,"JumpUpServer"}},{{game.StarterPlayer.StarterPlayerScripts,"JumpUpClient"}}}}) do
    local old=pair[1]:FindFirstChild(pair[2]); if old then old:Destroy() end
end
for _,name in ipairs({{"JumpUpAtmosphere","JumpUpBloom"}}) do local o=game.Lighting:FindFirstChild(name); if o then o:Destroy() end end
local shared=Instance.new("Folder"); shared.Name="JumpUp"; shared.Parent=game.ReplicatedStorage
local server=Instance.new("Folder"); server.Name="JumpUpServer"; server.Parent=game.ServerScriptService
local function source(class,name,parent,code)
    local s=Instance.new(class); s.Name=name; s.Source=code; s.Parent=parent; return s
end
''']
    config=(SRC/'Config.luau').read_text().replace('Day = 4,',f'Day = {day},')
    lines += [f'source("ModuleScript","Config",shared,{quote(config)})']
    for name in ['Action','Event']:
        lines += [f'local ev=Instance.new("RemoteEvent"); ev.Name="{name}"; ev.Parent=shared']
    for name in ['State','Economy','Records','Challenge']:
        lines += [f'source("ModuleScript","{name}",server,{quote((SRC/(name+".luau")).read_text())})']
    lines += [f'source("Script","Bootstrap",server,{quote((SRC/"Bootstrap.server.luau").read_text())})']
    lines += [f'source("LocalScript","JumpUpClient",game.StarterPlayer.StarterPlayerScripts,{quote((SRC/"HUD.client.luau").read_text())})']
    world=(SRC/'World.luau').read_text()
    lines += ['local function buildWorld()\n'+world+'\nend\nprint(buildWorld())']
    for name in ['StudStyle', 'LessonAssets']:
        code=(SRC/(name+'.luau')).read_text()
        lines += ['do\nlocal function applyAssets()\n'+code+'\nend\nprint(applyAssets())\nend']
    lines += [f'game:GetService("ChangeHistoryService"):SetWaypoint("JumpUp Day {day} installed")']
    (ROOT/'installers'/f'day-{day}.luau').write_text('\n'.join(lines)+'\n')
print('Built day-1.luau through day-4.luau')
