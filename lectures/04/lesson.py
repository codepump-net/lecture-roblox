"""4일차 편집 원본. 변동 가능한 게시 요건은 본문 작성 시 재확인한다."""
from blocks import agenda, chapter, draft

SESSION = 4
DATE = '2026-12-11'
SUBTITLE = ('멀티플레이·경쟁 기능·게시', 'Multiplayer, Competition, and Publishing')
CURRICULUM = 'session-04-multiplayer-publishing'
TOPICS = [('서버와 클라이언트', 'Server and Client'),
          ('개인 기록과 2인 테스트', 'Individual Records and Two-player Tests'),
          ('게시·접속 확인·결과 공유', 'Publishing, Access Checks, and Sharing')]
SLIDES = [
    agenda(DATE, TOPICS, ('함께 플레이할 게임의 기록과 접속 상태 확인', 'Verify Player Records and Access to the Multiplayer Game')),
    chapter(1, TOPICS[0], ('15:00–16:00 · 상태 관리와 화면 표시', '15:00–16:00 · State Management and Display')),
    dict(id='client-server', title=('서버와 클라이언트의 역할', 'Server and Client Roles'),
         lead=('게임 상태를 관리하는 서버와 각 플레이어의 실행 환경', 'The Server Manages State; Each Player Has a Client'),
         status='verified', source_ids=['R-RUNTIME'],
         review_note='Server·Client·Replication 절과 한영 표를 대조했다. 모든 객체가 모든 클라이언트에 항상 복제된다는 주장은 포함하지 않았다.',
         columns=[[
             dict(kind='concepts', items=[dict(
                 term=('클라이언트–서버 모델 - 서버와 연결된 클라이언트의 역할 분담', 'Client–Server Model - Roles Shared Across a Server and Connected Clients'),
                 details=[('서버가 게임 상태의 최종 권한을 가지고 클라이언트와 동기화', 'The server is the final authority for game state and synchronizes connected clients.')])]),
             dict(kind='table', head=[('구분', 'Component'), ('역할', 'Role')], rows=[
                 [('서버', 'Server'), ('게임 상태 유지와 연결된 클라이언트 동기화', 'Maintain game state and synchronize connected clients')],
                 [('클라이언트', 'Client'), ('받은 데이터로 3D 화면과 클라이언트 스크립트 실행', 'Render the 3D world and run applicable scripts using received data')]
             ])]]),
    chapter(2, TOPICS[1], ('16:00–17:00 · 기록·보상의 개별 반영', '16:00–17:00 · Separate Records and Rewards')),
    draft('multiplayer-practice', ('실습: 두 플레이어 테스트', 'Practice: Two-player Testing'), practice=True),
    chapter(3, TOPICS[2], ('17:00–18:00 · 이름·설명·접근 설정', '17:00–18:00 · Name, Description, and Access Settings')),
    draft('publishing', ('게임 게시와 접근 설정', 'Game Publishing and Access Settings'))
]
