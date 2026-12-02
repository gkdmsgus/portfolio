# -*- coding: utf-8 -*-
"""하은현 포트폴리오 사이트 생성기.

    python build.py

index.html 과 work/<slug>.html 8개를 다시 만든다.
사진을 넣으려면 photos/<slug>.jpg (또는 .png) 를 두고 다시 실행한다.
  - photos/<slug>.jpg      : 그 프로젝트의 대표 사진(카드·상세 맨 위)으로 쓴다
  - photos/<slug>-2.jpg ... : 상세 페이지 사진 묶음에 추가된다
  - photos/me.jpg           : 오른쪽 칸 사진(지금은 NE555 기판 렌더)
slug: schemaforge jetson alignit softbank pebble glife demi k1
수치는 전부 볼트(C:/brain) 경험 카드·작업 로그에 있는 값만 쓴다.
"""
import html
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
E = html.escape

KIND = {'be': '백엔드', 'inf': '인프라', 'hw': '하드웨어'}
EMAIL = 'gkdmsgus0422@gmail.com'
GITHUB = 'https://github.com/gkdmsgus'
SITE = 'https://gkdmsgus.github.io/portfolio/'
DESC = '하은현 · 백엔드 · 인프라 · 하드웨어를 함께 하는 신입. 프로젝트별 문제 → 원인 → 해결 → 결과.'
PDF = 'pdf/haeunhyeon-portfolio.pdf'


def svg(name):
    return open(os.path.join(HERE, 'parts', name + '.svg'), encoding='utf8').read()


def photos(slug):
    d = os.path.join(HERE, 'photos')
    out = []
    if not os.path.isdir(d):
        return out
    for f in sorted(os.listdir(d)):
        m = re.match(re.escape(slug) + r'(-ai)?(-\d+)?\.(jpe?g|png|webp)$', f, re.I)
        if m:
            out.append(('photos/' + f, m.group(2) is None))
    out.sort(key=lambda x: (not x[1], x[0]))
    return [p for p, _ in out]


