# 비개발 (non-dev)

문서·노트·생산성·마케팅 등 개발 외 업무와 일상에 쓰는 skill. 총 80개.

설치·추가·갱신 방법은 [루트 README](../README.md)를 따른다.

> **ⓐ 표시** — 출처 칸에 `ⓐ`가 붙은 skill은 Claude(Anthropic 제품)에 이미 내장된 skill의 공개 원본 사본이다. Claude를 쓰는 동안에는 내장 버전을 쓰면 되고, 이 사본은 Anthropic LLM을 쓰지 않게 될 때(Codex·Gemini 등 다른 에이전트)를 대비해 마련해 둔 것이다. 각 skill의 `SOURCE.md` 메모에도 같은 내용을 적었다.

## 카테고리

- [visualization](#visualization) (2) — 다이어그램, 차트 등 시각 산출물
- [output-style](#output-style) (1) — 에이전트 답변의 형식·말투
- [audio](#audio) (2) — 효과음·사운드트랙 생성과 오디오 청취·검증
- [documents](#documents) (5) — Word·PDF·Excel·PowerPoint 문서 작업과 테마
- [productivity](#productivity) (6) — 일정 준비·할 일·학습·사내 커뮤니케이션 등 개인 업무 루틴
- [korean](#korean) (4) — 한국어 맞춤법·문체와 국내 생활 정보 (nomadamas/k-skill)
- [notes](#notes) (7) — Obsidian 노트·Bases·Canvas·웹 클리핑 (obsidianmd 공식)
- [marketing](#marketing) (53) — SEO·전환율(CRO)·카피·분석·가격·런칭 등 마케팅 (한 묶음, product-marketing 기반)

## visualization

다이어그램, 차트 등 시각 산출물

| Skill | 용도 | 태그 | 출처 |
|---|---|---|---|
| [diagram-design](visualization/diagram-design/) | 아키텍처·시퀀스·ER부터 차트·여정 지도까지 정돈된 다이어그램을 HTML/SVG/PNG로 생성 (Mermaid·draw.io 등 가져오기) | diagram, chart, svg | cathrynlavery/diagram-design |
| [canvas-design](visualization/canvas-design/) | 포스터·표지 등 정적인 시각물(.png/.pdf) 디자인 | design, poster | anthropics/skills ⓐ |

## output-style

에이전트 답변의 형식·말투

| Skill | 용도 | 태그 | 출처 |
|---|---|---|---|
| [i-have-adhd](output-style/i-have-adhd/) | 답변을 다음 행동 먼저·번호 단계·서두/맺음말 없음 형태로 바꾸는 출력 스타일 (직접 호출) | output-style, productivity | ayghri/i-have-adhd |

## audio

효과음·사운드트랙 생성과 오디오 청취·검증

| Skill | 용도 | 태그 | 출처 |
|---|---|---|---|
| [earshot](audio/earshot/) | 문장으로 효과음(UI·foley·환경음·게임음)을 생성하고, 들을 수 없는 에이전트가 오디오를 듣고 판단 (earshot CLI 필요) | audio, sfx, cli | Leonxlnx/earshot |
| [real-sound](audio/real-sound/) | 코드로 만든 영상에 라이선스 확인된 실제 녹음으로 사운드트랙을 소싱·믹스·QA·마스터링 | audio, video, soundtrack | Leonxlnx/earshot |

## documents

Word·PDF·Excel·PowerPoint 문서 작업과 테마

| Skill | 용도 | 태그 | 출처 |
|---|---|---|---|
| [docx](documents/docx/) | Word(.docx) 문서 생성·편집·변경 추적·주석 | docx, office | anthropics/skills ⓐ |
| [pdf](documents/pdf/) | PDF 텍스트·표 추출, 병합·분할, 양식 채우기 | pdf | anthropics/skills ⓐ |
| [xlsx](documents/xlsx/) | 엑셀 수식·서식·재계산 검증을 포함한 스프레드시트 작업 | xlsx, office | anthropics/skills ⓐ |
| [pptx](documents/pptx/) | PowerPoint 슬라이드 생성·편집 | pptx, slides | anthropics/skills ⓐ |
| [theme-factory](documents/theme-factory/) | 슬라이드·문서·HTML에 적용할 프리셋 테마 10종 | theme, slides | anthropics/skills ⓐ |

## productivity

일정 준비·할 일·학습·사내 커뮤니케이션 등 개인 업무 루틴

| Skill | 용도 | 태그 | 출처 |
|---|---|---|---|
| [daily-prep](productivity/daily-prep/) | 다음 근무일의 회의·준비 항목·태스크를 준비 파일 하나로 정리 (Outlook/WorkIQ 기준) | routine, calendar | github/awesome-copilot |
| [knowledge-work-productivity](productivity/knowledge-work-productivity/) | `TASKS.md`·메모리·대시보드로 개인 업무 관리 (start/update 등 4개 묶음) | tasks, memory | anthropics/knowledge-work-plugins |
| [time-energy-management](productivity/time-energy-management/) | 에너지·집중·경계 설정 중심의 개인 생산성 관리 | productivity, focus | refoundai/lenny-skills |
| [internal-comms](productivity/internal-comms/) | 주간 업데이트(3P)·사내 뉴스레터·FAQ 등 사내 커뮤니케이션 작성 | writing, report | anthropics/skills ⓐ |
| [teach](productivity/teach/) | 학습 상태를 파일로 남겨 여러 세션에 걸쳐 한 주제를 배움 | learning | mattpocock/skills |
| [icm-architect](productivity/icm-architect/) | 업무 프로세스를 번호 폴더 + 마크다운 상태 파일(ICM 워크스페이스)로 설계·재정리 | agent-architecture, workspace | RinDig/icm-architect |

## korean

한국어 맞춤법·문체와 국내 생활 정보 (nomadamas/k-skill)

| Skill | 용도 | 태그 | 출처 |
|---|---|---|---|
| [korean-spell-check](korean/korean-spell-check/) | 한국어 맞춤법 검사 (변경점 위주 제안) | korean, writing | nomadamas/k-skill |
| [korean-humanizer](korean/korean-humanizer/) | 한국어 글에서 AI 티를 줄여 자연스럽게 다듬음 | korean, writing | nomadamas/k-skill |
| [korean-transit-route](korean/korean-transit-route/) | 국내 대중교통 경로 조회 | korean, daily | nomadamas/k-skill |
| [korean-holiday-calendar](korean/korean-holiday-calendar/) | 한국 공휴일 조회 | korean, calendar | nomadamas/k-skill |

## notes

Obsidian 노트·Bases·Canvas·웹 클리핑 (obsidianmd 공식)

| Skill | 용도 | 태그 | 출처 |
|---|---|---|---|
| [obsidian-markdown](notes/obsidian-markdown/) | Obsidian 문법(위키링크·임베드·콜아웃·속성)으로 노트 작성·편집 | obsidian, notes | obsidianmd/obsidian-skills |
| [obsidian-bases](notes/obsidian-bases/) | Obsidian Bases(.base) 뷰·필터·수식으로 노트를 DB처럼 정리 | obsidian, notes | obsidianmd/obsidian-skills |
| [obsidian-cli](notes/obsidian-cli/) | Obsidian CLI로 vault의 노트·태스크·속성 읽기·생성·검색 | obsidian, notes | obsidianmd/obsidian-skills |
| [json-canvas](notes/json-canvas/) | JSON Canvas(.canvas) 노드·엣지·그룹 편집 (마인드맵·플로우) | obsidian, notes | obsidianmd/obsidian-skills |
| [defuddle](notes/defuddle/) | 웹페이지 HTML을 깨끗한 Markdown으로 추출 (웹 클리핑) | obsidian, notes | obsidianmd/obsidian-skills |
| [knap](notes/knap/) | 템플릿과 JSON·CSV 데이터로 Markdown 노트 렌더링 (Knap CLI) | obsidian, notes | obsidianmd/obsidian-skills |
| [obsidian-headless](notes/obsidian-headless/) | 데스크톱 앱 없이 CLI(`ob`)로 vault 동기화·발행 | obsidian, notes | obsidianmd/obsidian-skills |

## marketing

SEO·전환율(CRO)·카피·분석·가격·런칭 등 마케팅 (한 묶음, product-marketing 기반)

| Skill | 용도 | 태그 | 출처 |
|---|---|---|---|
| [ab-testing](marketing/ab-testing/) | A/B 테스트 설계·실행·결과 판독 (유의성, 중단 시점, 승자 판정) | ab-test, experiment | coreyhaines31/marketingskills |
| [ad-creative](marketing/ad-creative/) | 광고 헤드라인·본문·변형안 작성과 어떤 광고·후크를 돌리고 끌지 판단 | ads, creative | coreyhaines31/marketingskills |
| [ads](marketing/ads/) | Google·Meta·LinkedIn 유료 광고 기획·운영·개선과 채널 선택 | ads, paid | coreyhaines31/marketingskills |
| [ai-seo](marketing/ai-seo/) | ChatGPT·Perplexity·AI Overviews 답변에 인용·추천되도록 콘텐츠 최적화 | seo, aeo | coreyhaines31/marketingskills |
| [analytics](marketing/analytics/) | 분석 도구 설정·감사, 지표 계산 검증, 이벤트 설계와 네이밍 | analytics, tracking | coreyhaines31/marketingskills |
| [aso](marketing/aso/) | App Store·Google Play 등록정보(제목·키워드·스크린샷) 최적화 | aso, mobile | coreyhaines31/marketingskills |
| [attribution](marketing/attribution/) | 어떤 마케팅이 매출을 만드는지 기여도 분석과 신뢰할 지표 판단 | attribution, analytics | coreyhaines31/marketingskills |
| [churn-prevention](marketing/churn-prevention/) | 해지 플로우·이탈 설문·리텐션 오퍼로 이탈 줄이기 | churn, retention | coreyhaines31/marketingskills |
| [co-marketing](marketing/co-marketing/) | 공동 마케팅 파트너 선정과 공동 캠페인 운영 | partnership | coreyhaines31/marketingskills |
| [cold-email](marketing/cold-email/) | B2B 콜드 아웃바운드 메일 작성·운영과 무응답 원인 진단 | email, outbound | coreyhaines31/marketingskills |
| [community-marketing](marketing/community-marketing/) | 온라인 커뮤니티 구축·성장과 운영 판단 | community | coreyhaines31/marketingskills |
| [competitor-profiling](marketing/competitor-profiling/) | 경쟁사를 날짜가 찍힌 프로필로 조사 (가격·주장·동향) | competitor, research | coreyhaines31/marketingskills |
| [competitors](marketing/competitors/) | "X vs Y"·"X 대안" 비교 페이지 작성·감사 | competitor, seo, page | coreyhaines31/marketingskills |
| [content-strategy](marketing/content-strategy/) | 토픽 클러스터 등 콘텐츠 계획과 우선순위 결정 | content, seo | coreyhaines31/marketingskills |
| [conversion-tracking](marketing/conversion-tracking/) | Google Ads·Meta·GA4·LinkedIn·TikTok 전환 추적 설정·감사·수정 (스니펫·스크립트 포함) | tracking, ga4, ads | coreyhaines31/marketingskills |
| [copy-editing](marketing/copy-editing/) | 기존 카피를 다시 쓰지 않고 다듬기·교정·갱신 | copy, editing | coreyhaines31/marketingskills |
| [copywriting](marketing/copywriting/) | 홈·랜딩·가격·기능 페이지 카피 작성과 헤드라인·메시지 선택 | copy, landing | coreyhaines31/marketingskills |
| [cro](marketing/cro/) | 페이지·폼 전환율 개선과 무엇부터 바꿀지 판단 | cro, conversion | coreyhaines31/marketingskills |
| [customer-research](marketing/customer-research/) | 고객 인터뷰·리뷰·피드백 수집·종합과 결론의 안전성 판단 | research, voc | coreyhaines31/marketingskills |
| [directory-submissions](marketing/directory-submissions/) | 스타트업·SaaS·AI·MCP·리뷰 디렉토리 등록 대상 선정과 제출 | directory, launch | coreyhaines31/marketingskills |
| [emails](marketing/emails/) | 웰컴·온보딩 등 자동 이메일 시퀀스 작성·개선 | email, lifecycle | coreyhaines31/marketingskills |
| [events](marketing/events/) | 웨비나·컨퍼런스·부스 등 이벤트 기획·참가 판단 | events | coreyhaines31/marketingskills |
| [free-tools](marketing/free-tools/) | 계산기·생성기 등 마케팅용 무료 도구 기획과 아이디어 선별 | free-tool, growth | coreyhaines31/marketingskills |
| [image](marketing/image/) | 블로그·소셜·광고용 마케팅 이미지 생성·편집·최적화와 방식 선택 | image, creative | coreyhaines31/marketingskills |
| [influencer-marketing](marketing/influencer-marketing/) | 크리에이터·인플루언서·앰배서더 협업 선정·보상·권리 판단 | influencer | coreyhaines31/marketingskills |
| [launch](marketing/launch/) | 제품·기능 런칭 계획, 준비도 점검, Product Hunt·베타 | launch, gtm | coreyhaines31/marketingskills |
| [lead-magnets](marketing/lead-magnets/) | 체크리스트·템플릿 등 리드 마그넷 기획과 게이팅·폼 필드 판단 | lead-gen | coreyhaines31/marketingskills |
| [link-building](marketing/link-building/) | 랭킹·AI 인용을 올리는 백링크·멘션 확보와 전략 안전성 판단 | seo, backlinks | coreyhaines31/marketingskills |
| [marketing-council](marketing/marketing-council/) | Seth Godin 등 유명 마케터 관점의 가상 자문단으로 의사결정 검토 | strategy, review | coreyhaines31/marketingskills |
| [marketing-ideas](marketing/marketing-ideas/) | 적은 예산으로 시도할 소프트웨어 제품 마케팅·그로스 아이디어 | ideas, growth | coreyhaines31/marketingskills |
| [marketing-loops](marketing/marketing-loops/) | 에이전트가 주기·트리거로 돌리는 반복 마케팅 점검 작업 설계 | automation, agent | coreyhaines31/marketingskills |
| [marketing-plan](marketing/marketing-plan/) | 클라이언트·자사 제품의 전체 마케팅·GTM 계획과 우선순위 | plan, gtm | coreyhaines31/marketingskills |
| [marketing-psychology](marketing/marketing-psychology/) | 구매 심리·행동경제학을 마케팅에 적용하고 설득 기법의 정직성 판단 | psychology | coreyhaines31/marketingskills |
| [offers](marketing/offers/) | 가치 스택·보너스·보증 등 오퍼 자체 설계와 정직한 긴급성 | offer, pricing | coreyhaines31/marketingskills |
| [onboarding](marketing/onboarding/) | 첫 사용 경험·활성화 개선과 첫 세션 설계 | onboarding, activation | coreyhaines31/marketingskills |
| [paywalls](marketing/paywalls/) | 인앱 페이월·업그레이드 시점 설계와 무료 사용자 결제 요청 강도 | paywall, monetization | coreyhaines31/marketingskills |
| [popups](marketing/popups/) | 팝업·모달·슬라이드인·배너 설계와 노출 시점 판단 | popup, modal, cro | coreyhaines31/marketingskills |
| [pricing](marketing/pricing/) | 가격·패키징·티어 설계, 가격 인상과 기존 고객 이전 | pricing | coreyhaines31/marketingskills |
| [product-marketing](marketing/product-marketing/) | 제품·고객·포지셔닝 컨텍스트 문서(.agents/product-marketing.md) 작성 — 다른 skill 전부가 먼저 읽는 기반 | positioning, context | coreyhaines31/marketingskills |
| [programmatic-seo](marketing/programmatic-seo/) | 템플릿·데이터로 SEO 페이지 대량 생성과 thin content 위험 판단 | seo, pseo | coreyhaines31/marketingskills |
| [prospecting](marketing/prospecting/) | 아웃바운드 대상 발굴·자격 판정과 구매 시그널 우선순위 | outbound, sales | coreyhaines31/marketingskills |
| [public-relations](marketing/public-relations/) | 언론 피치·기자 대응·위기 대응 등 PR | pr, media | coreyhaines31/marketingskills |
| [referrals](marketing/referrals/) | 추천·제휴 프로그램과 입소문 루프 설계, 보상 수준 | referral, affiliate | coreyhaines31/marketingskills |
| [reverse-engineer-marketing](marketing/reverse-engineer-marketing/) | 타사가 어떻게 성장했는지 날짜별 행보로 역추적하고 따라할 것 선별 | competitor, research | coreyhaines31/marketingskills |
| [revops](marketing/revops/) | 리드 라이프사이클·영업 이관 기준 등 레비뉴 오퍼레이션 설계 | revops, sales | coreyhaines31/marketingskills |
| [sales-enablement](marketing/sales-enablement/) | 세일즈 덱·원페이저·반론 대응 등 영업 자료 작성 | sales, collateral | coreyhaines31/marketingskills |
| [schema](marketing/schema/) | JSON-LD 구조화 데이터 추가·수정·검증과 타입 선택 | seo, schema, json-ld | coreyhaines31/marketingskills |
| [seo-audit](marketing/seo-audit/) | SEO 진단·감사 (트래픽 하락, 랭킹 실패, canonical·hreflang·리다이렉트) | seo, audit | coreyhaines31/marketingskills |
| [signup](marketing/signup/) | 가입·회원등록·체험 시작 플로우의 필드·단계 축소와 카드 요구 판단 | signup, cro | coreyhaines31/marketingskills |
| [site-architecture](marketing/site-architecture/) | 웹사이트 페이지 구조·내비게이션·URL 구조 설계와 재구성 | ia, seo, site | coreyhaines31/marketingskills |
| [sms](marketing/sms/) | SMS·MMS·WhatsApp 마케팅 메시지 작성과 허용 여부 판단 | sms, messaging | coreyhaines31/marketingskills |
| [social](marketing/social/) | LinkedIn·X·Instagram·TikTok 오가닉 소셜 콘텐츠 기획·작성 | social, content | coreyhaines31/marketingskills |
| [video](marketing/video/) | AI 도구·코드로 마케팅 영상 제작과 방식(화면녹화·아바타·생성·템플릿) 선택 | video, creative | coreyhaines31/marketingskills |
