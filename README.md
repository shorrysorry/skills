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
4. 해당 영역 README(`dev/README.md`, `non-dev/README.md`, `meta/README.md`)의 카테고리 표에 한 줄 추가 (새 카테고리면 표와 루트 "구조"에 함께 추가)

> 라이선스가 없는 원본은 복사하지 않고 `SOURCE.md`에 링크와 메모만 남긴다 (이 레포는 public).
> 원본을 고쳐 쓰고 싶으면 원본 폴더는 그대로 두고, 이름을 바꾼 사본을 `custom/` 아래에 만든다. 사본의 `SOURCE.md`에는 원본 링크와 바꾼 내용을 적는다 (Apache-2.0 원본은 변경 표시가 의무).

## 추적 전용 (watch)

사본을 두기엔 크거나 skill이 아닌 오픈소스는 사본 없이 `watch/<name>/SOURCE.md`만 두고 원본 갱신을 추적한다. 방식과 목록: [watch/README.md](watch/README.md)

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
| [spec-driven-development](dev/planning/spec-driven-development/) | 구현 전 스펙·결정 사항 정리 (평소 일하는 방식과 같은 방향) | Lv.1 | 개인 프로젝트 스펙 작성에 사용 후 기록 |

<sub>성숙도: Lv.1 수집 → Lv.2 커스터마이징 → Lv.3 리소스 결합 → Lv.4 검증 → Lv.5 자동화 → Lv.6 배포</sub>

## 목록

전체 목록은 영역별 README에 카테고리별로 나눠 둔다.

| 영역 | 내용 | 개수 |
|---|---|---|
| [dev/](dev/README.md) | 개발 작업 | 73 |
| [non-dev/](non-dev/README.md) | 문서·노트·생산성·한국어·마케팅 등 개발 외 업무와 일상 | 80 |
| [meta/](meta/README.md) | skill을 쓰거나 만들거나 관리 | 3 |
| [watch/](watch/README.md) | 사본 없이 추적만 하는 오픈소스 | 3 |