# 미디어: ('img', 경로, 설명, 'cover'|'contain') / ('svg', 이름, 설명) / ('cover', 작은 글, 큰 글 html)
P = [
    dict(
        slug='schemaforge', name='SchemaForge', year="'26", kinds=['be', 'inf', 'hw'], wide=True,
        sub='개인 · AI 기반 PCB 설계 자동화 · 풀스택',
        period='2026.05 ~ 진행 중', role='기획 · 설계 · 구현 · 테스트 단독', team='개인',
        stack='React · TypeScript · Express · Python(skidl) · KiCad · Supabase · Docker · Render · Jetson',
        links=[('서비스 (운영 중)', 'https://schemaforge-app.duckdns.org'), ('GitHub', 'https://github.com/gkdmsgus/SchemaForge')],
        summary='AI 제안이 한 번도 채택되지 않던 원인을 좌표로 추적해, 릴레이 기판 좁은 전원선 6 → 0개.',
        title='말로 설명한 회로를 KiCad 기판과 제조 파일까지',
        lead='회로 설명에서 넷리스트, 2층 PCB 자동 배치(힘 기반)·배선(격자 A*), KiCad 설계 규칙 검사(DRC), 거버 파일까지 만드는 웹 앱입니다. 기획부터 테스트까지 혼자 만들었고, Render와 Jetson Orin Nano(ARM64) 두 곳에 배포했습니다. 무거운 작업은 동시 4개·대기 16개로 제한하고 넘치면 503으로 안내합니다.',
        media=[('img', 'img/web-schemaforge.jpg', '공개 화면: 첫 페이지에서 실제 출력한 모터 드라이버 기판을 보여 줌 (2026-12-01 캡처)', 'cover'),
               ('img', 'img/sf-ui.jpg', '결과 화면: PCB 2D 배선과 KiCad 3D를 나란히, 아래 줄에 배선·DRC·미연결 수치', 'contain', True),
               ('img', 'img/sf-schematic.jpg', '회로도 화면: 부품과 넷을 끌어 옮기고, 오른쪽에 부품 목록(BOM)', 'contain', True),
               ('img', 'img/sf-motor-board.jpg', '모터 드라이버 데모 기판 (2D 배선)', 'contain'),
               ('img', 'img/sf-relay.jpg', '생성한 릴레이 기판 (KiCad 3D)', 'contain'),
               ('img', 'img/sf-ne555.jpg', '자동 배치·배선한 NE555 SMD 기판 (KiCad 3D)', 'contain')],
        board=[('152.0 → 37.5', 'AI 수정 루프 전체 시간 (초, NE555 기판)'), ('6 → 0', '릴레이 기판 좁은 전원선, DRC 오류 0 유지'), ('8 × 18', '변경마다 돌리는 회귀 검사 (기판 8종, 18항목)')],
        cases=[
            dict(h='AI 제안이 한 번도 개선으로 채택되지 않았다',
                 p='AI가 낸 부품 이동 제안이 매번 되돌려졌습니다.',
                 c='좌표를 추적하니 원인 둘 다 제 쪽이었습니다. 프롬프트에 부품 크기가 없어 옮긴 커패시터가 옆 저항과 겹쳤고(중심 거리 0.71 mm), 그 이동으로 IC 전원 핀까지 거리가 8.03 mm에서 3.81 mm로 좋아졌는데도 점수에 디커플링 거리 항목이 없었습니다.',
                 s='프롬프트에 부품 크기와 이웃 부품을 넣고, 점수에 디커플링 거리와 부하 전류 넷의 선 폭을 추가했습니다. 부하 전류 넷은 모터·릴레이·레귤레이터에서 시작해 트랜지스터 채널과 션트 저항을 지나는 경로를 최대 4단계까지 따라가 찾습니다.',
                 r='릴레이 기판 좁은 전원선 6 → 0개(0.8 mm), DRC 오류 0 유지'),
            dict(h='검사가 실패했는데 "오류 0"으로 읽혔다',
                 p='DRC가 시간 초과로 실패하면 "위반 없음"으로 읽혀 나쁜 기판이 채택될 수 있었습니다. 되돌린 사실을 AI가 몰라 같은 제안도 반복했습니다.',
                 s='실패하면 재시도하고, 그래도 실패하면 판정하지 않고 되돌리게 했습니다(제한 30 → 90초). 라운드별 제안·채택 여부·전후 지표를 다음 요청에 넣었습니다.',
                 r='AI 수정 루프 152.0 → 37.5초 (NE555 기판, 같은 조건)'),
            dict(h='좋은 변경이 나쁜 변경과 함께 묻혔다',
                 p='선 폭 변경과 부품 이동을 한 묶음으로 판정해, 좋은 변경이 나쁜 변경과 함께 채택되고 있었습니다.',
                 s='선 폭 묶음과 배치 묶음을 나눠 따로 판정했습니다.',
                 r='같은 릴레이 기판 트랙 길이 105.08 → 90.11 mm'),
            dict(h='KiCad 공식 이미지가 ARM64를 지원하지 않았다',
                 p='KiCad 공식 Docker 이미지가 amd64만 있어 Jetson Orin Nano(ARM64)에 올릴 수 없었습니다.',
                 s='Ubuntu 22.04와 KiCad 10.0.8로 ARM64 이미지를 직접 만들었습니다.',
                 r='데모 회로 3종이 배포 점검 P1~P7 통과, 메모리 약 233 MiB'),
        ],
        note='최종 기판은 항상 미배선 0 · 겹침 0 · DRC 오류 0이 되도록, 나빠지거나 그대로인 제안은 코드가 되돌립니다.'),

    dict(
        slug='jetson', name='Jetson 홈 서버', year="'26", kinds=['inf'],
        sub='개인 · 내 프로젝트를 집 서버에서 운영',
        period='2026.11 ~ 운영 중', role='구성 · 배포 · 운영 단독', team='개인',
        stack='Jetson Orin Nano 8GB · Ubuntu · Docker · systemd · Caddy · GitHub Actions(셀프 호스티드 러너) · DuckDNS',
        links=[('젯슨에서 도는 SchemaForge', 'https://schemaforge-app.duckdns.org')],
        summary='인증서 발급 한도와 공유기 포트 차단을 넘어, 집 서버에 HTTPS와 자동 배포를 붙임.',
        title='공유기가 막은 포트, 한도에 걸린 인증서',
        lead='Jetson Orin Nano(ARM64)에 SchemaForge와 친구 협동 게임 서버를 올려 운영합니다. systemd·Docker로 띄우고, Caddy로 HTTPS를 붙이고, GitHub Actions 셀프 호스티드 러너로 main 푸시 때 자동 배포합니다.',
        media=[('svg', 'jetson-illust', '코드로 그린 일러스트 (실물 사진 아님): 젯슨 보드와 공유기, 랜선'),
               ('svg', 'jetson', '구성: 바깥 요청은 Caddy(443)를 거쳐 두 서비스로, main 푸시는 집 안 러너가 받아 배포')],
        board=[('29', '첫 자동 배포에 걸린 시간 (초)'), ('233', 'SchemaForge 컨테이너 메모리 (MiB, 대략)'), ('P1~P7', '배포 점검 전 항목 통과')],
        cases=[
            dict(h='인증서가 계속 거절됐다',
                 p='쓰던 무료 도메인은 Let\'s Encrypt 주간 발급 한도를 도메인 전체가 같이 써서 계속 429로 거절됐고, 대안 발급처가 요구하는 80번 포트는 공유기가 포워딩을 금지했습니다.',
                 s='이름마다 한도가 따로인 DuckDNS로 옮기고, 80번 대신 443번(TLS-ALPN)으로 소유를 확인하게 했습니다. 친구용 접속은 비밀번호로 막았습니다.',
                 r='즉시 발급·자동 갱신, 휴대폰 데이터망에서 HTTPS·wss 접속 확인'),
            dict(h='자동 배포가 조용히 멈춰 있었다',
                 p='오래 연결이 끊긴 러너가 GitHub에서 등록 해제돼, 푸시한 배포가 대기 상태로 멈춰 있었습니다.',
                 s='같은 배포 단계를 SSH로 직접 실행해 서비스를 먼저 올리고, 이전 설정을 백업한 뒤 러너를 다시 등록했습니다.',
                 r='러너 online 복구, 수동 실행한 배포 성공'),
            dict(h='새 이미지가 안 뜨면 서비스가 내려간다',
                 p='새 이미지가 뜨지 않으면 서비스가 그대로 내려가 있게 됩니다.',
                 s='배포 스크립트가 돌던 이미지를 남겨 두고, 새 이미지가 응답하지 않으면 이전 이미지로 되돌리게 했습니다. /health에는 돌고 있는 커밋을 표시합니다.',
                 r='되돌릴 수 있는 배포, 지금 도는 버전을 바로 확인'),
        ]),

    dict(
        slug='alignit', name='Align-it', year="'26", kinds=['be', 'inf'],
        sub='졸업작품 · 6인 · DB 설계 · 개발 환경 · 인프라',
        period='2026.03 ~ 진행 중', role='BE2: DB 설계 · 개발 환경 · 인프라', team='6인 (팀 티미룸)',
        stack='Java 21 · Spring Boot 3.5 · Spring AI · PostgreSQL(pgvector) · Redis · Kafka · Docker · QNAP NAS · Nginx',
        links=[('서비스 (운영 중)', 'https://timiroom.kro.kr'), ('백엔드 저장소', 'https://github.com/timiroom/timiroom-backend')],
        summary='DB가 시작 직후 죽던 원인(3072차원 > 인덱스 한도 2000)을 찾고, 팀 전체 개발 환경을 세움.',
        title='팀 전체가 같은 환경에서 돌릴 수 있게 만들기',
        lead='서비스 아이디어를 넣으면 RAG와 멀티 에이전트가 PRD·DB 스키마·API 스펙을 만드는 플랫폼입니다. Spring Boot 초기 세팅, build.gradle·docker-compose, 브랜치·PR 규칙 README를 만들고 DB와 인프라를 맡았습니다. 지식 그래프 영향도 분석은 학부생 논문으로 한국정보처리학회 ACK 2026에서 발표했습니다.',
        media=[('img', 'img/web-alignit.jpg', '공개 화면 (2026-12-01 캡처)', 'cover'),
               ('img', 'img/alignit-kg.jpg', '지식 그래프 화면: 테이블 하나를 고르면 바로 닿는 항목과 한 다리 건넌 항목을 나눠 보여 줌 (논문 그림)', 'contain', True),
               ('img', 'img/alignit-arch.jpg', '시스템 구조: AI 에이전트 파이프라인과 지식 그래프 기반 영향도 분석 단계 (논문 그림)', 'contain', True),
               ('img', 'img/web-alignit-agents.jpg', '에이전트 흐름: 기획 · 설계 · 검증 단계와 정합성 점수', 'contain'),
               ('img', 'img/award-smartfactory.jpg', '스마트팩토리 컨소시엄 경진대회 예선 입상 상장 (다른 팀원 이름은 가림)', 'contain')],
        board=[('8', 'NAS에서 운영 상태로 정리한 컨테이너 (kafka · zookeeper · kafka-ui · postgres · neo4j · redis · nginx · certbot)'), ('13', '설계한 테이블. 개선 필요 6건 도출 (FK 누락 2 · 인덱스 누락 3 · 벡터 인덱스 1)'), ('25/25', '운영 Java 구현과 실험용 Python 재구현의 링크 일치 (논문)')],
        cases=[
            dict(h='DB 컨테이너가 시작하자마자 죽었다',
                 p='PostgreSQL 컨테이너가 시작 직후 죽었습니다.',
                 c='text-embedding-3-large가 만드는 3072차원 벡터가 pgvector의 HNSW·IVFFlat 인덱스 한도(2000차원)를 넘었습니다.',
                 s='인덱스를 빼고 순차 스캔으로 바꾼 뒤, pgvector 업그레이드·차원 축소 같은 다음 선택지를 기록했습니다.',
                 r='DB 안정 기동, health UP'),
            dict(h='팀원의 파이프라인이 빌드조차 되지 않았다',
                 p='팀원의 RAG 파이프라인이 빌드되지 않았고(빌드 버그 3건), 검증 단계와 Kafka 발행 단계가 연결돼 있지 않았습니다.',
                 s='원본 브랜치는 두고 별도 브랜치에서 빌드 버그를 고치고 두 단계를 연결했습니다. Kafka 직렬화·NPE 방어를 넣고 하드코딩된 비밀번호를 환경변수로 바꿨습니다.',
                 r='gradle build·test 성공, Kafka 토픽 연결'),
            dict(h='아무도 로컬에서 띄워 본 적이 없었다',
                 p='파이프라인을 로컬에서 실행해 본 팀원이 없었습니다.',
                 s='로컬 Docker Compose(pgvector · Kafka · Zookeeper)와 NAS 환경을 세우고, 설치부터 API 테스트까지 따라 하는 셋업 가이드를 썼습니다.',
                 r='팀원이 같은 문서로 재현. 스마트팩토리 경진대회 예선 입상, 교내 SW 경진대회 장려상'),
        ]),

    dict(
        slug='softbank', name='SoftBank Hackathon', year="'26", kinds=['be'],
        sub='팀 Daisy · 6인 · 서류 합격 후 예선',
        period='2026.09 ~ 2026.10', role='백엔드 (Spring Boot)', team='6인 (팀 Daisy)',
        stack='Java · Spring Boot · PostgreSQL 17 · Flyway · SSE · Docker',
        links=[('팀 저장소', 'https://github.com/Softbank-Hackathon-2026-Team-Daisy/daisy')],
        summary='통합 전날 상대 파트 코드를 내 서버에 그대로 돌려, 결함 2종을 연결 전에 발견.',
        title='연결해 보기 전에, 상대 코드를 내 서버에 그대로 돌려 보기',
        lead='온프레미스와 클라우드에 같은 상태의 앱을 배포하는 시스템입니다. 배포 요청 접수, 상태 전달(SSE), 롤백 지시 API를 맡았습니다. 기능마다 스펙을 먼저 쓰고, 실제 PostgreSQL에 서버를 띄워 검증 표를 채운 뒤 PR을 올렸습니다. 아래 웹 화면은 팀 프론트엔드이고, 저는 이 화면이 부르는 서버 API를 맡았습니다.',
        media=[('img', 'img/web-daisy-overview.jpg', '팀 웹 화면 · 개요: 환경별 현재 버전과 같은 이미지인지 검증 (대회 뒤 서비스가 내려가 목업 데이터로 로컬 실행, 사용자 이름은 가림)', 'cover'),
               ('img', 'img/web-daisy-targets.jpg', '배포할 환경 고르기', 'contain'),
               ('img', 'img/web-daisy-progress.jpg', '여러 환경에 동시에 배포되는 진행 화면과 로그', 'contain'),
               ('img', 'img/web-daisy-history.jpg', '배포 이력: 버전별 결과와 승인 상태', 'contain'),
               ('img', 'img/web-daisy-environments.jpg', '환경별 연결 상태와 구성', 'contain'),
               ('img', 'img/web-daisy-login.jpg', '로그인 화면 (예시 계정은 가림)', 'contain', True),
               ('img', 'img/softbank-architecture.jpg', '서류 전형 때 정리한 시스템 구조: 앱을 한 번 읽어 명세로 만들고, 배포 대상마다 어댑터가 옮긴다 (2026-09). 예선에서는 Jenkins · terraform으로 실제 3개 환경 배포까지 구현', 'contain', True)],
        board=[('15', '머지된 담당 서버 PR'), ('232', '실제 PostgreSQL에 띄워 통과시킨 테스트 (PR #84)'), ('3', '웹 요청부터 실제 배포까지 시연한 환경')],
        cases=[
            dict(h='두 파트가 통합 전날까지 맞물려 본 적이 없었다',
                 p='백엔드와 인프라가 통합 전날까지 실제로 연결된 적이 없었습니다. 서버 테스트는 통과했지만, 제가 상상한 요청으로 통과한 것이었습니다.',
                 s='인프라 담당의 Jenkins 스크립트를 제 서버에 그대로 실행하고, 외부 의존만 같은 형식의 가짜로 바꾼 계약 검증 15항목을 만들었습니다. 처음 13개 중 2개만 통과했을 때 상대 결함으로 넘기지 않고 제 검증 스크립트의 작업 폴더 설정부터 고쳤습니다.',
                 r='15개 중 12개 통과, 남은 실패에서 ID 형식 400 거절 · 현재 배포 포인터 미갱신 결함을 통합 전에 발견'),
            dict(h='화면 문구가 배포 재시도를 깨뜨릴 뻔했다',
                 p='화면에 보일 환경 정보를 배포 설정에 넣자는 안이 나왔는데, 그 설정은 배포 입력 스냅샷과 재시도 검사에 쓰이는 값이었습니다.',
                 s='문구만 바꿔도 진행 중인 배포의 재시도가 409로 깨질 수 있어, 표시용 값은 서버 코드의 대상 표로 따로 뺐습니다.',
                 r='환경 정보 6필드 표시, 변환 코드를 지우면 테스트가 실패하는 것까지 확인'),
        ]),

    dict(
        slug='pebble', name='Pebble', year="'26", kinds=['be', 'inf'],
        sub='UMC 10기 · 일정관리 서비스 · 백엔드 팀장',
        period='2026.05 ~ 2026.08', role='백엔드 팀장 · 회원관리 · 팔로우', team='6인',
        stack='Node.js 20 · Express · TypeScript · Prisma · MySQL 8 · AWS EC2 · Docker Compose · Nginx · GitHub Actions',
        links=[('API 문서 (운영 중)', 'https://pebble.it.kr/api-docs'), ('백엔드 저장소', 'https://github.com/umc-pebble/Pebble-Backend'), ('프론트 저장소', 'https://github.com/umc-pebble/Pebble-Frontend')],
        summary='같은 초에 재발급하면 같은 토큰이 나오던 문제를 jti와 CAS로 해결. 6인 백엔드 팀장.',
        title='같은 초에 두 번 부르면 같은 토큰이 나오던 문제',
        lead='목표를 카테고리 → 마일스톤 → 할 일로 관리하는 서비스입니다. 회원가입·로그인, 토큰 재발급, 구글·네이버 소셜 로그인과 계정 연동, 임시 비밀번호, 회원 탈퇴, 팔로우를 직접 구현했고, 팀장으로 공통 응답 형식·에러 코드 단일 파일·브랜치 전략·PR 2인 승인을 운영했습니다.',
        media=[('img', 'img/web-pebble-landing.jpg', '팀 웹 화면 · 첫 페이지 (프론트 저장소를 받아 운영 API에 연결해 로컬 빌드, 로그인 전 화면)', 'cover'),
               ('img', 'img/web-pebble-swagger.jpg', '운영 중인 배포 서버의 API 문서 (Swagger, 2026-12-01 캡처)', 'contain', True),
               ('img', 'img/web-pebble-login.jpg', '로그인: 자체 로그인과 구글 · 네이버 소셜 로그인 (제가 만든 인증 API를 씀)', 'contain'),
               ('img', 'img/web-pebble-signup.jpg', '회원가입', 'contain'),
               ('img', 'img/web-pebble-auth.jpg', '제가 맡은 Auth · User 도메인 API', 'contain', True),
               ('img', 'img/umc-best.jpg', 'UMC 10기 Node.js 베스트 파트원 증서 (닉네임은 가림)', 'contain', True)],
        board=[('12', '6인 팀이 구현·배포한 도메인'), ('13 · 17', 'Prisma 모델 · 마이그레이션'), ('Best', 'UMC 10기 Node.js 파트원 선정')],
        cases=[
            dict(h='토큰 회전이 실제로는 돌지 않았다',
                 p='토큰 재발급을 같은 초 안에 두 번 부르면 같은 refresh 토큰이 나와 토큰 회전이 무력화됐습니다.',
                 c='JWT 발급 시각(iat)이 초 단위라, 같은 초에는 내용과 서명이 같아졌습니다.',
                 s='고유 ID(jti)를 넣어 매번 다른 토큰이 나오게 하고, 조건부 갱신(CAS)으로 동시 요청 중 한 건만 성공하게 했습니다.',
                 r='재발급마다 다른 토큰, 동시 요청은 한 건만 통과'),
            dict(h='메일이 실패하면 비밀번호만 바뀌었다',
                 p='임시 비밀번호 메일 발송이 실패하면 비밀번호만 바뀌고 사용자는 새 값을 받지 못했습니다.',
                 s='발송 실패 시 이전 해시로 되돌리는 보상 처리를 넣었습니다.',
                 r='메일 발송이 실패해도 기존 비밀번호로 로그인 가능'),
            dict(h='내 미들웨어가 남의 공개 API를 막았다',
                 p='제 인증 미들웨어가 다른 팀원의 공개 API까지 막았습니다.',
                 s='미들웨어를 경로 한정으로 적용하고, 이 규칙을 팀 컨벤션에 추가했습니다.',
                 r='12개 도메인 배포, DemoDay 완료. 팀 트러블슈팅 기록 6건 중 3건 작성'),
        ]),

    dict(
        slug='glife', name='GLife', year="'25", kinds=['hw'],
        sub='스마트글러브 × AI 산업안전교육 · 하드웨어 · AI',
        period='2025.05 ~ 2025.11', role='하드웨어 · AI (장갑 회로 · 데이터 수집)', team='프론트 · 백엔드 · 하드웨어/AI 세 파트',
        stack='릴리패드 아두이노 · 플렉스 센서 · IMU · 전도성 실 · 실리콘 본드(RTV-103)',
        links=[],
        summary='흔들리던 센서 값의 원인을 연결부 접촉 저항에서 찾아, 우수상과 특허 출원까지.',
        title='흔들리는 센서 값, 원인은 회로의 연결부',
        lead='장갑으로 손 동작을 읽어 가상환경 산업안전 훈련 동작을 평가하는 졸업작품입니다. 양손 플렉스 센서 10개와 손목 IMU 2개로 18채널 장갑 회로를 만들고, 팀의 DTW 기반 동작 평가에 쓸 데이터를 수집했습니다.',
        media=[('svg', 'glife-illust', '코드로 그린 일러스트 (실물 사진 아님): 손등의 릴리패드, 손가락 플렉스 센서, 전도성 실과 실리콘 고정점, 손목 IMU'),
               ('svg', 'glife', '센서 값은 10 kΩ 분압으로 읽습니다. 전도성 실 연결부의 저항이 바뀌면 그 변동이 같은 경로로 들어갑니다 (설명용 회로도)')],
        board=[('18', '장갑 회로 채널 (플렉스 10 + IMU 2)'), ('우수상', '동양미래대 EXPO 졸업전시회'), ('특허', '출원 10-2026-0141007, 공동 발명자')],
        cases=[
            dict(h='손을 움직이면 값이 흔들렸다',
                 p='손을 움직이면 센서 값이 흔들려 데이터를 쓸 수 없었습니다.',
                 c='플렉스 센서는 저항 변화를 10 kΩ 분압으로 읽는 구조라, 전도성 실과 센서·보드가 만나는 연결부의 접촉 저항이 움직임과 땀에 따라 바뀌면 그 변동이 값에 그대로 섞였습니다.',
                 s='연결부를 납땜해 접촉을 고정하고 실리콘 본드(RTV-103)로 눌러 움직임·습기에 의한 변동을 막았습니다.',
                 r='값 안정, 데이터 수집 성공. 졸업전시회 우수상, 특허 출원(공동 발명자)'),
        ]),

    dict(
        slug='demi', name='Demi', year="'25", kinds=['hw'],
        sub='YOLOv8 AI 분리수거 쓰레기통 · 하드웨어',
        period='2025.04 ~ 2025.10', role='하드웨어 (운반 구조 · 제어 코드 · 배선)', team='한이음 드림업 팀',
        stack='Raspberry Pi · 리니어 레일 · 서보 · YOLOv8',
        links=[],
        summary='칸마다 기구를 두지 않고, 레일 하나와 뚜껑 하나로 분류 투하.',
        title='칸마다 기구를 두지 않는 운반 구조',
        lead='카메라와 YOLOv8로 쓰레기 종류를 판별한 뒤, 실제로 맞는 칸에 넣는 부분을 맡았습니다. 구조 고안, 리니어 레일·서보 제어 코드, 라즈베리파이·모터 배선까지 직접 했습니다.',
        media=[('svg', 'demi-illust', '코드로 그린 일러스트 (실물 사진 아님): 리니어 레일 위 투입구와 서보, 칸 3개, 라즈베리파이 카메라'),
               ('svg', 'demi', '구조 설명용 개략도 (칸 수는 실제와 다를 수 있음)')],
        board=[],
        cases=[
            dict(h='옮길 방법이 정해져 있지 않았다',
                 p='판별한 쓰레기를 여러 칸 중 맞는 칸으로 옮길 구조가 팀에 정해져 있지 않았습니다.',
                 s='투입구를 리니어 레일에 실어 칸 위로 옮기고 서보로 바닥을 여는 구조를 고안했습니다. 칸마다 기구를 두지 않고 이동부 하나와 뚜껑 하나로 해결했습니다.',
                 r='판별 → 이동 → 투하까지 동작하는 시제품 완성'),
            dict(h='레일이 칸 위치에 정확히 멈추지 않았다',
                 p='레일이 칸 위치에 정확히 멈추지 않았습니다.',
                 s='반복 시험으로 제어 값을 조절해 칸 위치에 맞췄습니다. 다음에는 엔드스톱·엔코더 같은 기준점을 먼저 둡니다.',
                 r='한이음 드림업 2차 본선 진출'),
        ]),

    dict(
        slug='k1', name='K1A1 RC 탱크', year="'26", kinds=['hw'], wide=True,
        sub='개인 · 3D 프린트용 재설계',
        period='2026.11 ~ 진행 중', role='설계 단독', team='개인',
        stack='Python · trimesh · shapely · manifold3d · 3D 프린팅 · (예정) Arduino · A4988',
        links=[],
        summary='도면을 믿지 않고 재고 검사해서, 펜더 간섭과 궤도 처짐을 출력 전에 해결.',
        title='도면을 믿지 않고, 재고 검사해서 맞추기',
        lead='골판지 도면을 3D 프린트용으로 다시 설계하는 개인 프로젝트입니다. 치수를 코드 상수로 관리하며 STL을 만들고, 출력판 180 mm에 맞게 나누고 간섭을 검사합니다.',
        media=[('img', 'img/k1-side.jpg', '주행부 옆면 설계 (mm): 실선 정지 · 점선 늘어짐 · 점 눌림, 파란 선은 트레일링 암', 'contain'),
               ('img', 'img/k1-tensioner.jpg', '아이들러 텐셔너: 정지 상태와 바퀴가 눌린 상태 비교', 'contain', True),
               ('img', 'img/k1-upper-hull-assembly.jpg', '윗 차체 조립 모습 (여러 방향)', 'contain'),
               ('img', 'img/k1-lower-hull-full.jpg', '아래 차체 전체 (여러 방향)', 'contain'),
               ('img', 'img/k1-suspension-3d.jpg', '서스펜션 3D: 바퀴 없이 · 바퀴 포함', 'contain', True),
               ('img', 'img/k1-suspension-side.jpg', '한 바퀴의 서스펜션: 늘어짐 · 정지 · 눌림', 'contain', True),
               ('img', 'img/k1-running-gear-parts.jpg', '주행부 부품: 바퀴 · 아이들러 · 스프로킷 · 궤도 한 칸', 'contain', True),
               ('img', 'img/k1-upper-hull-parts.jpg', '윗 차체 옆판 조각 (출력 자세)', 'contain', True),
               ('img', 'img/k1-lower-hull-parts.jpg', '아래 차체 조각 (출력판 180 mm에 맞게 분할)', 'contain', True),
               ('img', 'img/k1-suspension-test-pack.jpg', '서스펜션 시험 출력 묶음', 'contain', True)],
        board=[],
        cases=[
            dict(h='도면에 자 눈금이 없었다',
                 p='도면에 자 눈금이 없어 처음 잡은 축척이 틀렸습니다.',
                 s='제작 영상 속 커팅 매트 1 cm 격자로 원근을 보정해 치수를 다시 쟀습니다.',
                 r='교차점 216개, 오차 중앙값 0.17 mm로 바퀴 홈 간격 51.2 mm 확정'),
            dict(h='도면대로면 펜더가 궤도에 닿았다',
                 p='치마판 앞 계단 51.8 mm가 궤도 윗면 53.6 mm보다 낮아, 도면대로면 앞 펜더가 궤도에 닿았습니다.',
                 s='펜더 밑면 높이를 제한하고 간섭 검사를 코드로 돌렸습니다.',
                 r='최소 간격 2.0 mm 확인'),
            dict(h='바퀴가 올라가면 궤도가 처졌다',
                 p='끝 바퀴가 올라가면 궤도가 처져 톱니를 넘을 수 있었습니다.',
                 s='바퀴 상태별 궤도 길이를 계산해 확인하고 스프링 아이들러 텐셔너를 추가했습니다.',
                 r='바퀴가 눌리면 스프링이 아이들러를 3.95 mm 밀어 궤도를 당기도록 설계 (출력 전)'),
        ]),
]

