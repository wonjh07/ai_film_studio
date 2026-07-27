# AI Film Studio Skill v0.1.0

러프한 아이디어 또는 기존 시나리오를 AI 영화 프리프로덕션 산출물로 발전시키는 OpenAI Agent Skill입니다.

## V0.1 범위

- 스토리 개발
- 시나리오
- 샷 설계
- 프로덕션 브레이크다운
- 캐릭터·로케이션·의상·소품 연속성
- 고정 2x2 스토리보드 계획
- 개별 샷 제작 명세
- QA와 변경 영향 분석

최종 영상 생성과 편집은 후속 버전 범위입니다.

## 설치

### ChatGPT Skills

이 폴더를 ZIP으로 묶은 파일을 Skills의 `Create → Upload from your computer`에서 업로드합니다.

### Codex 저장소 범위

저장소 루트에서 다음 위치에 폴더를 둡니다.

```text
.agents/skills/ai-film-studio/
```

## 빠른 테스트

```bash
python scripts/film_project.py init \
  --title "한여름의 눈사람" \
  --output ./demo

python scripts/film_project.py build-storyboard \
  --shot-list examples/sample-short-film/shot-list.json \
  --output ./demo/storyboard-manifest.json

python scripts/film_project.py validate \
  --shot-list examples/sample-short-film/shot-list.json \
  --storyboard examples/sample-short-film/storyboard-manifest.json
```

## 디렉터리

```text
SKILL.md                    핵심 실행 지침
agents/openai.yaml          ChatGPT/Codex UI 메타데이터
references/                 단계별 전문 규칙
schemas/                    JSON Schema
scripts/                    ID·보드 페이지·검증 도구
templates/                  사람이 작성·검토하는 문서 템플릿
examples/                   회귀 테스트용 최소 샘플
```

## 개선 원칙

사용 중 발견한 문제는 다음 순서로 기록합니다.

1. 재현 프롬프트와 입력 상태
2. 기대 결과
3. 실제 결과
4. 원인이 된 단계 또는 규칙
5. 수정한 파일
6. 기존 샘플에서 회귀 여부

변경 기록은 `CHANGELOG.md`에 남깁니다.
