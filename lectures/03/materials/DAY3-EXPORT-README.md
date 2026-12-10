# 3일차 실습 배포 리소스 (`Day3Final`, Place ID: `117904026355869`)

## 1. 포함된 Luau 스크립트 (10종)
| 파일명 | Studio 배치 위치 | 종류 | 줄 수 |
|---|---|---|---:|
| `scripts/01_GameConfig.luau` | `ReplicatedStorage.GameConfig` | `ModuleScript` | 25 |
| `scripts/02_LeaderstatsSetup.luau` | `ServerScriptService.LeaderstatsSetup` | `Script` | 26 |
| `scripts/03_CheckpointServer.luau` | `ServerScriptService.CheckpointServer` | `Script` | 46 |
| `scripts/04_FinishServer.luau` | `ServerScriptService.FinishServer` | `Script` | 30 |
| `scripts/05_HudClient.luau` | `StarterGui.TowerHUD.HudClient` | `LocalScript` | 36 |
| `scripts/06_UpgradeServer.luau` | `ServerScriptService.UpgradeServer` | `Script` | 56 |
| `scripts/07_ShopClient.luau` | `StarterGui.TowerHUD.ShopClient` | `LocalScript` | 21 |
| `scripts/08_BannerClient.luau` | `StarterGui.TowerHUD.BannerClient` | `LocalScript` | 31 |
| `scripts/09_BgmClient.luau` | `StarterPlayer.StarterPlayerScripts.BgmClient` | `LocalScript` | 10 |
| `scripts/10_MovingPad.luau` | `Workspace.MovingPad.MoveScript` *(선택)* | `Script` | 7 |

## 2. SoundService 무료 오디오 Asset ID (Creator Store 검증 완료)
| 이름 | SoundId | Volume | Looped |
|---|---|---:|---|
| `BGM` | `rbxassetid://104439502290763` | `0.3499999940395355` | `true` |
| `BuySFX` | `rbxassetid://1319346243` | `0.699999988079071` | `false` |
| `CheckpointSFX` | `rbxassetid://3083215641` | `0.699999988079071` | `false` |
| `ClearSFX` | `rbxassetid://9045751375` | `0.800000011920929` | `false` |

## 3. 체크포인트 · 정상 패드 배치 (`Workspace.TowerCheckpoints`)
| 이름 | 좌표 (X, Y, Z) | 크기 | 비고 |
|---|---|---|---|
| `CP1` | `(26.70, 63.35, -49.80)` | `(8.0, 0.5, 8.0)` | 기본 빨강 → 도달 초록 |
| `CP2` | `(-41.30, 87.25, -49.80)` | `(10.0, 0.5, 10.0)` | 기본 빨강 → 도달 초록 |
| `CP3` | `(13.70, 142.25, -49.80)` | `(10.0, 0.5, 10.0)` | 기본 빨강 → 도달 초록 |
| `Finish` | `(-42.30, 201.25, -62.50)` | `(10.0, 0.5, 10.0)` | `ClearParticles` (`ParticleEmitter`, `Enabled = false`) 포함 |

## 4. 실습 진행 순서
- 상세 단계별 따라하기는 함께 포함된 `PRACTICE-GUIDE.md`를 참고하세요.