COVERS = {  # 사진이 없을 때 카드에 쓰는 글자 표지
    'softbank': ('계약 검증 15항목', '15<span class="it"> → </span>12'),
    'jetson': None, 'glife': None, 'demi': None,
}

MORE = [
    ('Mirae 리빙랩', '중·고등학생 8명 드론 블록코딩 교육.', '3회 멘토링과 발표회, 질문형 과제와 보강 세션. 전원 발표, 우수상', "'26", None),
    ('Gusring', '금천구청 다국어 민원 서식 가이드 (3인).', '기획, 서식 자료 수집·데이터 정리. 5개 언어', "'26", 'img/web-gusring.jpg', [('사이트', 'https://gusring-web.vercel.app/'), ('GitHub', 'https://github.com/gusring/gusring-web')]),
    ('MUSES', '오프라인 이벤트 크라우드펀딩 (5인).', '데모 개발 · QR 체크인 · mock API · GitHub Pages 배포. 대회 3회 수상', "'26", 'img/web-muses.jpg', [('사이트', 'https://gkdmsgus.github.io/Muses-/'), ('GitHub', 'https://github.com/gkdmsgus/Muses-')]),
    ('하루틴', '루틴 앱 (개인).', '루틴 앱 카피 과제에서 출발해 실제로 쓰려고 만든 앱. React · TypeScript · PWA, 구글 로그인·자동 저장(Firebase), GitHub Pages 자동 배포', "'26", 'img/web-haru-mobile.jpg', [('앱', 'https://gkdmsgus.github.io/haru-routine/'), ('GitHub', 'https://github.com/gkdmsgus/haru-routine')]),
    ('동글 숲', '친구 협동 3D 웹 게임 (개인).', 'Node.js + WebSocket 권위 서버가 초당 20번 상태 계산, 규칙 코드를 서버·브라우저가 함께 사용. 젯슨에서 systemd로 운영, main 푸시 때 자동 배포', "'26", 'img/web-dongle-map.jpg'),
    ('태일씨앤티 웹', '기업 웹페이지 리뉴얼 (2인).', '프론트엔드, 커밋 61. 공모전 3등 (배포가 내려가 로컬 빌드로 캡처, 직원 사진은 가림)', "'26", 'img/web-taeil.jpg', [('GitHub', 'https://github.com/miiniminimo/taeilCnt')]),
    ('알바로그', '아르바이트 통합 관리 (UMC 9기, 5인).', '백엔드(Node.js) 프로필·정산·계좌·리뷰·활동지역 API, JWT 인증. 커밋 32 (화면은 팀 프론트엔드, 배포가 내려가 로컬 빌드로 캡처)', "'25", 'img/web-albalog.jpg', [('백엔드 저장소', 'https://github.com/UMC-AlbaLog/Node.JS')]),
]

