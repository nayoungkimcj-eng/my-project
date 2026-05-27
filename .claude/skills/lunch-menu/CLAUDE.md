# CLAUDE.md — lunch-menu 스킬 가이드

이 디렉토리는 SOP 기반 점심 메뉴 추천 스킬입니다.
Claude Code가 이 폴더에서 작업할 때 참조합니다.

---

## 스킬 개요

| 항목 | 내용 |
|------|------|
| 스킬 이름 | `lunch-menu` |
| 호출 방법 | `/lunch-menu` 또는 "점심", "뭐 먹을까" 등 자연어 |
| 핵심 원칙 | SOP 5단계를 순서대로 빠짐없이 실행 |
| 허용 도구 | `Read`, `Write` |

---

## 파일 구조

```
lunch-menu/
├── CLAUDE.md          ← 현재 문서 (개발·유지보수 가이드)
├── SKILL.md           ← 스킬 본체 (SOP 절차 전체)
├── PROGRESS.md        ← 개발 이력 및 향후 개선 아이디어
└── data/
    └── recent-meals.md   ← 최근 메뉴 기록 (스킬이 자동 관리)
```

### 각 파일의 역할

- **SKILL.md** — Claude가 실행 시 참조하는 핵심 지침. 수정 시 SOP 단계 순서와 파일 경로를 반드시 유지합니다.
- **data/recent-meals.md** — 중복 추천 방지용 기록 파일. Claude가 STEP 2에서 읽고 STEP 5에서 씁니다. 직접 편집하지 않습니다.
- **PROGRESS.md** — 기능 추가·변경 이력 관리. 스킬을 수정할 때 함께 업데이트합니다.

---

## SOP 5단계 요약

```
STEP 1: 정보 수집   → 인원 수, 예산, 날짜/계절 자동 감지
STEP 2: 조건 분석   → recent-meals.md 읽기, 계절·예산 필터
STEP 3: 후보 선정   → 조건 통과 메뉴 3개 선정 + 이유 준비
STEP 4: 결과 제시   → 표 형식으로 출력, 선택 요청
STEP 5: 선택 기록   → recent-meals.md에 날짜+메뉴 기록
```

---

## 데이터 파일 경로

```
C:\Users\김나영\Desktop\workspace\.claude\skills\lunch-menu\data\recent-meals.md
```

- STEP 2(읽기)와 STEP 5(쓰기) 모두 이 경로를 사용합니다.
- 경로가 변경될 경우 `SKILL.md` 내 두 곳(STEP 2, STEP 5)을 동시에 수정합니다.

---

## 스킬 수정 시 주의사항

1. **SOP 단계 순서를 바꾸지 않습니다.** 단계 간 의존성이 있습니다 (STEP 2가 읽은 데이터를 STEP 3이 사용).
2. **데이터 파일 경로는 절대 경로**로 유지합니다. 상대 경로 사용 시 호출 위치에 따라 오작동합니다.
3. **allowed-tools를 확장할 때** `SKILL.md` 프론트매터의 `allowed-tools` 배열에 추가합니다.
4. **기능 추가 후** `PROGRESS.md`의 향후 개선 아이디어에서 해당 항목을 체크 완료로 표시합니다.

---

## 빠른 수정 가이드

| 수정 목적 | 수정할 파일 | 수정 위치 |
|----------|-----------|---------|
| 계절별 메뉴 목록 변경 | `SKILL.md` | STEP 2 › 계절 적합 메뉴 유형 표 |
| 예산 구간 조정 | `SKILL.md` | STEP 2 › 예산 기준 표 / STEP 1 설명 |
| 중복 방지 기간 변경 (현재 7일) | `SKILL.md` | STEP 2, STEP 3 관련 문장 |
| 기록 보관 기간 변경 (현재 30일) | `SKILL.md` | STEP 5 › 정리 규칙 |
| 출력 표 형식 변경 | `SKILL.md` | STEP 4 › 결과 제시 |
