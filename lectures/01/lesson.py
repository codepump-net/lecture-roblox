"""1일차 편집 원본. 대괄호 영역은 이후 작성할 본문이다."""
from blocks import agenda, chapter, draft

SESSION = 1
DATE = '2026-12-08'
SUBTITLE = ('Studio 기초·3D 월드 빌딩', 'Studio Basics and 3D World Building')
CURRICULUM = 'session-01-studio-building'
TOPICS = [('Studio 화면과 Part 조작', 'Studio Interface and Part Editing'),
          ('짧은 Obby 제작과 테스트', 'Building and Testing a Short Obby'),
          ('마을 에셋·재질·조명', 'Village Assets, Materials, and Lighting')]
SLIDES = [
    agenda(DATE, TOPICS, ('마을과 장애물 코스가 있는 탐험 공간 제작', 'Build an Exploration Space with a Village and Obstacle Course')),
    chapter(1, TOPICS[0], ('15:00–16:00 · 이동·크기·회전·고정·충돌', '15:00–16:00 · Move, Scale, Rotate, Anchor, and Collision')),
    draft('part-properties', ('Part 속성', 'Part Properties')),
    chapter(2, TOPICS[1], ('16:00–17:00 · 출발 지점과 발판 배치', '16:00–17:00 · Spawn and Platform Placement')),
    draft('obby-practice', ('실습: 짧은 장애물 코스', 'Practice: A Short Obstacle Course'), practice=True),
    chapter(3, TOPICS[2], ('17:00–18:00 · 제공 에셋으로 마을 구성', '17:00–18:00 · Assemble a Village with Provided Assets')),
    dict(id='stud-surfaces', title=('로블록스 스터드 표면', 'Roblox Stud Surfaces'),
         lead=('Part의 면에 표시하는 사각 스터드 무늬', 'Square Stud Details Displayed on a Part’s Surface'),
         status='verified', source_ids=['R-STUDS'],
         review_note='SurfaceType Items의 Studs·Smooth·Inlet 설명과 한영 본문 및 표를 대조했다. LEGO 원통 돌기를 추가하는 방식으로 설명하지 않는다.',
         columns=[[
             dict(kind='concepts', items=[dict(
                 term=('Studs - 면 전체에 사각 스터드를 표시하는 표면 유형', 'Studs - A Surface Type with Square Stud Details'),
                 details=[('SurfaceType 값에 따라 면의 세부 무늬 구분', 'The SurfaceType value determines the surface detail.')])]),
             dict(kind='table', head=[('SurfaceType', 'SurfaceType'), ('표면 표현', 'Surface Detail')], rows=[
                 [('Studs', 'Studs'), ('사각 스터드', 'Square studs')],
                 [('Inlet', 'Inlet'), ('스터드 위치에 대응하는 사각 홈', 'Square holes corresponding to stud positions')],
                 [('Smooth', 'Smooth'), ('추가 세부 무늬 없음', 'No additional surface detail')],
             ])]]),
    dict(id='meshpart', title=('MeshPart', 'MeshPart'),
         lead=('사용자 정의 메시를 포함하는 3D 파트', 'A 3D Part with a Custom Mesh'),
         status='verified', source_ids=['R-MESH'],
         review_note='공식 MeshPart Description의 형상·텍스처 역할을 대조했다. 고급 생성 API와 런타임 MeshId 수정은 수업 범위에 넣지 않았다.',
         columns=[[dict(kind='concepts', items=[dict(
             term=('MeshPart - 사용자 정의 메시를 포함하는 BasePart', 'MeshPart - A BasePart with a Custom Mesh'),
             details=[('MeshId: 표시할 메시의 에셋 참조', 'MeshId: asset reference for the displayed mesh'),
                      ('TextureID: 메시 표면에 적용할 텍스처 참조', 'TextureID: texture reference for the mesh surface')])])]])
]