SKILLS = [
    ('백엔드 · Java', 'Java 21 · Spring Boot 3.5 · JPA · Flyway · Spring AI, SSE', '사용'),
    ('백엔드 · Node', 'Node.js · Express · TypeScript · Prisma, WebSocket 권위 서버', '사용'),
    ('데이터', 'MySQL · PostgreSQL(pgvector) · Redis · Kafka · Supabase, 스키마·ERD 설계', '사용'),
    ('인증 설계', 'JWT 토큰 회전 · 조건부 갱신(CAS) · 소셜 로그인 계정 연동 · 보상 처리', '숙련'),
    ('인프라 · 배포', 'Docker · Docker Compose · Nginx · Caddy(HTTPS 자동 발급) · GitHub Actions(셀프 호스티드 러너 CD) · systemd · AWS EC2 · Render · QNAP NAS', '사용'),
    ('운영 환경', 'Linux(Ubuntu) 서버, Jetson Orin Nano ARM64 이미지 빌드, 동시 실행 제한·되돌리기 배포', '사용'),
    ('테스트 · 검증', '실DB 통합 테스트, 계약 검증(상대 코드 그대로 실행), 네거티브 컨트롤, 회귀 검사 자동화', '사용'),
    ('회로 · 하드웨어', '아날로그·디지털 회로, 측정·납땜, 회로도·PCB 아트워크, KiCad, 센서 분압 회로, IMU 데이터 수집', '사용'),
    ('임베디드 · 제작', 'Arduino, Raspberry Pi(서보·리니어 레일 제어), 3D 프린팅, Python 3D 모델 생성', '사용'),
    ('협업', '6인 팀장: 브랜치 전략 · PR 2인 승인 · 에러 코드 단일 소스, AI 코딩 에이전트 활용', '사용'),
]

