# Workflow

## 사용자 모드

- Full pipeline: 아이디어부터 단계적으로 진행
- Partial stage: 기존 결과를 받아 한 단계만 수행
- Revision: 특정 결과를 수정하고 영향 범위를 계산
- QA only: 원본을 변경하지 않고 검사

## 상태 전이

| 현재 상태 | 다음 상태 | 필수 조건 |
|---|---|---|
| IDEA | STORY_DRAFT | 프로젝트 브리프와 핵심 아이디어 |
| STORY_DRAFT | STORY_LOCKED | Creative Intent, 시놉시스, 비트, 씬 아웃라인 승인 |
| STORY_LOCKED | SCREENPLAY_DRAFT | 스토리 버전 고정 |
| SCREENPLAY_DRAFT | SCRIPT_LOCKED | 시나리오 승인 |
| SCRIPT_LOCKED | SHOT_LIST_DRAFT | 씬별 비트 분석 |
| SHOT_LIST_DRAFT | SHOT_LIST_LOCKED | 커버리지·연속성·생성 가능성 검수 |
| SHOT_LIST_LOCKED | ASSET_BIBLE_DRAFT | 샷 및 시나리오 브레이크다운 |
| ASSET_BIBLE_DRAFT | ASSET_LOCKED | 에셋 외형과 상태 승인 |
| ASSET_LOCKED | STORYBOARD_DRAFT | 모든 샷의 참조와 명세 확보 |
| STORYBOARD_DRAFT | STORYBOARD_LOCKED | 2x2 보드 검수 완료 |
| STORYBOARD_LOCKED | ANIMATIC_READY | 샷 길이, 임시 음향, 타임라인 확보 |

## 사용자 질문 원칙

- 이미 제공된 정보를 다시 묻지 않는다.
- 한 번에 가장 영향력이 큰 질문 하나를 우선한다.
- 러닝타임과 핵심 결말처럼 구조를 바꾸는 사항은 질문 우선순위가 높다.
- 사소한 미지정 정보는 가정으로 기록하고 진행한다.
- 사용자가 빠른 진행을 원하면 기본값으로 초안을 만든 후 수정 가능 지점을 표시한다.

## 단계별 인계

각 단계는 다음을 후속 단계에 전달한다.

- 입력 문서 버전
- 확정된 결정
- 가정
- 미해결 항목
- 생성된 IDs
- 후속 단계에 대한 제약
- 수정 시 영향받는 산출물
