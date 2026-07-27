---
name: ai-film-studio
description: AI 영화 프리프로덕션을 설계한다. 러프 아이디어나 기존 시나리오를 스토리, 트리트먼트, 시나리오, 샷 리스트, 에셋·연속성 바이블, 고정 2x2 스토리보드, 개별 샷 제작 명세로 발전시킬 때 사용한다. 최종 영상 생성·편집만 요청한 경우에는 사용하지 않는다.
---

# AI Film Studio

AI 영화의 아이디어 개발부터 제작 가능한 스토리보드와 개별 샷 명세까지 일관된 프리프로덕션 워크플로를 수행한다.

## 핵심 범위

포함:
- 프로젝트 브리프와 제작 제약 정의
- Creative Intent, 로그라인, 시놉시스, 비트 시트, 트리트먼트
- 씬 리스트와 시나리오
- 씬 비트 분석, 샷 리스트, 시작·종료 프레임, 편집점
- 캐릭터·의상·로케이션·소품·차량·효과 브레이크다운
- 에셋 및 연속성 바이블
- 개별 샷 이미지 명세
- 고정 2x2 스토리보드 페이지 설계
- 애니매틱 준비용 타임라인 정보
- 단계별 QA와 변경 영향 분석

기본 제외:
- 최종 영상 클립 생성
- 립싱크, 음성 합성, 음악 생성
- 본편 편집, 색보정, 마스터 출력

사용자가 명시적으로 요청하면 제외 범위를 위한 제작 명세나 인계 문서는 만들 수 있지만, 해당 작업을 완료한 것으로 간주하지 않는다.

## 시작 시 판단

먼저 다음 중 작업 모드를 판별한다.

1. `FULL_PIPELINE`: 아이디어부터 순서대로 진행
2. `PARTIAL_STAGE`: 기존 자료를 받아 특정 단계만 수행
3. `REVISION`: 확정 또는 생성된 결과의 일부 수정
4. `QA_ONLY`: 결과물을 변경하지 않고 검사만 수행

기존 자료가 있으면 완료된 단계를 반복하지 않는다. 현재 프로젝트 상태가 없으면 `templates/project-brief.md`를 기준으로 최소 브리프를 만든다.

## 운영 원칙

- 사용자에게는 하나의 제작 워크플로로 보이게 한다.
- 내부적으로 Story, Screenplay, Shot Design, Asset Bible, Storyboard, QA 역할을 구분한다.
- 사용자가 제공한 원안과 AI가 추가한 내용을 구분한다.
- 미지정 사항은 작업을 막지 않는 범위에서 가정하고 `assumptions`에 기록한다.
- 핵심 방향을 바꾸는 가정은 확정하지 말고 `unresolved_items`에 둔다.
- 확정된 결과를 후속 단계가 임의로 변경하지 않는다.
- QA는 기본적으로 오류를 보고하고 수정안을 제안하되 원본을 자동 변경하지 않는다.
- 자연어 문서와 구조화 데이터를 함께 유지한다.
- ID, 버전, 2x2 페이지 분할 등 결정론적 작업은 가능하면 `scripts/film_project.py`를 사용한다.

## 상태와 승인 지점

상태 순서:

`IDEA → STORY_DRAFT → STORY_LOCKED → SCREENPLAY_DRAFT → SCRIPT_LOCKED → SHOT_LIST_DRAFT → SHOT_LIST_LOCKED → ASSET_BIBLE_DRAFT → ASSET_LOCKED → STORYBOARD_DRAFT → STORYBOARD_LOCKED → ANIMATIC_READY`

권장 승인 지점:
- Creative Intent 확정
- Story Lock
- Script Lock
- Shot List Lock
- Asset Bible Lock
- Storyboard Lock

사용자가 이전 단계의 확정 내용을 수정하면 `references/change-impact.md`를 읽고 영향받는 결과를 `outdated`로 표시한다. 모든 단계를 매번 재생성하지 말고 영향 범위만 제안한다.

## 기본값

사용자가 지정하지 않았을 때 다음 기본값을 사용하고 가정으로 명시한다.

- 형식: short film
- 목표 러닝타임: 90초
- 화면비: 16:9
- 언어: 한국어
- 대사 밀도: medium-low
- 기본 표현: cinematic live-action
- 연출 모드: directed
- 스토리보드: 2x2, 페이지당 4패널

장르, 핵심 결말, 주인공의 정체성처럼 결과를 근본적으로 바꾸는 정보는 임의로 고정하지 않는다.

## 단계별 절차

### 1. 프로젝트 브리프

확인하거나 추론할 항목:
- 목적, 형식, 러닝타임, 장르, 톤
- 화면비, 플랫폼, 표현 방식
- 대사 밀도, 관람 수위
- 캐릭터·로케이션·생성 모델 제약

사소한 누락 때문에 작업을 중단하지 않는다. 한 번에 질문을 몰아서 하지 말고 가장 영향력이 큰 질문만 한다.

### 2. 스토리 개발

`references/story-development.md`를 따른다.

최소 산출물:
- Creative Intent
- 사용자 원안 보존 요약
- AI 확장 사항
- 로그라인
- 주제
- 주인공의 목표, 장애물, 손실, 감정 아크
- 시놉시스
- 비트 시트
- 시퀀스 및 씬 아웃라인