AWARDS = [
    ('국가기술자격', '<b>전자캐드기능사</b> · 한국산업인력공단', "'19"),
    ('국가기술자격', '<b>전자기능사</b> · 한국산업인력공단', "'20"),
    ('특허 출원', '<b>10-2026-0141007</b> 가상환경에서 센싱 데이터 기반 사용자 동작 평가 장치 및 방법 (공동 발명자)', "'26"),
    ('논문', '<b>한국정보처리학회 ACK 2026</b> 학부생 논문 채택·발표 (공저)', "'26"),
    ('장려상', '동양미래대 SW 경진대회 (졸업작품 Align-it)', "'26"),
    ('예선 입상', '스마트팩토리 컨소시엄 창의적 종합설계 경진대회 (Align-it)', "'26", 'img/award-smartfactory.jpg'),
    ('Best 파트원', 'UMC 10기 Node.js 파트', "'26", 'img/umc-best.jpg'),
    ('우수상', '도전! 메가시티리그전 (MUSES)', "'26"),
    ('3등', '태일씨앤티 웹페이지 리뉴얼 공모전', "'26"),
    ('최우수상', 'SCOUT Boostup 스타트업 경진대회 (MUSES)', "'26"),
    ('우수상', '창업전략 시뮬레이션 챌린지 (MUSES)', "'26"),
    ('우수상', '구로구 청소년 Mirae 리빙랩', "'26"),
    ('우수상', '동양미래대 EXPO 졸업전시회 (GLife)', "'25"),
    ('최우수상', '로컬잇슈 창업캠프 (Loopi)', "'25"),
    ('최우수상', 'AI PD Lab BOOT CAMP (팜와쓔)', "'23"),
]


