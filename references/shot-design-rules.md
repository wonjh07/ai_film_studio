# Shot Design Rules

## 샷 설계 목적

샷은 예쁜 이미지를 만들기 위한 단위가 아니라 이야기 비트, 공간 이해, 감정, 편집 가능성을 전달하는 촬영 단위다.

## 필수 필드

- `shot_id`
- `scene_id`
- `story_beat`
- `purpose`
- `shot_size`
- `camera_angle`
- `lens_intent`
- `camera_movement`
- `subject_action`
- `blocking_start`, `blocking_end`
- `screen_direction`
- `duration_seconds`
- `start_frame`, `end_frame`
- `transition_in`, `transition_out`
- `dialogue`, `sound`
- `continuity`
- `generation_difficulty`, `risk_factors`

## 커버리지

필요에 따라 다음을 포함한다.

- 공간 설정 샷
- 마스터 또는 관계 샷
- 핵심 행동 샷
- 반응 샷
- 오버숄더 또는 관점 샷
- 인서트와 디테일
- 씬 종료 비트
- 편집 안전용 대체 샷

무조건 모든 종류를 넣지 않는다. 각 샷의 목적을 설명할 수 없는 경우 삭제 후보로 둔다.

## 연속성

- 180도 축
- 시선 방향
- 화면 입장·퇴장 방향
- 액션 매치
- 소품을 든 손
- 의상, 상처, 젖음, 오염 상태
- 조명 방향과 시간대
- 로케이션 랜드마크

## 생성 난이도

- LOW: 한 인물, 단순 동작, 고정 또는 단순 카메라
- MEDIUM: 두 인물, 제한된 상호작용, 단일 카메라 이동
- HIGH: 정밀한 손 동작, 복수 인물 접촉, 빠른 액션, 복잡한 효과

HIGH 샷은 핵심 의도를 보존하면서 분할안 또는 대체 구도를 제안한다.

## 연출 모드

- `conservative`: 시나리오 충실도와 생성 안정성 우선
- `directed`: 반응 샷, 인서트, 시각적 전환을 적극적으로 제안

기본은 `directed`다. 실험적 비선형 연출은 사용자가 요청한 경우에만 사용한다.
