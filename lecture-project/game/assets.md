# 스터드 블록 월드와 교육용 에셋

2026-11-13 · 외형 구성 v1.1

## 기본 방향

월드 대부분은 직접 수정할 수 있는 Part로 구성한다. Roblox 공식 `SurfaceType.Studs`는 **표면에 반복되는 사각 스터드**다. 원형 돌기를 붙인 레고식 블록과 구분한다. 설치된 Studio의 `PlatformContent/pc/textures/studs.dds` 및 `plastic/diffuse.dds`에서도 사각 패턴을 확인했다.

이번 구현은 `Material=Plastic`과 `TopSurface=Studs`(타워는 필요한 옆면도 적용)를 사용한다. 개별 스터드 Part를 생성하지 않는다. 기존 임시 원기둥 돌기 1,136개를 제거하고, 완성본의 85개 면에 기본 스터드 표면을 적용했다. 블록 나무·계단형 지붕은 기본 Part로 구성하며 메시 비교 소품은 별도로 유지한다.

표면 표현은 발판 본체의 크기·높이·충돌을 바꾸지 않는다. 번호/별 SurfaceGui와 게임 규칙은 유지한다.

공식 근거: [SurfaceType — Studs / Inlet](https://create.roblox.com/docs/reference/engine/enums/SurfaceType.md), [BasePart.TopSurface](https://create.roblox.com/docs/reference/engine/classes/BasePart.md).

## Explorer 구조

- `Workspace.JumpUpWorld.StudDetails`: 지붕·수관·벽면의 블록 장식. 강사가 외형을 준비하고 수강생은 선택한 Part의 색·크기·위치를 변경한다.
- `Workspace.JumpUpWorld.AssetExamples.StudCrate`: Part를 조합한 상자. `CrateBody`, `CornerBrick`, `StudLid`를 관찰한다.
- `Workspace.JumpUpWorld.AssetExamples.TexturedCrate.MeshWithTexture`: 메시와 표면 이미지를 사용하는 상자.
- `Workspace.JumpUpWorld.AssetExamples.TexturedMushroom.MeshWithTexture`: 메시와 표면 이미지를 사용하는 버섯.
- `ServerStorage.JumpUpLessonLibrary`: 메시 원형 2개. 재설치 시 복제하여 사용한다.

표지의 01~03은 Part 조합과 제공 모델을 비교하는 순서다. 전시물은 코스 외부에 있으며 모두 장식용으로 사용한다. 모델의 Attributes에는 제작자·출처·학습 목표가 들어 있다.

## 사용한 Creator Store 모델

무료 모델에서 검토한 MeshPart만 사용하며, 원본 모델의 스크립트나 다른 기능은 가져오지 않는다. 실제 설치 코드는 명시된 메시와 텍스처만 생성한다.

| 소품 | 원본 제작자·출처 | Mesh ID | Texture ID |
|---|---|---|---|
| 나무 상자 | FelinG0re · [Stylized Low Poly Crate / Wooden Box](https://create.roblox.com/store/asset/115810242322588) | 138692917631157 | 134137530577562 |
| 버섯 | GibsonKid64 · [mushroom textured](https://create.roblox.com/store/asset/5333522982) | 5312376268 | 5331383041 |

원본은 Creator Store 제공 에셋이며 자체 제작물로 표시하지 않는다. 수업용 Place에 사용할 때도 출처를 유지한다. 이번 체험에서 메시·텍스처 4개 콘텐츠의 로드 성공과 실제 외형을 확인했다. 다른 계정의 Place에서도 수업 전에 다시 확인한다.

## 2일차 1교시 비교 실습

1. 블록 상자를 선택하고 여러 Part가 Model 안에 묶여 있음을 확인한다.
2. 메시 상자를 선택하고 MeshPart의 MeshId와 TextureID를 구분한다.
3. 제공 모델 하나를 복제하고 이동·회전·크기를 바꾼다.
4. 강사는 복제본의 TextureID를 기록한 뒤 비워 모양은 유지되고 표면 이미지가 사라지는 것을 보여준다. 원래 값으로 복원한다.
5. 각자 직접 바꾼 속성과 결과를 설명한다. 동선을 가리지 않는지 플레이로 확인한다.

2일차 15시(1교시)의 이론 15분 중 약 5분을 비교에 사용한다. 모델 배치는 해당 시간의 20분 실습 안에 포함한다. 외부 모델링 도구, UV 전개, 이미지 제작·업로드는 필수 실습에 추가하지 않는다.

## 원본 및 설치본 관리

`StudStyle.luau`는 기존 월드에 외형을 적용한다. 같은 외형 패스를 다시 실행하면 이전 `StudDetails`와 비교 코너를 교체하므로 수강생의 외형 수정을 먼저 저장한다. `LessonAssets.luau`는 라이브러리를 재사용하여 소품 2개를 배치한다. `build_installers.py`는 두 파일을 Day 1~4 모두에 포함한다.

완성본은 Studio Play에서 외부 모델을 새로 삽입하지 않는다. 메시와 텍스처는 저장된 MeshPart의 콘텐츠로 로드된다.
