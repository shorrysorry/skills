# skills

에이전트·라이브러리·오픈소스에서 발견한 유용한 skills 모음.

- **목적** — 쓸 만한 agent skill을 출처·라이선스와 함께 모아 두고, 실제로 쓰면서 검증된 것만 골라 키운다.
- **범위** — 라이선스가 확인된 공개 skill의 원본 사본. 회사 내부 skill 원본은 넣지 않는다.
- **원칙** — 개수보다 실제 사용 빈도와 검증 수준. 집중 관리 대상은 아래 [집중 관리 대상](#집중-관리-대상)에 따로 표시한다.

## 사용 방법

skill 폴더(`SKILL.md`가 있는 폴더)를 통째로 에이전트의 skills 경로에 복사한다.

| 에이전트 | 개인 전역 | 프로젝트 한정 |
|---|---|---|
| Claude Code | `~/.claude/skills/<skill-name>/` | `<project>/.claude/skills/<skill-name>/` |
| Codex | `~/.codex/skills/<skill-name>/` | — |

```bash
cp -R dev/review/code-review ~/.claude/skills/
```

- 같은 묶음 안에서 서로를 참조하는 skill(예: `dev/web-quality/*`, `non-dev/marketing/*`)은 함께 복사한다.
- 원본 사용 조건은 각 폴더의 `SOURCE.md`와 `_licenses/`를 따른다.

## 구조

```
dev/
  planning/       요구사항 정리, 설계, 스펙, 구현 계획, 티켓 분해
  frontend/       React·Next.js·TypeScript 작성 패턴
  libraries/      특정 라이브러리 (Zustand, RHF, Storybook, shadcn, TanStack)
  ui-design/      UI 디자인 방향, 디자인 시스템, UI 리뷰
  implementing/   계획 실행, 서브에이전트·병렬 작업, 리뷰 요청
  testing/        TDD, 단위·E2E 테스트, 완료 전 검증
  debugging/      원인 추적
  review/         코드 리뷰, 단순화
  performance/    React·Next.js·앱 단위 성능 최적화
  web-quality/    Lighthouse 기준 성능·CWV·접근성·SEO·모범 사례 감사 (한 묶음)
  accessibility/  WCAG 접근성 구현·수정
  architecture/   모듈 구조·코드베이스 아키텍처
  git-workflow/   worktree, 브랜치 마무리
  security/       보안 우선 구현 원칙
non-dev/
  visualization/  다이어그램, 차트 등 시각 산출물
  output-style/   에이전트 답변의 형식·말투
  audio/          효과음·사운드트랙 생성과 오디오 청취·검증
  documents/      Word·PDF·Excel·PowerPoint 문서 작업과 테마
  productivity/   일정 준비·할 일·학습·사내 커뮤니케이션 등 개인 업무 루틴
  korean/         한국어 맞춤법·문체와 국내 생활 정보 (nomadamas/k-skill)
  notes/          Obsidian 노트·Bases·Canvas·웹 클리핑 (obsidianmd 공식)
  marketing/      SEO·전환율(CRO)·카피·분석·가격·런칭 등 마케팅 (한 묶음, product-marketing 기반)
meta/       skill을 쓰거나 만들거나 관리하는 skills
watch/      추적 전용 — 사본 없이 SOURCE.md만 두고 원본 갱신만 추적하는 오픈소스
_licenses/  출처별 원본 라이선스 전문
_templates/ 새 skill 추가용 템플릿
scripts/   레포 관리 스크립트 (원본 갱신 확인 등)
```

하위 카테고리는 skill이 5개쯤 쌓이면 실제 사용 패턴에 맞춰 나눈다 (최대 2단계).

## 새 skill 추가 방법

1. 주 용도에 맞는 카테고리 폴더 아래 `<skill-name>/` 생성
2. 원본 `SKILL.md`(와 딸린 파일)를 **수정 없이** 복사
3. `_templates/SOURCE.md`를 복사해 출처·라이선스·메모 작성
4. 아래 목록 표에 한 줄 추가

> 라이선스가 없는 원본은 복사하지 않고 `SOURCE.md`에 링크와 메모만 남긴다 (이 레포는 public).
> 원본을 고쳐 쓰고 싶으면 원본 폴더는 그대로 두고, 이름을 바꾼 사본을 `custom/` 아래에 만든다. 사본의 `SOURCE.md`에는 원본 링크와 바꾼 내용을 적는다 (Apache-2.0 원본은 변경 표시가 의무).

## 추적 전용 (watch)

사본을 두기엔 크거나(실행 환경·API 키 필요) skill이 아닌 자료는 `watch/<name>/SOURCE.md`만 둔다. 원본 위치, 마지막 확인 커밋, 설치 방법이 들어 있다.

- **추적**: `check-upstream.py`가 일반 skill과 똑같이 검사한다. 원본이 바뀌면 `CHANGED`로 표시되고, `--diff`를 붙이면 무엇이 바뀌었는지 볼 수 있다.
- **확인 표시**: `--apply`를 실행하면 watch 항목은 파일을 복사하지 않고 SOURCE.md의 커밋·확인 날짜만 최신으로 바꾼다. 다음 검사부터는 그 이후 변경만 보인다.
- **꺼내 쓰기**: 각 SOURCE.md의 "쓸 때" 명령으로 원본에서 설치하거나 내려받는다.

| 항목 | 무엇인가 | 원본 |
|---|---|---|
| [archify](watch/archify/) | 레포·계획·PR을 인터랙티브 다이어그램 HTML로 변환 (약 26MB) | tt-a1i/archify |
| [last30days-skill](watch/last30days-skill/) | Reddit·HN·GitHub·X 등 최근 30일 반응 기반 주제 조사 (Python 실행 환경 필요) | mvanhorn/last30days-skill |
| [awesome-design-md](watch/awesome-design-md/) | 브랜드별 `DESIGN.md` 134종 모음 (skill 아님, 필요한 것만 내려받기) | VoltAgent/awesome-design-md |

## 원본 갱신 확인

각 `SOURCE.md`에 적힌 원본 URL·가져온 커밋과 원본 레포의 현재 HEAD를 비교하고, 원하면 갱신까지 한다 (git·tar·Python 표준 라이브러리만 사용).

```bash
python3 scripts/check-upstream.py            # 전체 검사 (읽기 전용)
python3 scripts/check-upstream.py --diff     # 변경된 skill의 커밋 로그·파일 목록까지
python3 scripts/check-upstream.py --only dev/testing
python3 scripts/check-upstream.py --apply    # CHANGED skill을 원본 HEAD로 갱신 (commit·push는 안 함)
```

- 결과: `SAME`(레포 그대로) / `NOCHG`(레포는 바뀌었지만 skill 경로는 그대로) / `CHANGED` / `GONE`(원본에서 삭제·이동) / `ERROR`, `--apply` 시 `UPDATED` / `SKIPPED`.
- `--apply`는 로컬 사본이 가져온 커밋 시점 원본과 **완전히 같을 때만** 덮어쓴다. 직접 고친 사본은 `SKIPPED`로 남기고 수동 병합한다. 처음 가져올 때 제외한 파일·폴더는 계속 제외하고, `SOURCE.md`의 커밋·날짜를 갱신하며, 원본 라이선스 파일이 바뀌면 경고한다.
- `CHANGED`·`GONE`·`ERROR`·`SKIPPED`가 있으면 종료 코드 1.

## 집중 관리 대상

모든 skill은 `SOURCE.md`에 출처와 용도가 기록된 **Lv.1(수집)** 상태다. 아래 3개만 먼저 실제 작업에 써 보며 단계를 올린다.

| Skill | 고른 이유 | 현재 | 다음 단계 |
|---|---|---|---|
| [code-review](dev/review/code-review/) | 매 작업마다 반복되는 변경 리뷰. 첫 비교 실험(skill 유무에 따른 리뷰 품질) 대상 | Lv.1 | 실제 리뷰에 사용 → 비교 실험으로 Lv.4 |
| [verification-before-completion](dev/testing/verification-before-completion/) | "증거 없는 완료 금지" 원칙을 에이전트에게 강제 | Lv.1 | 실제 작업에 사용 후 기록 |
| [grill-me](dev/planning/grill-me/) | dev/planning | 막연한 아이디어를 질문 인터뷰로 결정 사항까지 다듬음 (`/grill-me` 직접 호출, grilling과 함께 설치) | planning, interview | mattpocock/skills |
| [grilling](dev/planning/grilling/) | dev/planning | 계획·결정을 라운드별 질문(추천 답 포함)으로 검증해 합의에 도달 | planning, interview | mattpocock/skills |
| [spec-driven-development](dev/planning/spec-driven-development/) | 구현 전 스펙·결정 사항 정리 (평소 일하는 방식과 같은 방향) | Lv.1 | 개인 프로젝트 스펙 작성에 사용 후 기록 |

<sub>성숙도: Lv.1 수집 → Lv.2 커스터마이징 → Lv.3 리소스 결합 → Lv.4 검증 → Lv.5 자동화 → Lv.6 배포</sub>

## 목록

> **ⓐ 표시** — 출처 칸에 `ⓐ`가 붙은 skill은 Claude(Anthropic 제품)에 이미 내장된 skill의 공개 원본 사본이다. Claude를 쓰는 동안에는 내장 버전을 쓰면 되고, 이 사본은 Anthropic LLM을 쓰지 않게 될 때(Codex·Gemini 등 다른 에이전트)를 대비해 마련해 둔 것이다. 각 skill의 `SOURCE.md` 메모에도 같은 내용을 적었다.

| Skill | 카테고리 | 용도 (한 줄) | 태그 | 출처 |
|---|---|---|---|---|
| [brainstorming](dev/planning/brainstorming/) | dev/planning | 기능·컴포넌트 등 창작 작업 전에 질문으로 요구사항과 설계를 먼저 다듬음 | planning | obra/superpowers |
| [spec-driven-development](dev/planning/spec-driven-development/) | dev/planning | 코딩 전에 스펙(PRD)을 먼저 작성 | spec, prd | addyosmani/agent-skills |
| [to-spec](dev/planning/to-spec/) | dev/planning | 지금까지의 대화를 스펙으로 정리해 이슈 트래커에 등록 | spec | mattpocock/skills |
| [to-tickets](dev/planning/to-tickets/) | dev/planning | 계획·스펙을 선후관계가 명시된 tracer-bullet 티켓으로 분해 | tickets | mattpocock/skills |
| [writing-plans](dev/planning/writing-plans/) | dev/planning | 스펙을 코드 건드리기 전 단계별 구현 계획으로 분해 | planning | obra/superpowers |
| [research](dev/planning/research/) | dev/planning | 백그라운드 에이전트가 1차 출처(공식 docs·소스·스펙)로 조사해 근거 달린 md로 남김 | research | mattpocock/skills |
| [clean-code-ts-react](dev/frontend/clean-code-ts-react/) | dev/frontend | TS·React 코드의 네이밍·컴포넌트 형태·에러 처리 등 코드 품질 기준 | typescript, react, clean-code | pproenca/dot-skills |
| [composition-patterns](dev/frontend/composition-patterns/) | dev/frontend | boolean prop 남발을 줄이는 확장 가능한 React 컴포넌트 합성 패턴 | react, components | vercel-labs/agent-skills |
| [frontend-ui-engineering](dev/frontend/frontend-ui-engineering/) | dev/frontend | 접근성·반응형을 갖춘 프로덕션 수준 UI·컴포넌트 구현 | ui, components | addyosmani/agent-skills |
| [nextjs-app-router-patterns](dev/frontend/nextjs-app-router-patterns/) | dev/frontend | Next.js 14+ App Router의 Server Components·스트리밍·데이터 페칭 패턴 | nextjs, app-router | wshobson/agents |
| [modern-web-guidance](dev/frontend/modern-web-guidance/) | dev/frontend | HTML·CSS·클라이언트 JS 작업 전에 최신 웹 플랫폼 기준 가이드를 검색해 따르게 함 (CLI 사용) | web-platform, css, a11y | GoogleChrome/modern-web-guidance |
| [react-best-practices](dev/frontend/react-best-practices/) | dev/frontend | Vercel의 React·Next.js 성능 규칙으로 코드 작성·리뷰·리팩토링 | react, nextjs, performance | vercel-labs/agent-skills |
| [react-modernization](dev/frontend/react-modernization/) | dev/frontend | React 버전 업그레이드, 클래스 컴포넌트→hooks, concurrent 기능 도입 | react, migration | wshobson/agents |
| [react-state-management](dev/frontend/react-state-management/) | dev/frontend | Redux Toolkit·Zustand·Jotai·React Query 중 상태 관리 방식 선택과 구성 | react, state | wshobson/agents |
| [react-view-transitions](dev/frontend/react-view-transitions/) | dev/frontend | React View Transition API로 네이티브 같은 화면 전환 애니메이션 구현 | react, animation | vercel-labs/agent-skills |
| [typescript-advanced-types](dev/frontend/typescript-advanced-types/) | dev/frontend | generics·conditional·mapped type 등 고급 타입으로 타입 안전한 코드 작성 | typescript, types | wshobson/agents |
| [react-hook-form](dev/libraries/react-hook-form/) | dev/libraries | React Hook Form 폼 검증과 리렌더 성능 최적화 | forms | pproenca/dot-skills |
| [shadcn](dev/libraries/shadcn/) | dev/libraries | shadcn/ui 공식: 컴포넌트 추가·검색·수정·스타일링과 프로젝트 관리 | shadcn, ui | shadcn-ui/ui |
| [storybook](dev/libraries/storybook/) | dev/libraries | Storybook 설정, CSF3 스토리 작성, 컴포넌트 라이브러리 문서화 | storybook | pproenca/dot-skills |
| [tanstack-integration](dev/libraries/tanstack-integration/) | dev/libraries | TanStack Query와 Router·Start 연동 시 데이터 흐름·SSR·캐시 조율 | tanstack | DeckardGer/tanstack-agent-skills |
| [tanstack-query](dev/libraries/tanstack-query/) | dev/libraries | TanStack Query 데이터 페칭·캐싱·mutation 모범 사례 | tanstack, data-fetching | DeckardGer/tanstack-agent-skills |
| [tanstack-router](dev/libraries/tanstack-router/) | dev/libraries | TanStack Router 타입 안전 라우팅·데이터 로딩·search params | tanstack, routing | DeckardGer/tanstack-agent-skills |
| [tanstack-start](dev/libraries/tanstack-start/) | dev/libraries | TanStack Start 서버 함수·미들웨어·SSR·인증 패턴 | tanstack, fullstack | DeckardGer/tanstack-agent-skills |
| [zustand](dev/libraries/zustand/) | dev/libraries | Zustand 스토어 작성·리뷰 시 성능과 구조 모범 사례 | zustand, state | pproenca/dot-skills |
| [turborepo](dev/libraries/turborepo/) | dev/libraries | turbo.json·파이프라인·캐시·필터 설정과 문제 해결 (설치된 turbo 동봉 docs 기준) | turborepo, monorepo | vercel/turborepo |
| [design-system-patterns](dev/ui-design/design-system-patterns/) | dev/ui-design | 디자인 토큰·테마·컴포넌트 아키텍처로 디자인 시스템 구축 | design-system, tokens | wshobson/agents |
| [frontend-design](dev/ui-design/frontend-design/) | dev/ui-design | 새 UI를 만들 때 뻔하지 않은 미적 방향·타이포그래피·레이아웃 결정 | design | anthropics/skills |
| [web-artifacts-builder](dev/ui-design/web-artifacts-builder/) | dev/ui-design | React·Tailwind·shadcn으로 다중 컴포넌트 HTML artifact 제작 | react, tailwind, artifact | anthropics/skills |
| [web-design-guidelines](dev/ui-design/web-design-guidelines/) | dev/ui-design | Web Interface Guidelines 기준으로 UI 코드 리뷰 (디자인·접근성·UX) | ui-review, a11y | vercel-labs/agent-skills |
| [dispatching-parallel-agents](dev/implementing/dispatching-parallel-agents/) | dev/implementing | 공유 상태 없는 2개 이상 작업을 병렬 에이전트로 분배 | subagent, parallel | obra/superpowers |
| [executing-plans](dev/implementing/executing-plans/) | dev/implementing | 작성된 계획을 현재 세션에서 직접 체크포인트 단위로 실행 | execution | obra/superpowers |
| [requesting-code-review](dev/implementing/requesting-code-review/) | dev/implementing | 작업 완료·머지 전에 요구사항 충족 여부 리뷰 요청 | review | obra/superpowers |
| [subagent-driven-development](dev/implementing/subagent-driven-development/) | dev/implementing | 계획의 독립 태스크를 서브에이전트에 맡기고 태스크마다 리뷰 | execution, subagent | obra/superpowers |
| [handoff](dev/implementing/handoff/) | dev/implementing | 대화를 인수인계 문서로 압축해 새 세션·다른 에이전트가 이어받게 함 | handoff, context | mattpocock/skills |
| [browser-testing-with-devtools](dev/testing/browser-testing-with-devtools/) | dev/testing | Chrome DevTools MCP로 실제 브라우저에서 DOM·콘솔·네트워크 확인 | devtools, browser | addyosmani/agent-skills |
| [e2e-testing-patterns](dev/testing/e2e-testing-patterns/) | dev/testing | Playwright·Cypress로 안정적인 E2E 테스트 스위트 구축 | playwright, cypress | wshobson/agents |
| [javascript-testing-patterns](dev/testing/javascript-testing-patterns/) | dev/testing | Jest·Vitest·Testing Library로 단위·통합·E2E 테스트 전략과 mock | jest, vitest, rtl | wshobson/agents |
| [playwright-skill](dev/testing/playwright-skill/) | dev/testing | 최신 Playwright 패턴 묶음 (core·POM·CI·frontend·마이그레이션·QA) | playwright, e2e, ci, pom | testdino-hq/playwright-skill |
| [react-testing-library](dev/testing/react-testing-library/) | dev/testing | 사용자 관점의 유지보수 쉬운 React Testing Library 테스트 작성 | rtl | pproenca/dot-skills |
| [tdd](dev/testing/tdd/) | dev/testing | red-green-refactor로 기능 구현·버그 수정을 테스트부터 진행 | tdd | mattpocock/skills |
| [test-driven-development](dev/testing/test-driven-development/) | dev/testing | 구현 전에 실패하는 테스트부터 작성하는 Red→Green→Refactor | tdd | obra/superpowers |
| [verification-before-completion](dev/testing/verification-before-completion/) | dev/testing | 완료·통과 주장 전에 검증 명령을 실제로 돌리고 증거 확인 | verification | obra/superpowers |
| [vitest](dev/testing/vitest/) | dev/testing | Vitest 설정·비동기 테스트·vi mock·스냅샷·테스트 성능 패턴 | vitest | pproenca/dot-skills |
| [webapp-testing](dev/testing/webapp-testing/) | dev/testing | Playwright로 로컬 웹앱 기능 검증·UI 디버깅·스크린샷 | playwright, e2e | anthropics/skills |
| [diagnosing-bugs](dev/debugging/diagnosing-bugs/) | dev/debugging | 어려운 버그·성능 회귀를 진단 루프로 추적 | debugging, regression | mattpocock/skills |
| [systematic-debugging](dev/debugging/systematic-debugging/) | dev/debugging | 버그·테스트 실패 시 수정안 전에 근본 원인부터 체계적으로 추적 | debugging, root-cause | obra/superpowers |
| [code-review](dev/review/code-review/) | dev/review | 기준 커밋 이후 변경을 레포 컨벤션 준수·정확성 두 축으로 리뷰 | review | mattpocock/skills |
| [code-simplification](dev/review/code-simplification/) | dev/review | 동작은 유지한 채 읽기 어려운 코드를 단순화 | refactor | addyosmani/agent-skills |
| [receiving-code-review](dev/review/receiving-code-review/) | dev/review | 리뷰 피드백을 맹목 수용하지 않고 기술적으로 검증한 뒤 반영 | review | obra/superpowers |
| [doubt-driven-development](dev/review/doubt-driven-development/) | dev/review | 중요한 결론 전에 반박 편향의 새 컨텍스트 리뷰어로 가정을 검증 | review, verification | addyosmani/agent-skills |
| [find-bugs](dev/review/find-bugs/) | dev/review | 브랜치 diff 전체의 공격 표면을 짚고 버그·보안 취약점을 찾음 | review, security | getsentry/skills |
| [nextjs-bundle-optimizer](dev/performance/nextjs-bundle-optimizer/) | dev/performance | 측정→원인 분석→레시피 1개 적용 반복으로 Next.js 번들·빌드 시간 축소 | nextjs, bundle | pproenca/dot-skills |
| [performance-optimization](dev/performance/performance-optimization/) | dev/performance | 프론트·백엔드·쿼리 전반의 성능 문제를 측정 기반으로 최적화 | performance | addyosmani/agent-skills |
| [react-optimise](dev/performance/react-optimise/) | dev/performance | React Compiler·렌더링·번들·데이터 페칭 등 앱 단위 React 성능 최적화 | react, performance | pproenca/dot-skills |
| [debug-optimize-lcp](dev/performance/debug-optimize-lcp/) | dev/performance | Chrome DevTools 성능 기록으로 LCP를 단계별로 나눠 원인 찾기·개선 (MCP·CLI 필요) | lcp, cwv, devtools | ChromeDevTools/chrome-devtools-mcp |
| [accessibility](dev/web-quality/accessibility/) | dev/web-quality | WCAG 2.2 기준 웹 접근성 감사와 개선 | a11y, wcag | addyosmani/web-quality-skills |
| [best-practices](dev/web-quality/best-practices/) | dev/web-quality | 보안·호환성·코드 품질 관점의 최신 웹 개발 모범 사례 적용 | security, compatibility | addyosmani/web-quality-skills |
| [core-web-vitals](dev/web-quality/core-web-vitals/) | dev/web-quality | 필드·랩 데이터를 근거로 LCP·INP·CLS 개선 | cwv, lcp, inp, cls | addyosmani/web-quality-skills |
| [performance](dev/web-quality/performance/) | dev/web-quality | 로딩 속도·번들·리소스 최적화로 웹 성능 개선 | web-performance | addyosmani/web-quality-skills |
| [seo](dev/web-quality/seo/) | dev/web-quality | 메타 태그·구조화 데이터·사이트맵 등 검색 노출 최적화 | seo | addyosmani/web-quality-skills |
| [web-quality-audit](dev/web-quality/web-quality-audit/) | dev/web-quality | 성능·접근성·SEO·모범 사례를 근거 기반으로 종합 감사 | lighthouse, audit | addyosmani/web-quality-skills |
| [accessibility-compliance](dev/accessibility/accessibility-compliance/) | dev/accessibility | 모바일 접근성·포용적 디자인·보조기술 대응까지 포함한 WCAG 2.2 구현 | a11y, mobile | wshobson/agents |
| [accessibility-engineering](dev/accessibility/accessibility-engineering/) | dev/accessibility | 페이지·컴포넌트의 WCAG 2.2 AA 위반을 찾아 수정 | a11y, wcag | addyosmani/agent-skills |
| [a11y-debugging](dev/accessibility/a11y-debugging/) | dev/accessibility | Chrome DevTools로 Lighthouse 접근성 감사와 포커스·키보드·대비 점검 (MCP·CLI 필요) | a11y, devtools, lighthouse | ChromeDevTools/chrome-devtools-mcp |
| [improve-codebase-architecture](dev/architecture/improve-codebase-architecture/) | dev/architecture | 모듈을 깊게 만들 기회를 찾아 HTML 리포트로 제시하고 하나씩 검토 | architecture | mattpocock/skills |
| [setup-ts-deep-modules](dev/architecture/setup-ts-deep-modules/) | dev/architecture | dependency-cruiser로 TS 패키지를 deep module 구조로 강제 | typescript, dependency-cruiser | mattpocock/skills |
| [domain-modeling](dev/architecture/domain-modeling/) | dev/architecture | 설계 중 용어를 따져 묻고 엣지 케이스를 만들어 GLOSSARY·결정 사항을 기록 | ddd, glossary | mattpocock/skills |
| [mcp-builder](dev/architecture/mcp-builder/) | dev/architecture | LLM이 외부 서비스를 쓰게 하는 MCP 서버 설계·구현 가이드 | mcp | anthropics/skills ⓐ |
| [finishing-a-development-branch](dev/git-workflow/finishing-a-development-branch/) | dev/git-workflow | 구현 완료 후 머지/PR/정리 등 통합 방식 결정 | git, merge, pr | obra/superpowers |
| [using-git-worktrees](dev/git-workflow/using-git-worktrees/) | dev/git-workflow | 기능 작업을 격리된 git worktree에서 시작 | git, worktree | obra/superpowers |
| [security-and-hardening](dev/security/security-and-hardening/) | dev/security | 입력 검증·인증·비밀값 처리 등 보안 우선 구현 원칙 | security | addyosmani/agent-skills |
| [diagram-design](non-dev/visualization/diagram-design/) | non-dev/visualization | 아키텍처·시퀀스·ER부터 차트·여정 지도까지 정돈된 다이어그램을 HTML/SVG/PNG로 생성 (Mermaid·draw.io 등 가져오기) | diagram, chart, svg | cathrynlavery/diagram-design |
| [canvas-design](non-dev/visualization/canvas-design/) | non-dev/visualization | 포스터·표지 등 정적인 시각물(.png/.pdf) 디자인 | design, poster | anthropics/skills ⓐ |
| [i-have-adhd](non-dev/output-style/i-have-adhd/) | non-dev/output-style | 답변을 다음 행동 먼저·번호 단계·서두/맺음말 없음 형태로 바꾸는 출력 스타일 (직접 호출) | output-style, productivity | ayghri/i-have-adhd |
| [earshot](non-dev/audio/earshot/) | non-dev/audio | 문장으로 효과음(UI·foley·환경음·게임음)을 생성하고, 들을 수 없는 에이전트가 오디오를 듣고 판단 (earshot CLI 필요) | audio, sfx, cli | Leonxlnx/earshot |
| [real-sound](non-dev/audio/real-sound/) | non-dev/audio | 코드로 만든 영상에 라이선스 확인된 실제 녹음으로 사운드트랙을 소싱·믹스·QA·마스터링 | audio, video, soundtrack | Leonxlnx/earshot |
| [docx](non-dev/documents/docx/) | non-dev/documents | Word(.docx) 문서 생성·편집·변경 추적·주석 | docx, office | anthropics/skills ⓐ |
| [pdf](non-dev/documents/pdf/) | non-dev/documents | PDF 텍스트·표 추출, 병합·분할, 양식 채우기 | pdf | anthropics/skills ⓐ |
| [xlsx](non-dev/documents/xlsx/) | non-dev/documents | 엑셀 수식·서식·재계산 검증을 포함한 스프레드시트 작업 | xlsx, office | anthropics/skills ⓐ |
| [pptx](non-dev/documents/pptx/) | non-dev/documents | PowerPoint 슬라이드 생성·편집 | pptx, slides | anthropics/skills ⓐ |
| [theme-factory](non-dev/documents/theme-factory/) | non-dev/documents | 슬라이드·문서·HTML에 적용할 프리셋 테마 10종 | theme, slides | anthropics/skills ⓐ |
| [daily-prep](non-dev/productivity/daily-prep/) | non-dev/productivity | 다음 근무일의 회의·준비 항목·태스크를 준비 파일 하나로 정리 (Outlook/WorkIQ 기준) | routine, calendar | github/awesome-copilot |
| [knowledge-work-productivity](non-dev/productivity/knowledge-work-productivity/) | non-dev/productivity | `TASKS.md`·메모리·대시보드로 개인 업무 관리 (start/update 등 4개 묶음) | tasks, memory | anthropics/knowledge-work-plugins |
| [time-energy-management](non-dev/productivity/time-energy-management/) | non-dev/productivity | 에너지·집중·경계 설정 중심의 개인 생산성 관리 | productivity, focus | refoundai/lenny-skills |
| [internal-comms](non-dev/productivity/internal-comms/) | non-dev/productivity | 주간 업데이트(3P)·사내 뉴스레터·FAQ 등 사내 커뮤니케이션 작성 | writing, report | anthropics/skills ⓐ |
| [teach](non-dev/productivity/teach/) | non-dev/productivity | 학습 상태를 파일로 남겨 여러 세션에 걸쳐 한 주제를 배움 | learning | mattpocock/skills |
| [icm-architect](non-dev/productivity/icm-architect/) | non-dev/productivity | 업무 프로세스를 번호 폴더 + 마크다운 상태 파일(ICM 워크스페이스)로 설계·재정리 | agent-architecture, workspace | RinDig/icm-architect |
| [korean-spell-check](non-dev/korean/korean-spell-check/) | non-dev/korean | 한국어 맞춤법 검사 (변경점 위주 제안) | korean, writing | nomadamas/k-skill |
| [korean-humanizer](non-dev/korean/korean-humanizer/) | non-dev/korean | 한국어 글에서 AI 티를 줄여 자연스럽게 다듬음 | korean, writing | nomadamas/k-skill |
| [korean-transit-route](non-dev/korean/korean-transit-route/) | non-dev/korean | 국내 대중교통 경로 조회 | korean, daily | nomadamas/k-skill |
| [korean-holiday-calendar](non-dev/korean/korean-holiday-calendar/) | non-dev/korean | 한국 공휴일 조회 | korean, calendar | nomadamas/k-skill |
| [obsidian-markdown](non-dev/notes/obsidian-markdown/) | non-dev/notes | Obsidian 문법(위키링크·임베드·콜아웃·속성)으로 노트 작성·편집 | obsidian, notes | obsidianmd/obsidian-skills |
| [obsidian-bases](non-dev/notes/obsidian-bases/) | non-dev/notes | Obsidian Bases(.base) 뷰·필터·수식으로 노트를 DB처럼 정리 | obsidian, notes | obsidianmd/obsidian-skills |
| [obsidian-cli](non-dev/notes/obsidian-cli/) | non-dev/notes | Obsidian CLI로 vault의 노트·태스크·속성 읽기·생성·검색 | obsidian, notes | obsidianmd/obsidian-skills |
| [json-canvas](non-dev/notes/json-canvas/) | non-dev/notes | JSON Canvas(.canvas) 노드·엣지·그룹 편집 (마인드맵·플로우) | obsidian, notes | obsidianmd/obsidian-skills |
| [defuddle](non-dev/notes/defuddle/) | non-dev/notes | 웹페이지 HTML을 깨끗한 Markdown으로 추출 (웹 클리핑) | obsidian, notes | obsidianmd/obsidian-skills |
| [knap](non-dev/notes/knap/) | non-dev/notes | 템플릿과 JSON·CSV 데이터로 Markdown 노트 렌더링 (Knap CLI) | obsidian, notes | obsidianmd/obsidian-skills |
| [obsidian-headless](non-dev/notes/obsidian-headless/) | non-dev/notes | 데스크톱 앱 없이 CLI(`ob`)로 vault 동기화·발행 | obsidian, notes | obsidianmd/obsidian-skills |
| [ab-testing](non-dev/marketing/ab-testing/) | non-dev/marketing | A/B 테스트 설계·실행·결과 판독 (유의성, 중단 시점, 승자 판정) | ab-test, experiment | coreyhaines31/marketingskills |
| [ad-creative](non-dev/marketing/ad-creative/) | non-dev/marketing | 광고 헤드라인·본문·변형안 작성과 어떤 광고·후크를 돌리고 끌지 판단 | ads, creative | coreyhaines31/marketingskills |
| [ads](non-dev/marketing/ads/) | non-dev/marketing | Google·Meta·LinkedIn 유료 광고 기획·운영·개선과 채널 선택 | ads, paid | coreyhaines31/marketingskills |
| [ai-seo](non-dev/marketing/ai-seo/) | non-dev/marketing | ChatGPT·Perplexity·AI Overviews 답변에 인용·추천되도록 콘텐츠 최적화 | seo, aeo | coreyhaines31/marketingskills |
| [analytics](non-dev/marketing/analytics/) | non-dev/marketing | 분석 도구 설정·감사, 지표 계산 검증, 이벤트 설계와 네이밍 | analytics, tracking | coreyhaines31/marketingskills |
| [aso](non-dev/marketing/aso/) | non-dev/marketing | App Store·Google Play 등록정보(제목·키워드·스크린샷) 최적화 | aso, mobile | coreyhaines31/marketingskills |
| [attribution](non-dev/marketing/attribution/) | non-dev/marketing | 어떤 마케팅이 매출을 만드는지 기여도 분석과 신뢰할 지표 판단 | attribution, analytics | coreyhaines31/marketingskills |
| [churn-prevention](non-dev/marketing/churn-prevention/) | non-dev/marketing | 해지 플로우·이탈 설문·리텐션 오퍼로 이탈 줄이기 | churn, retention | coreyhaines31/marketingskills |
| [co-marketing](non-dev/marketing/co-marketing/) | non-dev/marketing | 공동 마케팅 파트너 선정과 공동 캠페인 운영 | partnership | coreyhaines31/marketingskills |
| [cold-email](non-dev/marketing/cold-email/) | non-dev/marketing | B2B 콜드 아웃바운드 메일 작성·운영과 무응답 원인 진단 | email, outbound | coreyhaines31/marketingskills |
| [community-marketing](non-dev/marketing/community-marketing/) | non-dev/marketing | 온라인 커뮤니티 구축·성장과 운영 판단 | community | coreyhaines31/marketingskills |
| [competitor-profiling](non-dev/marketing/competitor-profiling/) | non-dev/marketing | 경쟁사를 날짜가 찍힌 프로필로 조사 (가격·주장·동향) | competitor, research | coreyhaines31/marketingskills |
| [competitors](non-dev/marketing/competitors/) | non-dev/marketing | "X vs Y"·"X 대안" 비교 페이지 작성·감사 | competitor, seo, page | coreyhaines31/marketingskills |
| [content-strategy](non-dev/marketing/content-strategy/) | non-dev/marketing | 토픽 클러스터 등 콘텐츠 계획과 우선순위 결정 | content, seo | coreyhaines31/marketingskills |
| [conversion-tracking](non-dev/marketing/conversion-tracking/) | non-dev/marketing | Google Ads·Meta·GA4·LinkedIn·TikTok 전환 추적 설정·감사·수정 (스니펫·스크립트 포함) | tracking, ga4, ads | coreyhaines31/marketingskills |
| [copy-editing](non-dev/marketing/copy-editing/) | non-dev/marketing | 기존 카피를 다시 쓰지 않고 다듬기·교정·갱신 | copy, editing | coreyhaines31/marketingskills |
| [copywriting](non-dev/marketing/copywriting/) | non-dev/marketing | 홈·랜딩·가격·기능 페이지 카피 작성과 헤드라인·메시지 선택 | copy, landing | coreyhaines31/marketingskills |
| [cro](non-dev/marketing/cro/) | non-dev/marketing | 페이지·폼 전환율 개선과 무엇부터 바꿀지 판단 | cro, conversion | coreyhaines31/marketingskills |
| [customer-research](non-dev/marketing/customer-research/) | non-dev/marketing | 고객 인터뷰·리뷰·피드백 수집·종합과 결론의 안전성 판단 | research, voc | coreyhaines31/marketingskills |
| [directory-submissions](non-dev/marketing/directory-submissions/) | non-dev/marketing | 스타트업·SaaS·AI·MCP·리뷰 디렉토리 등록 대상 선정과 제출 | directory, launch | coreyhaines31/marketingskills |
| [emails](non-dev/marketing/emails/) | non-dev/marketing | 웰컴·온보딩 등 자동 이메일 시퀀스 작성·개선 | email, lifecycle | coreyhaines31/marketingskills |
| [events](non-dev/marketing/events/) | non-dev/marketing | 웨비나·컨퍼런스·부스 등 이벤트 기획·참가 판단 | events | coreyhaines31/marketingskills |
| [free-tools](non-dev/marketing/free-tools/) | non-dev/marketing | 계산기·생성기 등 마케팅용 무료 도구 기획과 아이디어 선별 | free-tool, growth | coreyhaines31/marketingskills |
| [image](non-dev/marketing/image/) | non-dev/marketing | 블로그·소셜·광고용 마케팅 이미지 생성·편집·최적화와 방식 선택 | image, creative | coreyhaines31/marketingskills |
| [influencer-marketing](non-dev/marketing/influencer-marketing/) | non-dev/marketing | 크리에이터·인플루언서·앰배서더 협업 선정·보상·권리 판단 | influencer | coreyhaines31/marketingskills |
| [launch](non-dev/marketing/launch/) | non-dev/marketing | 제품·기능 런칭 계획, 준비도 점검, Product Hunt·베타 | launch, gtm | coreyhaines31/marketingskills |
| [lead-magnets](non-dev/marketing/lead-magnets/) | non-dev/marketing | 체크리스트·템플릿 등 리드 마그넷 기획과 게이팅·폼 필드 판단 | lead-gen | coreyhaines31/marketingskills |
| [link-building](non-dev/marketing/link-building/) | non-dev/marketing | 랭킹·AI 인용을 올리는 백링크·멘션 확보와 전략 안전성 판단 | seo, backlinks | coreyhaines31/marketingskills |
| [marketing-council](non-dev/marketing/marketing-council/) | non-dev/marketing | Seth Godin 등 유명 마케터 관점의 가상 자문단으로 의사결정 검토 | strategy, review | coreyhaines31/marketingskills |
| [marketing-ideas](non-dev/marketing/marketing-ideas/) | non-dev/marketing | 적은 예산으로 시도할 소프트웨어 제품 마케팅·그로스 아이디어 | ideas, growth | coreyhaines31/marketingskills |
| [marketing-loops](non-dev/marketing/marketing-loops/) | non-dev/marketing | 에이전트가 주기·트리거로 돌리는 반복 마케팅 점검 작업 설계 | automation, agent | coreyhaines31/marketingskills |
| [marketing-plan](non-dev/marketing/marketing-plan/) | non-dev/marketing | 클라이언트·자사 제품의 전체 마케팅·GTM 계획과 우선순위 | plan, gtm | coreyhaines31/marketingskills |
| [marketing-psychology](non-dev/marketing/marketing-psychology/) | non-dev/marketing | 구매 심리·행동경제학을 마케팅에 적용하고 설득 기법의 정직성 판단 | psychology | coreyhaines31/marketingskills |
| [offers](non-dev/marketing/offers/) | non-dev/marketing | 가치 스택·보너스·보증 등 오퍼 자체 설계와 정직한 긴급성 | offer, pricing | coreyhaines31/marketingskills |
| [onboarding](non-dev/marketing/onboarding/) | non-dev/marketing | 첫 사용 경험·활성화 개선과 첫 세션 설계 | onboarding, activation | coreyhaines31/marketingskills |
| [paywalls](non-dev/marketing/paywalls/) | non-dev/marketing | 인앱 페이월·업그레이드 시점 설계와 무료 사용자 결제 요청 강도 | paywall, monetization | coreyhaines31/marketingskills |
| [popups](non-dev/marketing/popups/) | non-dev/marketing | 팝업·모달·슬라이드인·배너 설계와 노출 시점 판단 | popup, modal, cro | coreyhaines31/marketingskills |
| [pricing](non-dev/marketing/pricing/) | non-dev/marketing | 가격·패키징·티어 설계, 가격 인상과 기존 고객 이전 | pricing | coreyhaines31/marketingskills |
| [product-marketing](non-dev/marketing/product-marketing/) | non-dev/marketing | 제품·고객·포지셔닝 컨텍스트 문서(.agents/product-marketing.md) 작성 — 다른 skill 전부가 먼저 읽는 기반 | positioning, context | coreyhaines31/marketingskills |
| [programmatic-seo](non-dev/marketing/programmatic-seo/) | non-dev/marketing | 템플릿·데이터로 SEO 페이지 대량 생성과 thin content 위험 판단 | seo, pseo | coreyhaines31/marketingskills |
| [prospecting](non-dev/marketing/prospecting/) | non-dev/marketing | 아웃바운드 대상 발굴·자격 판정과 구매 시그널 우선순위 | outbound, sales | coreyhaines31/marketingskills |
| [public-relations](non-dev/marketing/public-relations/) | non-dev/marketing | 언론 피치·기자 대응·위기 대응 등 PR | pr, media | coreyhaines31/marketingskills |
| [referrals](non-dev/marketing/referrals/) | non-dev/marketing | 추천·제휴 프로그램과 입소문 루프 설계, 보상 수준 | referral, affiliate | coreyhaines31/marketingskills |
| [reverse-engineer-marketing](non-dev/marketing/reverse-engineer-marketing/) | non-dev/marketing | 타사가 어떻게 성장했는지 날짜별 행보로 역추적하고 따라할 것 선별 | competitor, research | coreyhaines31/marketingskills |
| [revops](non-dev/marketing/revops/) | non-dev/marketing | 리드 라이프사이클·영업 이관 기준 등 레비뉴 오퍼레이션 설계 | revops, sales | coreyhaines31/marketingskills |
| [sales-enablement](non-dev/marketing/sales-enablement/) | non-dev/marketing | 세일즈 덱·원페이저·반론 대응 등 영업 자료 작성 | sales, collateral | coreyhaines31/marketingskills |
| [schema](non-dev/marketing/schema/) | non-dev/marketing | JSON-LD 구조화 데이터 추가·수정·검증과 타입 선택 | seo, schema, json-ld | coreyhaines31/marketingskills |
| [seo-audit](non-dev/marketing/seo-audit/) | non-dev/marketing | SEO 진단·감사 (트래픽 하락, 랭킹 실패, canonical·hreflang·리다이렉트) | seo, audit | coreyhaines31/marketingskills |
| [signup](non-dev/marketing/signup/) | non-dev/marketing | 가입·회원등록·체험 시작 플로우의 필드·단계 축소와 카드 요구 판단 | signup, cro | coreyhaines31/marketingskills |
| [site-architecture](non-dev/marketing/site-architecture/) | non-dev/marketing | 웹사이트 페이지 구조·내비게이션·URL 구조 설계와 재구성 | ia, seo, site | coreyhaines31/marketingskills |
| [sms](non-dev/marketing/sms/) | non-dev/marketing | SMS·MMS·WhatsApp 마케팅 메시지 작성과 허용 여부 판단 | sms, messaging | coreyhaines31/marketingskills |
| [social](non-dev/marketing/social/) | non-dev/marketing | LinkedIn·X·Instagram·TikTok 오가닉 소셜 콘텐츠 기획·작성 | social, content | coreyhaines31/marketingskills |
| [video](non-dev/marketing/video/) | non-dev/marketing | AI 도구·코드로 마케팅 영상 제작과 방식(화면녹화·아바타·생성·템플릿) 선택 | video, creative | coreyhaines31/marketingskills |
| [diagnosing-superpowers](meta/diagnosing-superpowers/) | meta | superpowers 세션이 잘못 흘러간 원인을 사후 진단 | retrospective | obra/superpowers |
| [using-superpowers](meta/using-superpowers/) | meta | 대화 시작 시 skill을 찾아 먼저 호출하도록 하는 사용 규칙 | skill-usage | obra/superpowers |
| [writing-skills](meta/writing-skills/) | meta | 새 skill 작성·수정과 배포 전 동작 검증 | skill-authoring | obra/superpowers |
