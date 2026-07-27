---
name: ai-film-studio
description: AI 영화 프리프로덕션을 최소 산출물과 세 번의 승인 게이트로 고정 2x2 스토리보드 완성까지 설계한다. 러프 아이디어나 기존 시나리오를 타임코드 시나리오, 샷 리스트, 통합 에셋·연속성 바이블과 2x2 스토리보드로 발전시킬 때 사용한다. 기본 파이프라인은 STORYBOARD_LOCKED에서 종료한다. 개별 패널 이미지 분리·정밀화·업스케일, 최종 샷 렌더링, 애니매틱, 영상 생성·편집은 별도 명시 요청이 있을 때만 수행한다.
---

# AI Film Studio

아이디어를 제작 가능한 고정 2x2 스토리보드까지 발전시킨다. 사용자에게는 간결한 하나의 흐름으로 보이게 하고, 내부 산출물은 필요한 최소한만 유지한다.

## 결과 범위

기본 결과:

- 프로젝트 상태와 Creative Intent
- 타임코드 시나리오
- 샷 리스트
- 통합 에셋·연속성 바이블과 필요한 참조 이미지
- 고정 2x2 스토리보드 매니페스트와 보드 이미지
- 두 번의 결정론적 검증

기본 제외:

- 개별 패널 이미지 생성·분리·재생성
- 개별 이미지 정밀화·업스케일
- 최종 샷 이미지와 애니매틱
- 영상·음성·음악 생성과 본편 편집

제외 범위는 사용자가 별도 요청에서 명시한 경우에만 독립 작업으로 수행한다. 스토리보드 승인은 후속 이미지 제작의 자동 승인이 아니다.

## 작업 모드

다음 중 하나로 시작한다.

1. `FULL_PIPELINE`: 아이디어부터 스토리보드까지 진행
2. `PARTIAL_STAGE`: 기존 자료를 받아 필요한 단계만 수행
3. `REVISION`: 승인된 내용의 일부 수정
4. `QA_ONLY`: 결과를 변경하지 않고 검사

기존 자료와 승인된 단계를 반복하지 않는다.

## 최소 문서 원칙

한 정보에는 하나의 원본만 둔다.

- `project-state.json`: 브리프, 현재 상태, 승인, 가정, 미해결 항목의 원본
- `screenplay.md`: 사람이 검토하는 타임코드 시나리오의 원본
- `shot-list.json`: 샷과 지속시간의 원본
- `asset-registry.json`: 캐릭터·의상·로케이션·소품·효과와 연속성의 원본
- `storyboard-manifest.json`: 보드 배치, 이미지 경로와 승인의 원본

JSON 원본을 새로 만들거나 구조를 수정할 때 해당 스키마를 읽는다.

- Project state: `references/schemas/project-state.schema.json`
- Shot list: `references/schemas/shot-list.schema.json`
- Asset registry: `references/schemas/asset-registry.schema.json`
- Storyboard manifest: `references/schemas/storyboard-manifest.schema.json`

기본적으로 같은 내용을 Markdown과 JSON 양쪽에 수작업으로 만들지 않는다. 사람이 읽을 보기가 추가로 필요하면 원본에서 생성하고, 그 보기를 별도 상태 원본으로 관리하지 않는다.

다음 문서는 기본 산출물로 만들지 않는다.

- 별도 Story Bible
- `screenplay.json`
- `shot-list.md`
- `asset-registry.md`
- 개별 character, location, brand sheet
- 별도 storyboard plan
- 일반적인 단계 Lock을 기록하는 decision log
- 프롬프트 로그와 workflow retrospective

사용자가 재현 기록이나 회고를 요청한 경우에만 관련 로그를 만든다. Decision Log는 정상적인 승인 전이가 아니라 예외, 정책 변경, 기존 결정의 대체가 있을 때만 사용한다.

## 운영 원칙