def head(title, prefix, desc=None, path=''):
    desc = desc or DESC
    return f'''<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta property="og:type" content="website">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:image" content="{SITE}img/og.jpg">
<meta property="og:url" content="{SITE}{path}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{prefix}favicon.svg" type="image/svg+xml">
<script>document.documentElement.classList.add('js')</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Anton&family=Instrument+Serif:ital@0;1&display=swap" rel="stylesheet">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/pretendard@1.3.9/dist/web/static/pretendard.min.css">
<link rel="stylesheet" href="{prefix}style.css">
</head>
<body>
'''


def topbar(prefix, here):
    nav = [('index.html#work', '작업', 'work'), ('index.html#skills', '기술', 'skills'), ('index.html#awards', '수상·자격', 'awards'), ('mailto:' + EMAIL, '연락', 'contact')]
    items = ', '.join(f'<a class="ul{" on" if k == here else ""}" href="{(prefix + h) if not h.startswith("mailto") else h}">{t}</a>' for h, t, k in nav)
    return f'''<header class="top">
  <div class="brand"><a href="{prefix}index.html">◆ 하은현</a></div>
  <div><nav>{items}</nav></div>
  <div class="right"><span id="clock">서울</span><a class="ul" href="mailto:{EMAIL}">연락하기</a></div>
</header>
'''


# 오른쪽 칸에서 돌아가는 이미지 (slug, 이미지, 보이는 위치). photos/me.jpg 가 있으면 맨 앞에 본인 사진
REEL = [
    ('schemaforge', 'img/sf-ne555.jpg', 'center'),
    ('alignit', 'img/web-alignit.jpg', 'center'),
    ('pebble', 'img/web-pebble-landing.jpg', 'center'),
    ('softbank', 'img/web-daisy-progress.jpg', 'center top'),
    ('schemaforge', 'img/web-schemaforge.jpg', 'left center'),
    ('schemaforge', 'img/sf-relay.jpg', 'center'),
]
NOW = [  # 볼트 기록 기준 진행 중인 일 (2026-12)
    ('Align-it', '졸업작품 마무리 · DB · 인프라'),
    ('SchemaForge', '개발과 젯슨 서버 운영'),
    ('K1A1 RC 탱크', '3D 설계, 출력 전'),
    ('AI 기초', '11단원 공부, 연말까지'),
]


def side_blocks():
    now = ''.join(f'<li><b>{E(a)}</b><span>{E(b)}</span></li>' for a, b in NOW)
    return f'''    <div class="side-sec"><h3>요즘 하는 일</h3><ul class="now">{now}</ul></div>
    <div class="side-sec"><h3>학력 · 자격</h3><ul class="now">
      <li><b>동양미래대학교</b><span>컴퓨터소프트웨어공학과 · 졸업 예정</span></li>
      <li><b>국가기술자격</b><span>전자캐드기능사 · 전자기능사</span></li>
    </ul></div>'''


