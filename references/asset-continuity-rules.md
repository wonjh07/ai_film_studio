# Asset and Continuity Rules

## 에셋 종류

- Character
- Costume
- Location
- Prop
- Vehicle
- Creature
- Crowd
- Effect
- Recurring sound motif

## 캐릭터 바이블

최소 필드:
- 역할과 나이 인상
- 키, 체형, 비율
- 얼굴 구조와 고유 특징
- 헤어, 피부 또는 표면 재질
- 기본 의상과 액세서리
- identity anchors
- prohibited drift
- 표정 범위
- 주요 포즈와 크기 비교

## 로케이션 바이블

최소 필드:
- 공간 목적
- 평면 구조
- 입구, 출구, 창문
- 고정 랜드마크와 주요 가구
- 재질과 색상
- 조명 방향
- 시간대·날씨 변형
- 카메라 접근 방향
- 인물 이동 경로

## 상태 추적

에셋의 외형과 상태를 분리한다.

예:
- `PROP-003`의 외형은 동일하지만 상태는 `intact → cracked → broken`
- `COST-002`는 동일 의상이지만 `dry → wet` 상태가 존재

각 씬과 샷은 필요한 상태 ID를 참조한다.

## 브레이크다운 규칙

- 시나리오와 샷 리스트에 실제 등장하는 요소를 우선 등록한다.
- 배경 장식은 일관성이나 서사에 중요할 때만 고정 에셋으로 등록한다.
- 새 에셋을 생성해야 하는 연출 제안은 원본과 구분한다.
- 같은 대상을 이름만 달리해 중복 등록하지 않는다.
