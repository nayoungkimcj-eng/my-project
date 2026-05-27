# CLAUDE.md — Workspace 가이드

이 파일은 Claude Code가 이 workspace에서 작업할 때 참조하는 프로젝트 지침입니다.

---

## Workspace 구조

```
workspace/
├── 00-inbox/          ← 미처리 수집 항목
├── 00-system/         ← 시스템 설정, 템플릿
├── 10-projects/       ← 진행 중인 프로젝트
├── 20-operations/     ← 운영·업무 관련
├── 30-knowledge/      ← 지식 베이스, 참고 자료
├── 40-personal/       ← 개인 기록 (일기, 일정 등)
│   ├── 41-daily/      ← 일별 노트
│   └── 47-apple daily dairy/  ← Apple 일기 연동
├── 50-resources/      ← 외부 자료, 링크
└── 90-archive/        ← 완료·보관 항목
```

---

## 커스텀 스킬

| 스킬 이름 | 호출 방법 | 설명 |
|----------|----------|------|
| `dairy` | `/dairy` 또는 "일기" 언급 | 일기 내용 정리·저장 |
| `transcript-organizer` | `/transcript-organizer` | 녹음 텍스트 자동 분석·구조화 |
| `lunch-menu` | `/lunch-menu` 또는 "점심 추천" | SOP 5단계 기반 점심 메뉴 추천 |

스킬 파일 위치: `.claude/skills/<skill-name>/SKILL.md`

---

## 작업 원칙

- 파일 생성 시 위 폴더 구조 기준에 맞는 위치에 저장합니다.
- 일기·개인 기록은 `40-personal/` 하위에 저장합니다.
- 프로젝트 관련 산출물은 `10-projects/` 하위에 저장합니다.
- 새 스킬 추가 시 이 문서의 스킬 표를 업데이트합니다.

---

## 언어·형식

- 한국어를 기본 언어로 사용합니다.
- 날짜 형식: `YYYY-MM-DD`
- 마크다운을 기본 문서 형식으로 사용합니다.