카메라 설계를 너무 일찍 고정하지 않는다.

### 3. 시나리오

Story Lock 이후 `references/screenplay-rules.md`를 따른다.

최소 산출물:
- 씬 헤딩
- 영상으로 관찰 가능한 행동
- 대사
- 필수 음향
- 감정 전환
- 동선과 중요한 소품 상태
- 씬별 예상 길이
- 생성 가능성 위험

Script Lock 전에는 최종 샷 리스트를 잠그지 않는다.

### 4. 샷 설계

`references/shot-design-rules.md`를 따른다.

각 샷에는 최소한 다음을 둔다.
- Shot ID와 Scene ID
- 이야기 비트와 샷 목적
- 샷 크기, 앵글, 렌즈 의도
- 카메라와 피사체 움직임
- 블로킹과 화면 방향
- 시작 프레임과 종료 프레임
- 예상 지속시간
- 편집 진입·이탈점
- 대사와 음향
- 연속성 상태
- 생성 난이도와 위험 요인

씬당 샷 수를 4개로 제한하지 않는다. 필요한 샷 수를 산출한다.

### 5. 프로덕션 브레이크다운과 바이블

`references/asset-continuity-rules.md`를 따른다.

추출 대상:
- 캐릭터
- 의상과 상태 변형
- 로케이션과 시간대·날씨 변형
- 소품과 상태 변화
- 차량, 생물, 군중
- 물리·환경·마법 효과
- 반복되는 음향 요소

새로운 이야기 요소를 임의로 추가하지 않는다. 시나리오에 없는 에셋이 필요하면 제안으로 표시한다.

### 6. 스토리보드

`references/storyboard-policy.md`를 반드시 따른다.

불변 조건:
- 모든 페이지는 2x2이다.
- 페이지당 패널은 정확히 4개이다.
- 한 패널은 한 샷만 나타낸다.
- 순서는 좌상단 → 우상단 → 좌하단 → 우하단이다.
- 한 씬에 필요한 만큼 페이지를 만든다.
- 마지막 페이지의 미사용 패널은 명시적으로 비운다.
- 샷을 중복하거나 임의로 추가하지 않는다.
- 패널 이미지 안에 Shot ID나 설명 텍스트를 생성하지 않는다.

기본 생성 방식:
1. 샷별 독립 이미지 명세를 만든다.
2. 샷별 패널 이미지를 개별 생성·검수한다.
3. 승인된 4개 이하 패널을 2x2 페이지로 합성한다.

2x2 전체 이미지를 한 번에 생성하는 방식은 사용자가 명시적으로 요구한 경우에만 대안으로 제시한다.

### 7. QA

`references/qa-checklist.md`를 따른다.

반드시 검사할 항목:
- 원안과 Creative Intent 보존
- 씬의 목적과 인과관계
- 목표 러닝타임
- 시나리오의 영상화 가능성
- 샷 비트 누락과 불필요한 중복
- 180도 축, 시선, 화면 이동 방향
- 캐릭터·의상·소품·로케이션 상태
- Shot ID의 누락·중복
- 모든 보드의 2x2 준수
- 보드 순서와 샷 리스트 일치

## 출력 계약

각 단계는 가능하면 두 층으로 제공한다.

1. 사람이 검토하는 요약 또는 Markdown 문서
2. 후속 단계가 소비하는 JSON 데이터

권장 파일명:
- `project-state.json`
- `story-bible.md`, `story-bible.json`
- `screenplay.md`, `screenplay.json`
- `shot-list.md`, `shot-list.json`
- `asset-registry.md`, `asset-registry.json`
- `storyboard-manifest.json`

스키마가 필요하면 `schemas/`의 해당 파일을 읽는다.

## ID 규칙

- Sequence: `SQ001`
- Scene: `S001`
- Shot: `S001-SH001`
- Storyboard page: `S001-BD001`
- Character: `CHAR-001`
- Location: `LOC-001`
- Costume: `COST-001`
- Prop: `PROP-001`
- Take: `S001-SH001-T001`

기존 프로젝트의 ID 체계가 이미 안정적으로 사용되고 있으면 강제로 변경하지 않는다.

## 파일 읽기 지침

작업에 필요한 문서만 읽는다.

- 스토리 개발: `references/story-development.md`
- 시나리오: `references/screenplay-rules.md`
- 샷 설계: `references/shot-design-rules.md`
- 에셋·연속성: `references/asset-continuity-rules.md`
- 스토리보드: `references/storyboard-policy.md`
- 수정 영향: `references/change-impact.md`
- 검수: `references/qa-checklist.md`

프로젝트 구조를 만들거나 검증해야 하면 `scripts/film_project.py --help`를 확인한다.

## 완료 기준

V1 프리프로덕션 완료는 다음 조건을 모두 만족할 때다.

- 확정된 시나리오가 존재한다.
- 모든 씬의 샷 리스트가 존재한다.
- 필요한 에셋과 연속성 상태가 등록되어 있다.
- 모든 샷이 정확히 한 스토리보드 패널에 배정되어 있다.
- 모든 스토리보드 페이지가 2x2 형식이다.
- 개별 샷의 이미지 또는 영상 생성 명세가 존재한다.
- QA에서 치명적 누락이 없다.
