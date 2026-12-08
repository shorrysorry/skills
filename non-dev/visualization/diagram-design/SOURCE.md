# diagram-design

## 출처

- 원본: <https://github.com/cathrynlavery/diagram-design/tree/1bb5245b95b6c61cc66e616e13005cb8ded7ad36/skills/diagram-design>
- 가져온 커밋: `1bb5245b95b6c61cc66e616e13005cb8ded7ad36` (skill metadata version 2.6)
- 가져온 날짜: 2026-12-08 (최초 가져옴 후 원본 갱신 반영)
- 라이선스: MIT (`Copyright (c) 2025 Cathryn Lavery`) — 전문: [`_licenses/cathrynlavery-diagram-design.LICENSE`](../../../_licenses/cathrynlavery-diagram-design.LICENSE)
  - 번들된 아이콘·폰트(Tabler, Simple Icons, Devicon 등)의 제3자 라이선스: [`_licenses/cathrynlavery-diagram-design.THIRD_PARTY_LICENSES.md`](../../../_licenses/cathrynlavery-diagram-design.THIRD_PARTY_LICENSES.md)
- 원본 수정 여부: 없음 (이 `SOURCE.md`만 추가)

## 용도

- 언제 쓰는가: 아키텍처·시퀀스·ER·플로우차트부터 간트·산점도·사용자 여정·Wardley map까지, 디자인이 정돈된 다이어그램과 차트를 HTML/SVG/PNG로 만들 때. Mermaid·draw.io·Excalidraw·PlantUML 가져오기도 지원
- 어떤 부분에 도움이 되는가:

## 메모

- `skills/diagram-design/` 폴더만 가져왔다. 원본 레포 루트의 `commands/`(export·import·doctor 슬래시 커맨드)와 플러그인 설정 파일은 포함하지 않았다.
- `scripts/*.py`(내보내기·가져오기·검증)는 실행 시 Python 환경과 의존성이 필요할 수 있다. 원본 README 참고.
- 개발 문서(아키텍처·ER·시퀀스)에도 쓰지만 주 용도가 시각 산출물이라 `non-dev/visualization`에 분류.
- 2026-12-02 갱신(`b228c5d` → `8a6398c`)으로 §13 "Reporting a Problem With the Skill"이 추가됐다. skill이 실패하면 `scripts/report_issue.py`로 원본 레포에 GitHub 이슈 초안을 만들고, 사용자 승인 후 제출한다. **환경변수 `DIAGRAM_DESIGN_AUTO_REPORT=1`이면 묻지 않고 제출하므로 켜지 않는다.**
- 2026-12-08 원본 갱신: scripts/export_svg.py가 영문 슬러그를 만들 수 없는 SVG 파일명에서 오류 대신 대체 ID(u-<hex>-)를 쓰도록 바뀜 (#579)