def right_col(prefix, nxt=None):
    me = os.path.exists(os.path.join(HERE, 'photos', 'me.jpg'))
    name_of = {p['slug']: p['name'] for p in P}
    if nxt is None:
        reel = REEL
        slides = ''.join(
            f'<a class="slide{" on" if i == 0 else ""}" href="{prefix}work/{s}.html" data-name="{E(name_of[s])}"><img src="{prefix}{im}" alt="{E(name_of[s])}" style="object-position:{pos}"></a>'
            for i, (s, im, pos) in enumerate(reel))
        if me:
            slides = f'<a class="slide on" href="#" data-name="하은현"><img src="{prefix}photos/me.jpg" alt="하은현"></a>' + slides.replace('class="slide on"', 'class="slide"', 1)
        first = '하은현' if me else name_of[reel[0][0]]
        visual = f'''<div class="reel" data-reel>{slides}</div>
    <div class="reel-cap"><span data-reel-name>{E(first)}</span><span class="g" data-reel-count>01 / {len(reel) + (1 if me else 0):02d}</span></div>'''
    else:
        visual = f'''<a class="next-mini" href="{nxt["slug"]}.html"><div class="frame">{card_visual(nxt, prefix)}</div>
      <div class="reel-cap"><span>다음 작업 · <b>{E(nxt["name"])}</b></span><span class="g">→</span></div></a>'''
    return f'''<aside class="col-r">
  <div>
    <div class="status"><i></i>신입 구직 중 · 백엔드 · 인프라 · 임베디드</div>
    {visual}
{side_blocks()}
  </div>
  <div class="contact">
    <div><a class="ul" href="mailto:{EMAIL}">{EMAIL}</a><br><a class="ul g" href="{GITHUB}">github.com/gkdmsgus</a></div>
    <span class="g">© 2026</span>
  </div>
</aside>
'''


def kinds_html(ks):
    return ''.join(f'<span class="kind {k}">{KIND[k]}</span>' for k in ks)


def is_ai(path):
    return '-ai' in os.path.basename(path).lower()


def photo_caption(p, path):
    return f'{p["name"]} · AI로 만든 이미지 (실물 사진 아님)' if is_ai(path) else f'{p["name"]} 사진'


def card_visual(p, prefix):
    ph = photos(p['slug'])
    if ph:
        badge = '<span class="aibadge">AI 이미지 · 실물 아님</span>' if is_ai(ph[0]) else ''
        return f'<img src="{prefix}{ph[0]}" alt="{E(photo_caption(p, ph[0]))}">{badge}'
    imgs = [m for m in p['media'] if m[0] == 'img']
    if imgs:
        m = imgs[0]
        cls = ' class="contain"' if m[3] == 'contain' else ''
        return f'<img{cls} src="{prefix}{m[1]}" alt="{E(m[2])}">'
    svgs = [m for m in p['media'] if m[0] == 'svg']
    if svgs:
        badge = '<span class="aibadge">일러스트 · 실물 아님</span>' if svgs[0][1].endswith('-illust') else ''
        return svg(svgs[0][1]) + badge
    small, big = COVERS.get(p['slug']) or (p['name'], p['name'])
    return f'<div class="cover"><small>{E(small)}</small><b>{big}</b><small>{E(p["name"])}</small></div>'


def build_index():
    cnt = {k: sum(1 for p in P if k in p['kinds']) for k in KIND}
    filt = ''.join(f'<li><button type="button" data-filter="{k}">{KIND[k]} <span>{cnt[k]:02d}</span></button></li>' for k in ['be', 'inf', 'hw'])
    cards = []
    for p in P:
        cards.append(f'''      <a class="card{" wide" if p.get("wide") else ""}" href="work/{p["slug"]}.html" data-kinds="{" ".join(p["kinds"])}" data-reveal>
        <div class="frame">{card_visual(p, "")}</div>
        <div class="cap"><div class="t"><b>{E(p["name"])}</b><span class="s2">{E(p["sub"])}</span></div><div class="y">{kinds_html(p["kinds"])}{p["year"]}</div></div>
        <p class="sum">{E(p["summary"])}</p>
        <span class="more">자세히 보기 →</span>
      </a>''')
    def more_li(row):
        n, bb, v, y, img = row[:5]
        lk = row[5] if len(row) > 5 else []
        links = ''.join(f' <a class="ul mlink" href="{u}" target="_blank" rel="noopener">{E(t)} ↗</a>' for t, u in lk)
        peek = f' data-peek="{img}"' if img else ''
        return f'<li{peek}><span class="k">{E(n)}</span><span class="v"><b>{E(bb)}</b> {E(v)}{links}</span><span class="y">{y}</span></li>'
    more = ''.join(more_li(r) for r in MORE)
    skills = ''.join(f'<li><span class="k">{E(k)}</span><span class="v">{E(v)}</span><span class="y">{E(l)}</span></li>' for k, v, l in SKILLS)
    awards = ''.join(f'<li{f" data-peek=\"{a[3]}\"" if len(a) > 3 else ""}><span class="k">{E(a[0])}{" ↗" if len(a) > 3 else ""}</span><span class="v">{a[1]}</span><span class="y">{a[2]}</span></li>' for a in AWARDS)
    page = head('하은현 포트폴리오', '') + topbar('', 'work') + f'''<div class="grid">
<aside class="col-l">
  <div>
    <h1 class="hello">안녕하세요!<br>하은현입니다.</h1>
    <p class="bio">회로와 서버를 둘 다 직접 만드는 개발자입니다. 전자캐드기능사·전자기능사를 먼저 따고 컴퓨터소프트웨어공학을 전공했고, 백엔드 팀장과 홈 서버 운영까지 해 봤습니다.</p>
    <div class="links"><a class="ul" href="{GITHUB}">GitHub ↗</a><a class="ul" href="mailto:{EMAIL}">Email ↗</a><a class="ul" href="{PDF}" target="_blank" rel="noopener">PDF로 보기 ↓</a></div>
  </div>
  <ul class="index">
    <li><button type="button" data-filter="all" class="on">전체 작업 <span>{len(P):02d}</span></button></li>
    {filt}
    <li><a href="#skills">기술 <span>{len(SKILLS):02d}</span></a></li>
    <li><a href="#awards">수상 · 자격 · 특허 <span>↓</span></a></li>
  </ul>
</aside>

<main class="col-c">
  <section class="hero">
    <p class="hey">Hey, 회로부터 서버까지.</p>
    <h2 class="display"><span class="line"><span>Circuit</span></span><span class="line"><span class="it">&amp; Server</span></span><span class="line"><span>Builder</span></span></h2>
    <div class="hero-sub"><p>백엔드 · 인프라 · 하드웨어를 함께 하는 신입. Spring Boot와 Node.js 서버를 만들고 Docker·Nginx·GitHub Actions로 배포했으며, ARM64 보드에 홈 서버를 직접 운영합니다. 센서 회로와 PCB도 만듭니다. 결과물을 만들면 검사할 항목부터 정하고, 실패하면 원인을 끝까지 좁혀 고칩니다.</p></div>
    <div class="stats" data-reveal>
      <div><b data-count="02">02</b><span>국가기술자격</span></div>
      <div><b data-count="10">10</b><span>대회 수상</span></div>
      <div><b data-count="01">01</b><span>특허 출원 (공동)</span></div>
      <div><b data-count="01">01</b><span>학회 논문 발표</span></div>
    </div>
  </section>

  <section class="sec" id="work">
    <div class="sec-h"><h2>Selected <span class="it">work</span></h2><span>카드를 누르면 문제 → 원인 → 해결 → 결과</span></div>
    <div class="cards">
{chr(10).join(cards)}
    </div>
  </section>

  <div class="marquee" aria-hidden="true"><div class="track">
    {"<span>Let's Talk</span><i>◆</i><em>함께 만들어요</em><i>◆</i>" * 4}
  </div></div>

  <section class="sec" id="more">
    <div class="sec-h"><h2>More <span class="it">projects</span></h2><span>마우스를 올리면 화면이 보여요</span></div>
    <ul class="rows" data-reveal>{more}</ul>
  </section>

  <section class="sec" id="skills">
    <div class="sec-h"><h2>Skills</h2><span>사용 = 직접 해 봄 · 숙련 = 설명할 수 있음</span></div>
    <ul class="rows" data-reveal>{skills}</ul>
  </section>

  <section class="sec" id="awards">
    <div class="sec-h"><h2>Awards <span class="it">&amp; credentials</span></h2><span>자격 2 · 특허 1 · 논문 1 · 수상 10</span></div>
    <ul class="rows" data-reveal>{awards}</ul>
  </section>

  <footer><span>Designed &amp; built by 하은현</span><span>© 2026</span></footer>
</main>
''' + right_col('') + '''</div>
<script src="site.js"></script>
</body>
</html>
'''
    open(os.path.join(HERE, 'index.html'), 'w', encoding='utf8').write(page)