- 사용자 원안과 AI 확장을 구분한다.
- 사소한 누락은 가정으로 기록하고 진행한다.
- 결과의 핵심을 바꾸는 미지정 사항만 질문한다.
- 확정된 결과를 후속 단계가 임의로 변경하지 않는다.
- 문제를 발견해도 생성 결과를 자동 수정·재생성·교체하지 않는다.
- 현재 결과, 실제 영향과 선택지를 보고하고 사용자의 명시적 승인을 기다린다.
- 프로젝트 검증은 자동으로 실행하고, 통과 자체를 별도 승인 단계로 만들지 않는다.
- 샘플 프로젝트 회귀 테스트와 스킬 구조 검사는 스킬 개발 시에만 수행한다.
- ID와 2x2 페이지 분할은 `scripts/film_project.py`를 사용한다.

## 상태와 승인 게이트

상태 순서:

`IDEA → CONCEPT_DRAFT → CONCEPT_LOCKED → PLAN_DRAFT → PLAN_LOCKED → STORYBOARD_DRAFT → STORYBOARD_LOCKED`

사용자 승인 게이트는 세 번만 둔다.

1. `CONCEPT_LOCKED`: 브리프, Creative Intent와 타임코드 시나리오 승인
2. `PLAN_LOCKED`: 샷 리스트, 통합 에셋 바이블과 참조 이미지 승인
3. `STORYBOARD_LOCKED`: 모든 2x2 보드 승인

기존 프로젝트가 이전 상태 이름을 사용하면 기능상 문제가 없는 한 이름 변경만을 위해 마이그레이션하지 않는다.

승인된 내용을 수정할 때만 `references/change-impact.md`를 읽고 영향받는 결과를 `outdated`로 표시한다.

## 기본값

사용자가 지정하지 않은 비핵심 항목은 가정으로 기록한다.

- 형식: short film
- 러닝타임: 90초
- 화면비: 16:9
- 언어: 한국어
- 대사 밀도: medium-low
- 표현: cinematic live-action
- 연출 모드: directed
- 스토리보드: 2x2, 페이지당 4패널

장르, 결말, 주인공 정체성처럼 결과를 근본적으로 바꾸는 정보는 임의로 잠그지 않는다.

## 제작 절차

### 1. Concept Package

브리프, Story와 Screenplay를 하나의 사용자 검토 묶음으로 진행한다.

1. 목적, 형식, 러닝타임, 톤, 화면비와 제작 제약을 `project-state.json`에 기록한다.
2. `references/story-development.md`에 따라 Creative Intent, 원안 보존 요약, 로그라인, 시놉시스와 비트를 정한다.
3. `references/screenplay-rules.md`에 따라 관찰 가능한 행동, 타임코드, 대사·음향과 중요한 상태를 `screenplay.md`에 작성한다.
4. 전체 묶음을 한 번 검토받아 `CONCEPT_LOCKED`로 전환한다.

40초 안팎의 단일 씬 광고에서는 별도 Story Bible이나 Treatment 문서를 만들지 않는다. 복잡한 장편·다중 시퀀스 프로젝트에서만 필요성을 설명하고 추가한다.

### 2. Production Plan

샷 설계와 에셋 설계를 한 묶음으로 진행한다.

1. `references/shot-design-rules.md`에 따라 `shot-list.json`을 만든다.
2. `references/asset-continuity-rules.md`에 따라 실제 등장 요소와 상태만 `asset-registry.json`에 등록한다.
3. 스토리보드 연속성에 필요한 제품, 캐릭터와 로케이션 참조만 생성한다.
4. 샷과 에셋 묶음을 한 번 검토받아 `PLAN_LOCKED`로 전환한다.

별도 캐릭터·로케이션·브랜드 시트는 사용자가 요구하거나 복잡도가 통합 레지스트리의 가독성을 해칠 때만 만든다.

### 3. Pre-generation Validation

보드 생성 직전에 한 번 실행한다.

- 모든 Shot ID가 유효하고 고유한가
- 샷 지속시간 합이 목표 러닝타임과 맞는가
- 필요한 참조 이미지가 존재하는가
- 모든 샷이 정확히 한 2x2 패널에 순서대로 배정됐는가
- 마지막 페이지의 미사용 패널이 `EMPTY`인가

