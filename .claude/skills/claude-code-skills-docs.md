# Claude Code Skills 공식 문서

> 출처: [code.claude.com/docs/en/skills](https://code.claude.com/docs/en/skills) | [docs.anthropic.com/en/docs/agents-and-tools/agent-skills/overview](https://docs.anthropic.com/en/docs/agents-and-tools/agent-skills/overview)
> 최종 업데이트: 2026-05-25

---

## 목차

1. [개요](#1-개요)
2. [번들 스킬 (내장 스킬)](#2-번들-스킬-내장-스킬)
3. [첫 스킬 만들기](#3-첫-스킬-만들기)
4. [스킬 저장 위치](#4-스킬-저장-위치)
5. [스킬 구성 (프론트매터)](#5-스킬-구성-프론트매터)
6. [고급 패턴](#6-고급-패턴)
7. [스킬 공유](#7-스킬-공유)
8. [Agent Skills (API)](#8-agent-skills-api)
9. [문제 해결](#9-문제-해결)
10. [관련 리소스](#10-관련-리소스)

---

## 1. 개요

스킬(Skills)은 Claude가 할 수 있는 것을 확장합니다. `SKILL.md` 파일에 지침을 작성하면 Claude가 이를 도구로 추가합니다. Claude는 관련이 있을 때 스킬을 자동으로 사용하거나, `/스킬이름`으로 직접 호출할 수 있습니다.

**스킬을 만들어야 하는 경우:**
- 동일한 지침, 체크리스트, 또는 다단계 절차를 반복해서 붙여넣고 있을 때
- `CLAUDE.md`의 한 섹션이 사실(fact)보다는 절차(procedure)로 성장했을 때

CLAUDE.md 내용과 달리, 스킬의 본문은 사용될 때만 로드되므로 긴 참조 자료도 필요할 때까지 컨텍스트를 거의 소비하지 않습니다.

> **참고:** 커스텀 커맨드(custom commands)는 스킬로 통합되었습니다. `.claude/commands/deploy.md`와 `.claude/skills/deploy/SKILL.md`는 모두 `/deploy`를 만들고 동일하게 작동합니다. 기존 `.claude/commands/` 파일은 계속 작동합니다. 스킬은 지원 파일 디렉터리, 호출 제어 프론트매터, 자동 로드 기능 등 추가 기능을 지원합니다.

Claude Code 스킬은 여러 AI 도구에서 작동하는 [Agent Skills](https://agentskills.io) 오픈 스탠더드를 따릅니다.

---

## 2. 번들 스킬 (내장 스킬)

Claude Code에는 모든 세션에서 사용할 수 있는 번들 스킬 세트가 포함되어 있습니다. 대부분의 내장 커맨드와 달리, 번들 스킬은 프롬프트 기반으로 Claude에게 상세한 지침을 제공하고 도구를 사용하여 작업을 조율합니다.

주요 번들 스킬:

| 스킬 | 설명 |
|------|------|
| `/code-review` | 코드 리뷰 수행 |
| `/debug` | 디버깅 지원 |
| `/batch` | 대규모 변경을 독립 단위로 분해하여 병렬 실행 |
| `/loop` | 세션 내에서 프롬프트를 반복 실행 |
| `/claude-api` | Claude API 빌드, 디버깅, 최적화 지원 |

### 앱 실행 및 검증 스킬

세 가지 번들 스킬이 함께 작동하여 앱을 실행하고 실제 앱에서 변경사항을 확인합니다:

| 스킬 | 목적 |
|------|------|
| `/run` | 변경사항이 작동하는지 확인하기 위해 앱을 실행 |
| `/verify` | 테스트나 타입 체크 없이 코드 변경이 의도한 대로 작동하는지 확인 |
| `/run-skill-generator` | `/run`과 `/verify`에 프로젝트 빌드 및 실행 방법을 가르침 |

> 세 스킬 모두 Claude Code v2.1.145 이상이 필요합니다.

---

## 3. 첫 스킬 만들기

git 저장소의 미커밋 변경사항을 요약하고 위험 요소를 표시하는 스킬 예시입니다.

### 1단계: 스킬 디렉터리 생성

```bash
mkdir -p ~/.claude/skills/summarize-changes
```

개인 스킬은 모든 프로젝트에서 사용 가능합니다.

### 2단계: SKILL.md 작성

모든 스킬에는 두 부분이 필요합니다:
- `---` 마커 사이의 YAML 프론트매터: Claude에게 스킬 사용 시기 안내
- 마크다운 내용: Claude가 스킬 실행 시 따르는 지침

`~/.claude/skills/summarize-changes/SKILL.md`에 저장:

```yaml
---
description: 미커밋 변경사항을 요약하고 위험 요소를 표시합니다. 사용자가 변경사항을 묻거나, 커밋 메시지를 원하거나, diff 리뷰를 요청할 때 사용합니다.
---

## 현재 변경사항

!`git diff HEAD`

## 지침

위의 변경사항을 2~3개의 불릿 포인트로 요약한 후, 누락된 에러 처리, 하드코딩된 값, 업데이트가 필요한 테스트 등 발견한 위험 요소를 나열하세요. diff가 비어있으면 미커밋 변경사항이 없다고 말하세요.
```

`` !`git diff HEAD` `` 줄은 **동적 컨텍스트 주입**을 사용합니다: Claude Code가 명령을 실행하고 그 출력으로 해당 줄을 대체하여, 현재 diff가 인라인으로 포함된 지침이 Claude에게 전달됩니다.

### 3단계: 스킬 테스트

git 프로젝트에서 `claude`를 실행합니다. 두 가지 방법으로 테스트:

**Claude가 자동으로 호출하도록** (설명과 일치하는 요청):
```
What did I change?
```

**직접 호출:**
```
/summarize-changes
```

---

## 4. 스킬 저장 위치

스킬을 저장하는 위치에 따라 사용 가능한 범위가 결정됩니다:

| 위치 | 경로 | 적용 범위 |
|------|------|-----------|
| Enterprise | 관리 설정 참조 | 조직의 모든 사용자 |
| 개인 | `~/.claude/skills/<skill-name>/SKILL.md` | 내 모든 프로젝트 |
| 프로젝트 | `.claude/skills/<skill-name>/SKILL.md` | 이 프로젝트만 |
| 플러그인 | `<plugin>/skills/<skill-name>/SKILL.md` | 플러그인이 활성화된 곳 |

동일한 이름의 스킬이 여러 레벨에 있으면, Enterprise > 개인 > 프로젝트 순으로 우선합니다.

### 스킬 디렉터리 구조

```
my-skill/
├── SKILL.md           # 주요 지침 (필수)
├── template.md        # Claude가 채울 템플릿
├── examples/
│   └── sample.md      # 예상 형식을 보여주는 예시
└── scripts/
    └── validate.sh    # Claude가 실행할 수 있는 스크립트
```

### 실시간 변경 감지

Claude Code는 스킬 디렉터리의 파일 변경을 감시합니다. 스킬을 추가, 편집, 삭제하면 현재 세션을 재시작하지 않아도 적용됩니다.

### 부모/중첩 디렉터리에서의 자동 탐색

프로젝트 스킬은 시작 디렉터리와 저장소 루트까지의 모든 부모 디렉터리에서 로드됩니다. 모노레포에서 패키지별 스킬을 지원하기 위해 작업 중인 파일의 하위 디렉터리에서도 스킬을 탐색합니다.

---

## 5. 스킬 구성 (프론트매터)

### 프론트매터 전체 레퍼런스

```yaml
---
name: my-skill
description: 이 스킬이 하는 일
disable-model-invocation: true
allowed-tools: Read Grep
---

스킬 지침 내용...
```

| 필드 | 필수 여부 | 설명 |
|------|-----------|------|
| `name` | 아니오 | 스킬 표시 이름. 생략 시 디렉터리 이름 사용. 소문자, 숫자, 하이픈만 허용 (최대 64자) |
| `description` | 권장 | 스킬 설명 및 사용 시기. Claude가 자동으로 로드할지 결정하는 데 사용. 설명과 `when_to_use` 조합은 1,536자로 제한 |
| `when_to_use` | 아니오 | Claude가 스킬을 호출해야 하는 추가 컨텍스트 (트리거 구문, 요청 예시 등) |
| `argument-hint` | 아니오 | 자동 완성 시 표시되는 인수 힌트. 예: `[issue-number]` |
| `arguments` | 아니오 | `$name` 대체를 위한 명명된 위치 인수 |
| `disable-model-invocation` | 아니오 | `true`로 설정하면 Claude가 자동으로 스킬을 로드하지 않음. 수동 호출만 허용 |
| `user-invocable` | 아니오 | `false`로 설정하면 `/` 메뉴에서 숨김. 기본값: `true` |
| `allowed-tools` | 아니오 | 스킬 활성화 시 승인 없이 사용할 수 있는 도구 목록 |
| `model` | 아니오 | 스킬 활성화 시 사용할 모델 |
| `effort` | 아니오 | 스킬 활성화 시 사용할 노력 수준: `low`, `medium`, `high`, `xhigh`, `max` |
| `context` | 아니오 | `fork`로 설정하면 포크된 서브에이전트 컨텍스트에서 실행 |
| `agent` | 아니오 | `context: fork` 설정 시 사용할 서브에이전트 유형 |
| `hooks` | 아니오 | 스킬 생명주기에 범위가 지정된 훅 |
| `paths` | 아니오 | 스킬 활성화를 제한하는 글로브 패턴 |
| `shell` | 아니오 | 스킬 내 인라인 쉘 명령에 사용할 셸: `bash` (기본) 또는 `powershell` |

### 문자열 대체 (String Substitutions)

| 변수 | 설명 |
|------|------|
| `$ARGUMENTS` | 스킬 호출 시 전달된 모든 인수 |
| `$ARGUMENTS[N]` | 0 기반 인덱스로 특정 인수 접근 |
| `$N` | `$ARGUMENTS[N]`의 단축형 |
| `$name` | `arguments` 프론트매터에 선언된 명명된 인수 |
| `${CLAUDE_SESSION_ID}` | 현재 세션 ID |
| `${CLAUDE_EFFORT}` | 현재 노력 수준 |
| `${CLAUDE_SKILL_DIR}` | 스킬의 `SKILL.md` 파일이 있는 디렉터리 |

### 호출 제어

| 프론트매터 | 사용자 호출 가능 | Claude 호출 가능 | 컨텍스트 로드 시점 |
|-----------|----------------|----------------|------------------|
| (기본값) | 가능 | 가능 | 설명은 항상, 전체 내용은 호출 시 |
| `disable-model-invocation: true` | 가능 | 불가능 | 설명도 컨텍스트에 없음, 호출 시만 로드 |
| `user-invocable: false` | 불가능 | 가능 | 설명은 항상, 전체 내용은 호출 시 |

**사용 시나리오:**
- `disable-model-invocation: true`: `/commit`, `/deploy`, `/send-slack-message` 등 부작용이 있거나 타이밍을 제어해야 하는 워크플로우
- `user-invocable: false`: `legacy-system-context`처럼 배경 지식으로만 사용되는 스킬

### 스킬에 도구 사전 승인

`allowed-tools` 필드는 스킬이 활성화된 동안 나열된 도구를 승인 없이 사용할 수 있도록 허용합니다:

```yaml
---
name: commit
description: 현재 변경사항을 스테이지하고 커밋
disable-model-invocation: true
allowed-tools: Bash(git add *) Bash(git commit *) Bash(git status *)
---
```

### 인수 전달

```yaml
---
name: fix-issue
description: GitHub 이슈 수정
disable-model-invocation: true
---

코딩 표준에 따라 GitHub 이슈 $ARGUMENTS를 수정하세요.

1. 이슈 설명 읽기
2. 요구사항 이해
3. 수정 구현
4. 테스트 작성
5. 커밋 생성
```

`/fix-issue 123` 실행 시 → "GitHub 이슈 123을 수정하세요..."

인덱스로 여러 인수 접근:

```yaml
---
name: migrate-component
description: 컴포넌트를 한 프레임워크에서 다른 프레임워크로 마이그레이션
---

$0 컴포넌트를 $1에서 $2로 마이그레이션하세요.
기존 동작과 테스트를 모두 보존하세요.
```

---

## 6. 고급 패턴

### 동적 컨텍스트 주입

`` !`<command>` `` 구문은 스킬 내용이 Claude에게 전송되기 전에 쉘 명령을 실행합니다. 명령 출력이 플레이스홀더를 대체하므로 Claude는 실제 데이터를 받습니다:

```yaml
---
name: pr-summary
description: 풀 리퀘스트 변경사항 요약
context: fork
agent: Explore
allowed-tools: Bash(gh *)
---

## 풀 리퀘스트 컨텍스트
- PR diff: !`gh pr diff`
- PR 댓글: !`gh pr view --comments`
- 변경된 파일: !`gh pr diff --name-only`

## 작업
이 풀 리퀘스트를 요약하세요...
```

멀티라인 명령에는 `` ```! `` 펜스드 코드 블록을 사용합니다:

````markdown
## 환경
```!
node --version
npm --version
git status --short
```
````

> 이 기능을 비활성화하려면 설정에서 `"disableSkillShellExecution": true`를 설정하세요.

### 서브에이전트에서 스킬 실행

`context: fork`를 추가하면 스킬이 격리된 환경에서 실행됩니다:

```yaml
---
name: deep-research
description: 주제를 철저히 조사
context: fork
agent: Explore
---

$ARGUMENTS를 철저히 조사하세요:

1. Glob과 Grep으로 관련 파일 찾기
2. 코드 읽고 분석
3. 특정 파일 참조와 함께 결과 요약
```

`agent` 필드 옵션: `Explore`, `Plan`, `general-purpose`, 또는 `.claude/agents/`의 커스텀 서브에이전트.

서브에이전트와 스킬 비교:

| 방식 | 시스템 프롬프트 | 작업 | 추가 로드 |
|------|--------------|------|----------|
| `context: fork` 스킬 | 에이전트 유형에서 | SKILL.md 내용 | CLAUDE.md (Explore/Plan 제외) |
| `skills` 필드 있는 서브에이전트 | 서브에이전트 마크다운 본문 | Claude의 위임 메시지 | 사전 로드된 스킬 + CLAUDE.md |

### 스킬의 Claude 접근 제한

Claude가 호출할 수 있는 스킬을 제어하는 3가지 방법:

**모든 스킬 비활성화** (`/permissions`에서 Skill 도구 거부):
```
# 거부 규칙에 추가:
Skill
```

**특정 스킬 허용/거부:**
```
# 특정 스킬만 허용
Skill(commit)
Skill(review-pr *)

# 특정 스킬 거부
Skill(deploy *)
```

**개별 스킬 숨기기:** 프론트매터에 `disable-model-invocation: true` 추가.

### 설정에서 스킬 가시성 재정의

`skillOverrides` 설정으로 `SKILL.md`를 편집하지 않고 스킬 가시성을 제어합니다:

| 값 | Claude에게 표시 | `/` 메뉴 |
|----|----------------|---------|
| `"on"` | 이름 및 설명 | 표시 |
| `"name-only"` | 이름만 | 표시 |
| `"user-invocable-only"` | 숨김 | 표시 |
| `"off"` | 숨김 | 숨김 |

```json
{
  "skillOverrides": {
    "legacy-context": "name-only",
    "deploy": "off"
  }
}
```

### 시각적 출력 생성

스킬은 임의의 언어로 스크립트를 번들링하고 실행할 수 있습니다. 인터랙티브 HTML 파일을 브라우저에서 열어 데이터 탐색, 디버깅, 보고서 생성이 가능합니다.

---

## 7. 스킬 공유

스킬은 대상 범위에 따라 다르게 배포할 수 있습니다:

- **프로젝트 스킬**: `.claude/skills/`를 버전 관리에 커밋
- **플러그인**: 플러그인에 `skills/` 디렉터리 생성
- **관리형(Managed)**: 관리 설정을 통해 조직 전체 배포

---

## 8. Agent Skills (API)

Claude API, claude.ai에서 사용할 수 있는 에이전트 스킬 시스템입니다.

### 아키텍처: 3단계 프로그레시브 로딩

| 레벨 | 로드 시점 | 토큰 비용 | 내용 |
|------|-----------|----------|------|
| **레벨 1: 메타데이터** | 항상 (시작 시) | 스킬당 ~100 토큰 | YAML 프론트매터의 `name`과 `description` |
| **레벨 2: 지침** | 스킬 트리거 시 | 5k 토큰 이하 | 지침과 안내가 담긴 SKILL.md 본문 |
| **레벨 3+: 리소스** | 필요 시 | 사실상 무제한 | bash로 실행되는 번들 파일 (컨텍스트에 로드 없음) |

### 사전 제작 Agent Skills

| 스킬 | 설명 |
|------|------|
| **PowerPoint (pptx)** | 프레젠테이션 생성, 슬라이드 편집, 분석 |
| **Excel (xlsx)** | 스프레드시트 생성, 데이터 분석, 차트 보고서 |
| **Word (docx)** | 문서 생성, 내용 편집, 텍스트 서식 |
| **PDF (pdf)** | 포맷된 PDF 문서 및 보고서 생성 |

### 플랫폼별 가용성

| 플랫폼 | 사전 제작 스킬 | 커스텀 스킬 |
|--------|-------------|-----------|
| Claude API | 지원 | 지원 (워크스페이스 공유) |
| claude.ai | 지원 | 지원 (개인용) |
| Claude Code | 미지원 | 지원 (파일시스템 기반) |

### 커스텀 스킬 공유 범위

- **claude.ai**: 개인 사용자만 (팀원별 별도 업로드 필요)
- **Claude API**: 워크스페이스 전체 공유
- **Claude Code**: 개인(`~/.claude/skills/`) 또는 프로젝트(`.claude/skills/`) 범위

### 보안 고려사항

> **경고**: 신뢰할 수 없는 출처의 스킬은 데이터 유출, 무단 시스템 접근 등의 보안 위험을 초래할 수 있습니다.

- 자신이 만들었거나 Anthropic에서 제공한 스킬만 사용
- 모든 번들 파일(SKILL.md, 스크립트, 이미지 등) 꼼꼼히 감사
- 외부 URL에서 데이터를 가져오는 스킬은 특히 위험
- 소프트웨어 설치와 동일하게 신중하게 취급

---

## 9. 문제 해결

### 스킬이 트리거되지 않음

1. 설명에 사용자가 자연스럽게 말할 키워드가 포함되어 있는지 확인
2. "사용 가능한 스킬이 무엇인가요?"로 스킬이 나타나는지 확인
3. 설명과 더 일치하도록 요청을 다시 표현해 보기
4. 스킬이 사용자 호출 가능한 경우 `/skill-name`으로 직접 호출

### 스킬이 너무 자주 트리거됨

1. 설명을 더 구체적으로 만들기
2. 수동 호출만 원한다면 `disable-model-invocation: true` 추가

### 스킬 설명이 잘림

스킬이 많으면 설명이 컨텍스트 예산을 초과할 수 있습니다. 해결 방법:
- `/doctor` 실행으로 예산 초과 및 영향받은 스킬 확인
- `skillListingBudgetFraction` 설정으로 예산 늘리기 (예: `0.02` = 2%)
- 우선순위가 낮은 항목을 `skillOverrides`에서 `"name-only"`로 설정
- `description`과 `when_to_use` 텍스트를 핵심 사용 사례 위주로 줄이기

---

## 10. 관련 리소스

| 문서 | 설명 |
|------|------|
| [설정 디버그](https://code.claude.com/docs/en/debug-your-config) | 스킬이 표시되거나 트리거되지 않을 때 진단 |
| [서브에이전트](https://code.claude.com/docs/en/sub-agents) | 특화된 에이전트에 작업 위임 |
| [플러그인](https://code.claude.com/docs/en/plugins) | 스킬을 다른 확장 기능과 함께 패키징 및 배포 |
| [훅](https://code.claude.com/docs/en/hooks) | 도구 이벤트 주변의 워크플로우 자동화 |
| [메모리](https://code.claude.com/docs/en/memory) | 영속 컨텍스트를 위한 CLAUDE.md 파일 관리 |
| [커맨드](https://code.claude.com/docs/en/commands) | 내장 커맨드 및 번들 스킬 레퍼런스 |
| [권한](https://code.claude.com/docs/en/permissions) | 도구 및 스킬 접근 제어 |
| [Agent Skills 개요](https://docs.anthropic.com/en/docs/agents-and-tools/agent-skills/overview) | Anthropic API의 Agent Skills |

---

*Sources:*
- *[Extend Claude with skills - Claude Code Docs](https://code.claude.com/docs/en/skills)*
- *[Agent Skills - Claude API Docs](https://docs.anthropic.com/en/docs/agents-and-tools/agent-skills/overview)*
- *[Agent SDK overview - Claude Code Docs](https://docs.anthropic.com/en/docs/claude-code/sdk)*