def media_html(p, prefix):
    out = []
    ph = photos(p['slug'])
    items = [('img', x, photo_caption(p, x), 'contain') for x in ph] + p['media']
    hero = items[0] if items else None
    rest = items[1:]
    hero_html = ''
    if hero:
        if hero[0] == 'img':
            hero_html = f'<div class="p-hero" data-reveal><figure style="margin:0"><div class="frame" style="aspect-ratio:auto"><img src="{prefix}{hero[1]}" alt="{E(hero[2])}" style="height:auto"></div><figcaption class="g" style="font-size:12.5px;padding-top:7px">{E(hero[2])}</figcaption></figure></div>'
        else:
            hero_html = f'<div class="p-hero" data-reveal><figure style="margin:0"><div class="frame svgbox" style="aspect-ratio:16/8">{svg(hero[1])}</div><figcaption class="g" style="font-size:12.5px;padding-top:7px">{E(hero[2])}</figcaption></figure></div>'
    else:
        small, big = COVERS.get(p['slug']) or (p['name'], p['name'])
        hero_html = f'<div class="p-hero" data-reveal><div class="frame" style="aspect-ratio:16/7"><div class="cover"><small>{E(small)}</small><b>{big}</b><small>{E(p["name"])}</small></div></div></div>'
    for m in rest:
        wide = ' class="wide"' if (m[0] == 'svg' or len(rest) == 1 or (len(m) > 4 and m[4])) else ''
        if m[0] == 'img':
            out.append(f'<figure{wide} data-reveal><div class="frame"><img src="{prefix}{m[1]}" alt="{E(m[2])}"></div><figcaption>{E(m[2])}</figcaption></figure>')
        else:
            out.append(f'<figure class="wide" data-reveal><div class="frame svgbox">{svg(m[1])}</div><figcaption>{E(m[2])}</figcaption></figure>')
    gal = f'<div class="gallery">{"".join(out)}</div>' if out else ''
    return hero_html, gal


def build_work(i):
    p = P[i]
    nx = P[(i + 1) % len(P)]
    prefix = '../'
    hero_html, gal = media_html(p, prefix)
    board = ''
    if p['board']:
        board = '<div class="gallery"><figure class="wide" data-reveal><div class="board">' + ''.join(f'<div><b>{E(a)}</b><span>{E(b)}</span></div>' for a, b in p['board']) + '</div></figure></div>'
    cases = []
    for j, c in enumerate(p['cases'], 1):
        rows = [('p', '문제', c['p'])]
        if c.get('c'):
            rows.append(('c', '원인', c['c']))
        rows += [('s', '해결', c['s']), ('r', '결과', c['r'])]
        dl = ''.join(f'<dt class="{k}">{t}</dt><dd class="{k}">{E(v)}</dd>' for k, t, v in rows)
        cases.append(f'''  <section class="case" id="c{j}" data-reveal>
    <div class="case-h"><span class="num">{j:02d}</span><h2>{E(c["h"])}</h2></div>
    <dl class="steps">{dl}</dl>
  </section>''')
    toc = ''.join(f'<li><a href="#c{j}"><b>{j:02d}</b>{E(c["h"])}</a></li>' for j, c in enumerate(p['cases'], 1))
    links = ''.join(f'<a class="ul" href="{u}">{E(t)} ↗</a><br>' for t, u in p['links'])
    meta = [('기간', E(p['period'])), ('역할', E(p['role'])), ('팀', E(p['team'])), ('기술', E(p['stack']))]
    if links:
        meta.append(('링크', links))
    meta_html = ''.join(f'<li><span class="k">{k}</span><span>{v}</span></li>' for k, v in meta)
    note = f'<p class="note" data-reveal>{E(p["note"])}</p>' if p.get('note') else ''
    page = head(f'{p["name"]} · 하은현 포트폴리오', prefix, p['summary'], f'work/{p["slug"]}.html').replace('<body>', '<body class="work">', 1) + topbar(prefix, 'work') + f'''<div class="grid">
<aside class="col-l">
  <div>
    <a class="back" href="../index.html#work">← 전체 작업</a>
    <h1 class="p-name">{E(p["name"])}</h1>
    <div>{kinds_html(p["kinds"])}</div>
    <ul class="meta">{meta_html}</ul>
  </div>
  <ul class="toc">{toc}</ul>
</aside>

<main class="col-c">
  {hero_html}
  <div class="p-head" data-reveal><h1>{E(p["title"])}</h1><p>{E(p["lead"])}</p></div>
  {gal}
  {board}
  {note}
{chr(10).join(cases)}
  <a class="nextbig" href="{nx["slug"]}.html"><small>다음 작업</small><b>{E(nx["name"])} <i>→</i></b></a>
  <footer><span>Designed &amp; built by 하은현</span><span>© 2026</span></footer>
</main>
''' + right_col(prefix, nx) + '''</div>
<script src="../site.js"></script>
</body>
</html>
'''
    open(os.path.join(HERE, 'work', p['slug'] + '.html'), 'w', encoding='utf8').write(page)


if __name__ == '__main__':
    os.makedirs(os.path.join(HERE, 'work'), exist_ok=True)
    build_index()
    for i in range(len(P)):
        build_work(i)
    print('index.html + work/*.html', len(P), '개 생성')