`scripts/film_project.py validate`에 shot list, storyboard manifest, project state와 asset registry를 전달한다. 통과 결과는 내부 기록으로 끝내고 사용자에게 별도 승인을 요구하지 않는다.

### 4. Storyboard

`references/storyboard-policy.md`를 따른다.

1. `shot-list.json`에서 `storyboard-manifest.json`을 생성한다.
2. 참조 에셋을 연결한다.
3. 개별 패널이나 앵커를 만들지 않고 2x2 전체 페이지를 먼저 생성한다.
4. 페이지 단위로 이야기 순서, 구도, 연속성과 빈 패널을 검토한다.
5. 현재 결과와 관찰 사항을 사용자에게 제시한다.
6. 사용자가 승인한 보드만 `APPROVED`로 기록한다.

사용자 승인 없이 보드를 수정하거나 다시 생성하지 않는다.

### 5. Final Lock Validation

보드 승인 후 한 번 실행한다.

- 모든 보드 이미지가 존재하는가
- 모든 샷이 누락·중복 없이 순서대로 배정됐는가
- 실제 샷 패널과 페이지가 `APPROVED`인가
- 빈 패널이 유지됐는가
- 프로젝트 상태가 `STORYBOARD_LOCKED`인가

`scripts/film_project.py validate`에 storyboard manifest와 project state를 전달하고 `--require-approved`를 사용한다. 통과하면 결과와 미해결 항목을 보고하고 종료한다.

## 스토리보드 불변 조건

- 모든 페이지는 2x2이다.
- 페이지당 패널은 정확히 4개이다.
- 한 패널은 한 샷만 나타낸다.
- 순서는 좌상단 → 우상단 → 좌하단 → 우하단이다.
- 필요한 만큼 페이지를 만든다.
- 마지막 페이지의 미사용 패널은 비운다.
- 샷을 중복하거나 임의로 추가하지 않는다.
- 패널 이미지 안에 Shot ID나 설명 텍스트를 넣지 않는다.

## 프롬프트 기록

프롬프트 로그는 기본 산출물이 아니다. 사용자가 재현성을 요청한 경우에만 다음 형태로 최소 기록한다.

- 모든 보드에 공통인 제약 한 번
- 각 보드의 패널별 차이
- 참조 이미지와 출력 경로
- 생성 버전과 승인 상태

공통 제약을 보드마다 반복 복사하지 않는다.

## ID 규칙

- Sequence: `SQ001`
- Scene: `S001`
- Shot: `S001-SH001`
- Storyboard page: `S001-BD001`
- Character: `CHAR-001`
- Location: `LOC-001`
- Costume: `COST-001`
- Prop: `PROP-001`

기존 프로젝트의 안정된 ID 체계는 강제로 변경하지 않는다.

## 파일 읽기 지침

현재 단계에 필요한 참조만 읽는다.

- Story: `references/story-development.md`
- Screenplay: `references/screenplay-rules.md`
- Shot design: `references/shot-design-rules.md`
- Asset continuity: `references/asset-continuity-rules.md`
- Storyboard: `references/storyboard-policy.md`
- Revision: `references/change-impact.md`
- Validation: `references/qa-checklist.md`
- Project state schema: `references/schemas/project-state.schema.json`
- Shot list schema: `references/schemas/shot-list.schema.json`
- Asset registry schema: `references/schemas/asset-registry.schema.json`
- Storyboard schema: `references/schemas/storyboard-manifest.schema.json`

## 완료 기준

- Concept Package가 승인됐다.
- Production Plan이 승인됐다.
- 모든 샷이 정확히 한 2x2 패널에 배정됐다.
- 모든 보드가 사용자 승인을 받았다.
- 최종 검증이 통과했다.
- 상태가 `STORYBOARD_LOCKED`다.

완료하면 기본 파이프라인을 종료한다. 개별 이미지, 업스케일, 애니매틱 또는 영상 제작으로 자동 진행하지 않는다.
