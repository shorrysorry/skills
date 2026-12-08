# 개발 (dev)

소프트웨어 개발 작업에 쓰는 skill. 총 73개.

설치·추가·갱신 방법은 [루트 README](../README.md)를 따른다.

> **ⓐ 표시** — 출처 칸에 `ⓐ`가 붙은 skill은 Claude(Anthropic 제품)에 이미 내장된 skill의 공개 원본 사본이다. Claude를 쓰는 동안에는 내장 버전을 쓰면 되고, 이 사본은 Anthropic LLM을 쓰지 않게 될 때(Codex·Gemini 등 다른 에이전트)를 대비해 마련해 둔 것이다. 각 skill의 `SOURCE.md` 메모에도 같은 내용을 적었다.

## 카테고리

- [planning](#planning) (8) — 요구사항 정리, 설계, 스펙, 구현 계획, 티켓 분해
- [frontend](#frontend) (10) — React·Next.js·TypeScript 작성 패턴
- [libraries](#libraries) (9) — 특정 라이브러리 (Zustand, RHF, Storybook, shadcn, TanStack)
- [ui-design](#ui-design) (4) — UI 디자인 방향, 디자인 시스템, UI 리뷰
- [implementing](#implementing) (5) — 계획 실행, 서브에이전트·병렬 작업, 리뷰 요청
- [testing](#testing) (10) — TDD, 단위·E2E 테스트, 완료 전 검증
- [debugging](#debugging) (2) — 원인 추적
- [review](#review) (5) — 코드 리뷰, 단순화
- [performance](#performance) (4) — React·Next.js·앱 단위 성능 최적화
- [web-quality](#web-quality) (6) — Lighthouse 기준 성능·CWV·접근성·SEO·모범 사례 감사 (한 묶음)
- [accessibility](#accessibility) (3) — WCAG 접근성 구현·수정
- [architecture](#architecture) (4) — 모듈 구조·코드베이스 아키텍처
- [git-workflow](#git-workflow) (2) — worktree, 브랜치 마무리
- [security](#security) (1) — 보안 우선 구현 원칙

## planning

요구사항 정리, 설계, 스펙, 구현 계획, 티켓 분해

| Skill | 용도 | 태그 | 출처 |
|---|---|---|---|
| [grill-me](planning/grill-me/) | 막연한 아이디어를 질문 인터뷰로 결정 사항까지 다듬음 (`/grill-me` 직접 호출, grilling과 함께 설치) | planning, interview | mattpocock/skills |
| [grilling](planning/grilling/) | 계획·결정을 라운드별 질문(추천 답 포함)으로 검증해 합의에 도달 | planning, interview | mattpocock/skills |
| [brainstorming](planning/brainstorming/) | 기능·컴포넌트 등 창작 작업 전에 질문으로 요구사항과 설계를 먼저 다듬음 | planning | obra/superpowers |
| [spec-driven-development](planning/spec-driven-development/) | 코딩 전에 스펙(PRD)을 먼저 작성 | spec, prd | addyosmani/agent-skills |
| [to-spec](planning/to-spec/) | 지금까지의 대화를 스펙으로 정리해 이슈 트래커에 등록 | spec | mattpocock/skills |
| [to-tickets](planning/to-tickets/) | 계획·스펙을 선후관계가 명시된 tracer-bullet 티켓으로 분해 | tickets | mattpocock/skills |
| [writing-plans](planning/writing-plans/) | 스펙을 코드 건드리기 전 단계별 구현 계획으로 분해 | planning | obra/superpowers |
| [research](planning/research/) | 백그라운드 에이전트가 1차 출처(공식 docs·소스·스펙)로 조사해 근거 달린 md로 남김 | research | mattpocock/skills |

## frontend

React·Next.js·TypeScript 작성 패턴

| Skill | 용도 | 태그 | 출처 |
|---|---|---|---|
| [clean-code-ts-react](frontend/clean-code-ts-react/) | TS·React 코드의 네이밍·컴포넌트 형태·에러 처리 등 코드 품질 기준 | typescript, react, clean-code | pproenca/dot-skills |
| [composition-patterns](frontend/composition-patterns/) | boolean prop 남발을 줄이는 확장 가능한 React 컴포넌트 합성 패턴 | react, components | vercel-labs/agent-skills |
| [frontend-ui-engineering](frontend/frontend-ui-engineering/) | 접근성·반응형을 갖춘 프로덕션 수준 UI·컴포넌트 구현 | ui, components | addyosmani/agent-skills |
| [nextjs-app-router-patterns](frontend/nextjs-app-router-patterns/) | Next.js 14+ App Router의 Server Components·스트리밍·데이터 페칭 패턴 | nextjs, app-router | wshobson/agents |
| [modern-web-guidance](frontend/modern-web-guidance/) | HTML·CSS·클라이언트 JS 작업 전에 최신 웹 플랫폼 기준 가이드를 검색해 따르게 함 (CLI 사용) | web-platform, css, a11y | GoogleChrome/modern-web-guidance |
| [react-best-practices](frontend/react-best-practices/) | Vercel의 React·Next.js 성능 규칙으로 코드 작성·리뷰·리팩토링 | react, nextjs, performance | vercel-labs/agent-skills |
| [react-modernization](frontend/react-modernization/) | React 버전 업그레이드, 클래스 컴포넌트→hooks, concurrent 기능 도입 | react, migration | wshobson/agents |
| [react-state-management](frontend/react-state-management/) | Redux Toolkit·Zustand·Jotai·React Query 중 상태 관리 방식 선택과 구성 | react, state | wshobson/agents |
| [react-view-transitions](frontend/react-view-transitions/) | React View Transition API로 네이티브 같은 화면 전환 애니메이션 구현 | react, animation | vercel-labs/agent-skills |
| [typescript-advanced-types](frontend/typescript-advanced-types/) | generics·conditional·mapped type 등 고급 타입으로 타입 안전한 코드 작성 | typescript, types | wshobson/agents |

## libraries

특정 라이브러리 (Zustand, RHF, Storybook, shadcn, TanStack)

| Skill | 용도 | 태그 | 출처 |
|---|---|---|---|
| [react-hook-form](libraries/react-hook-form/) | React Hook Form 폼 검증과 리렌더 성능 최적화 | forms | pproenca/dot-skills |
| [shadcn](libraries/shadcn/) | shadcn/ui 공식: 컴포넌트 추가·검색·수정·스타일링과 프로젝트 관리 | shadcn, ui | shadcn-ui/ui |
| [storybook](libraries/storybook/) | Storybook 설정, CSF3 스토리 작성, 컴포넌트 라이브러리 문서화 | storybook | pproenca/dot-skills |
| [tanstack-integration](libraries/tanstack-integration/) | TanStack Query와 Router·Start 연동 시 데이터 흐름·SSR·캐시 조율 | tanstack | DeckardGer/tanstack-agent-skills |
| [tanstack-query](libraries/tanstack-query/) | TanStack Query 데이터 페칭·캐싱·mutation 모범 사례 | tanstack, data-fetching | DeckardGer/tanstack-agent-skills |
| [tanstack-router](libraries/tanstack-router/) | TanStack Router 타입 안전 라우팅·데이터 로딩·search params | tanstack, routing | DeckardGer/tanstack-agent-skills |
| [tanstack-start](libraries/tanstack-start/) | TanStack Start 서버 함수·미들웨어·SSR·인증 패턴 | tanstack, fullstack | DeckardGer/tanstack-agent-skills |
| [zustand](libraries/zustand/) | Zustand 스토어 작성·리뷰 시 성능과 구조 모범 사례 | zustand, state | pproenca/dot-skills |
| [turborepo](libraries/turborepo/) | turbo.json·파이프라인·캐시·필터 설정과 문제 해결 (설치된 turbo 동봉 docs 기준) | turborepo, monorepo | vercel/turborepo |

## ui-design

UI 디자인 방향, 디자인 시스템, UI 리뷰

| Skill | 용도 | 태그 | 출처 |
|---|---|---|---|
| [design-system-patterns](ui-design/design-system-patterns/) | 디자인 토큰·테마·컴포넌트 아키텍처로 디자인 시스템 구축 | design-system, tokens | wshobson/agents |
| [frontend-design](ui-design/frontend-design/) | 새 UI를 만들 때 뻔하지 않은 미적 방향·타이포그래피·레이아웃 결정 | design | anthropics/skills |
| [web-artifacts-builder](ui-design/web-artifacts-builder/) | React·Tailwind·shadcn으로 다중 컴포넌트 HTML artifact 제작 | react, tailwind, artifact | anthropics/skills |
| [web-design-guidelines](ui-design/web-design-guidelines/) | Web Interface Guidelines 기준으로 UI 코드 리뷰 (디자인·접근성·UX) | ui-review, a11y | vercel-labs/agent-skills |

## implementing

계획 실행, 서브에이전트·병렬 작업, 리뷰 요청

| Skill | 용도 | 태그 | 출처 |
|---|---|---|---|
| [dispatching-parallel-agents](implementing/dispatching-parallel-agents/) | 공유 상태 없는 2개 이상 작업을 병렬 에이전트로 분배 | subagent, parallel | obra/superpowers |
| [executing-plans](implementing/executing-plans/) | 작성된 계획을 현재 세션에서 직접 체크포인트 단위로 실행 | execution | obra/superpowers |
| [requesting-code-review](implementing/requesting-code-review/) | 작업 완료·머지 전에 요구사항 충족 여부 리뷰 요청 | review | obra/superpowers |
| [subagent-driven-development](implementing/subagent-driven-development/) | 계획의 독립 태스크를 서브에이전트에 맡기고 태스크마다 리뷰 | execution, subagent | obra/superpowers |
| [handoff](implementing/handoff/) | 대화를 인수인계 문서로 압축해 새 세션·다른 에이전트가 이어받게 함 | handoff, context | mattpocock/skills |

## testing

TDD, 단위·E2E 테스트, 완료 전 검증

| Skill | 용도 | 태그 | 출처 |
|---|---|---|---|
| [browser-testing-with-devtools](testing/browser-testing-with-devtools/) | Chrome DevTools MCP로 실제 브라우저에서 DOM·콘솔·네트워크 확인 | devtools, browser | addyosmani/agent-skills |
| [e2e-testing-patterns](testing/e2e-testing-patterns/) | Playwright·Cypress로 안정적인 E2E 테스트 스위트 구축 | playwright, cypress | wshobson/agents |
| [javascript-testing-patterns](testing/javascript-testing-patterns/) | Jest·Vitest·Testing Library로 단위·통합·E2E 테스트 전략과 mock | jest, vitest, rtl | wshobson/agents |
| [playwright-skill](testing/playwright-skill/) | 최신 Playwright 패턴 묶음 (core·POM·CI·frontend·마이그레이션·QA) | playwright, e2e, ci, pom | testdino-hq/playwright-skill |
| [react-testing-library](testing/react-testing-library/) | 사용자 관점의 유지보수 쉬운 React Testing Library 테스트 작성 | rtl | pproenca/dot-skills |
| [tdd](testing/tdd/) | red-green-refactor로 기능 구현·버그 수정을 테스트부터 진행 | tdd | mattpocock/skills |
| [test-driven-development](testing/test-driven-development/) | 구현 전에 실패하는 테스트부터 작성하는 Red→Green→Refactor | tdd | obra/superpowers |
| [verification-before-completion](testing/verification-before-completion/) | 완료·통과 주장 전에 검증 명령을 실제로 돌리고 증거 확인 | verification | obra/superpowers |
| [vitest](testing/vitest/) | Vitest 설정·비동기 테스트·vi mock·스냅샷·테스트 성능 패턴 | vitest | pproenca/dot-skills |
| [webapp-testing](testing/webapp-testing/) | Playwright로 로컬 웹앱 기능 검증·UI 디버깅·스크린샷 | playwright, e2e | anthropics/skills |

## debugging

원인 추적

| Skill | 용도 | 태그 | 출처 |
|---|---|---|---|
| [diagnosing-bugs](debugging/diagnosing-bugs/) | 어려운 버그·성능 회귀를 진단 루프로 추적 | debugging, regression | mattpocock/skills |
| [systematic-debugging](debugging/systematic-debugging/) | 버그·테스트 실패 시 수정안 전에 근본 원인부터 체계적으로 추적 | debugging, root-cause | obra/superpowers |

## review

코드 리뷰, 단순화

| Skill | 용도 | 태그 | 출처 |
|---|---|---|---|
| [code-review](review/code-review/) | 기준 커밋 이후 변경을 레포 컨벤션 준수·정확성 두 축으로 리뷰 | review | mattpocock/skills |
| [code-simplification](review/code-simplification/) | 동작은 유지한 채 읽기 어려운 코드를 단순화 | refactor | addyosmani/agent-skills |
| [receiving-code-review](review/receiving-code-review/) | 리뷰 피드백을 맹목 수용하지 않고 기술적으로 검증한 뒤 반영 | review | obra/superpowers |
| [doubt-driven-development](review/doubt-driven-development/) | 중요한 결론 전에 반박 편향의 새 컨텍스트 리뷰어로 가정을 검증 | review, verification | addyosmani/agent-skills |
| [find-bugs](review/find-bugs/) | 브랜치 diff 전체의 공격 표면을 짚고 버그·보안 취약점을 찾음 | review, security | getsentry/skills |

## performance

React·Next.js·앱 단위 성능 최적화

| Skill | 용도 | 태그 | 출처 |
|---|---|---|---|
| [nextjs-bundle-optimizer](performance/nextjs-bundle-optimizer/) | 측정→원인 분석→레시피 1개 적용 반복으로 Next.js 번들·빌드 시간 축소 | nextjs, bundle | pproenca/dot-skills |
| [performance-optimization](performance/performance-optimization/) | 프론트·백엔드·쿼리 전반의 성능 문제를 측정 기반으로 최적화 | performance | addyosmani/agent-skills |
| [react-optimise](performance/react-optimise/) | React Compiler·렌더링·번들·데이터 페칭 등 앱 단위 React 성능 최적화 | react, performance | pproenca/dot-skills |
| [debug-optimize-lcp](performance/debug-optimize-lcp/) | Chrome DevTools 성능 기록으로 LCP를 단계별로 나눠 원인 찾기·개선 (MCP·CLI 필요) | lcp, cwv, devtools | ChromeDevTools/chrome-devtools-mcp |

## web-quality

Lighthouse 기준 성능·CWV·접근성·SEO·모범 사례 감사 (한 묶음)

| Skill | 용도 | 태그 | 출처 |
|---|---|---|---|
| [accessibility](web-quality/accessibility/) | WCAG 2.2 기준 웹 접근성 감사와 개선 | a11y, wcag | addyosmani/web-quality-skills |
| [best-practices](web-quality/best-practices/) | 보안·호환성·코드 품질 관점의 최신 웹 개발 모범 사례 적용 | security, compatibility | addyosmani/web-quality-skills |
| [core-web-vitals](web-quality/core-web-vitals/) | 필드·랩 데이터를 근거로 LCP·INP·CLS 개선 | cwv, lcp, inp, cls | addyosmani/web-quality-skills |
| [performance](web-quality/performance/) | 로딩 속도·번들·리소스 최적화로 웹 성능 개선 | web-performance | addyosmani/web-quality-skills |
| [seo](web-quality/seo/) | 메타 태그·구조화 데이터·사이트맵 등 검색 노출 최적화 | seo | addyosmani/web-quality-skills |
| [web-quality-audit](web-quality/web-quality-audit/) | 성능·접근성·SEO·모범 사례를 근거 기반으로 종합 감사 | lighthouse, audit | addyosmani/web-quality-skills |

## accessibility

WCAG 접근성 구현·수정

| Skill | 용도 | 태그 | 출처 |
|---|---|---|---|
| [accessibility-compliance](accessibility/accessibility-compliance/) | 모바일 접근성·포용적 디자인·보조기술 대응까지 포함한 WCAG 2.2 구현 | a11y, mobile | wshobson/agents |
| [accessibility-engineering](accessibility/accessibility-engineering/) | 페이지·컴포넌트의 WCAG 2.2 AA 위반을 찾아 수정 | a11y, wcag | addyosmani/agent-skills |
| [a11y-debugging](accessibility/a11y-debugging/) | Chrome DevTools로 Lighthouse 접근성 감사와 포커스·키보드·대비 점검 (MCP·CLI 필요) | a11y, devtools, lighthouse | ChromeDevTools/chrome-devtools-mcp |

## architecture

모듈 구조·코드베이스 아키텍처

| Skill | 용도 | 태그 | 출처 |
|---|---|---|---|
| [improve-codebase-architecture](architecture/improve-codebase-architecture/) | 모듈을 깊게 만들 기회를 찾아 HTML 리포트로 제시하고 하나씩 검토 | architecture | mattpocock/skills |
| [setup-ts-deep-modules](architecture/setup-ts-deep-modules/) | dependency-cruiser로 TS 패키지를 deep module 구조로 강제 | typescript, dependency-cruiser | mattpocock/skills |
| [domain-modeling](architecture/domain-modeling/) | 설계 중 용어를 따져 묻고 엣지 케이스를 만들어 GLOSSARY·결정 사항을 기록 | ddd, glossary | mattpocock/skills |
| [mcp-builder](architecture/mcp-builder/) | LLM이 외부 서비스를 쓰게 하는 MCP 서버 설계·구현 가이드 | mcp | anthropics/skills ⓐ |

## git-workflow

worktree, 브랜치 마무리

| Skill | 용도 | 태그 | 출처 |
|---|---|---|---|
| [finishing-a-development-branch](git-workflow/finishing-a-development-branch/) | 구현 완료 후 머지/PR/정리 등 통합 방식 결정 | git, merge, pr | obra/superpowers |
| [using-git-worktrees](git-workflow/using-git-worktrees/) | 기능 작업을 격리된 git worktree에서 시작 | git, worktree | obra/superpowers |

## security

보안 우선 구현 원칙

| Skill | 용도 | 태그 | 출처 |
|---|---|---|---|
| [security-and-hardening](security/security-and-hardening/) | 입력 검증·인증·비밀값 처리 등 보안 우선 구현 원칙 | security | addyosmani/agent-skills |
