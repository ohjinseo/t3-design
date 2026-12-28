# t3-design

코드 편집기, 로그 뷰어, 운영 도구 같은 데스크톱 작업 공간을 설계하는 여러 코딩 에이전트에서 공유하는 Agent Skill입니다. [T3 Code](https://github.com/pingdotgg/t3code)의 공개 소스에서 확인한 다크 테마와 조작 규격을 활용합니다. 독립 프로젝트입니다.

## 에이전트별 설치

[공통 SKILL.md](skills/t3-design/SKILL.md)와 같은 폴더의 assets, references, scripts를 함께 설치합니다. agents/openai.yaml은 선택적인 Codex 표시 정보입니다. 다른 호스트에서도 동일한 SKILL.md를 읽습니다.

|에이전트와 공식 문서|프로젝트 설치 경로|사용 또는 확인|
|---|---|---|
|[Codex](https://developers.openai.com/codex/skills/)|`.agents/skills/t3-design`|`$t3-design` 또는 `/skills`|
|[Claude Code](https://code.claude.com/docs/en/skills)|`.claude/skills/t3-design`|`/t3-design`|
|[Cursor](https://cursor.com/docs/skills)|`.cursor/skills/t3-design`|Agent의 슬래시 메뉴에서 t3-design 검색|
|[Gemini CLI](https://geminicli.com/docs/cli/using-agent-skills/)|`.gemini/skills/t3-design`|`/skills reload` 후 `/skills list`|
|[OpenCode](https://opencode.ai/docs/skills/)|`.opencode/skills/t3-design`|에이전트에게 t3-design 스킬을 사용하도록 요청|

적용하려는 프로젝트 루트에서 아래 명령을 실행하세요. 첫 줄을 표의 원하는 경로로 바꾸면 됩니다. 같은 에이전트가 여러 경로를 읽을 때는 중복 설치를 피하세요.

```sh
dest=.agents/skills/t3-design
tmp=$(mktemp -d)
git clone --depth=1 https://github.com/ohjinseo/t3-design.git "$tmp/repo" &&
  mkdir -p "$(dirname "$dest")" &&
  mkdir "$dest" &&
  cp -R "$tmp/repo/skills/t3-design/." "$dest/"
```

기존 폴더가 있으면 복사 전에 중단합니다. 설치 후 새 세션에서 확인하세요. 자동 검색을 지원하지 않는 도구에서는 설치한 SKILL.md 경로를 명시하고 해당 폴더를 기준으로 참조하도록 요청하세요.

Codex 전역 설치는 `$skill-installer https://github.com/ohjinseo/t3-design/tree/main/skills/t3-design`으로도 가능합니다.

## 사용

- `t3-design 스킬로 배포 실패를 조사하는 앱 시안을 만들어줘. 서비스별로 묶고 실패한 단계와 로그를 연결해줘.`
- `t3-design 스킬로 기존 레이아웃을 유지하면서 검색창과 테이블 선택 상태만 다듬어줘.`
- `t3-design 스킬로 키보드로 작업을 끝낼 수 있는지 검수해줘. 파일은 수정하지 마.`

## 오프라인 예제

저장소 루트에서 아래 명령을 실행하고 생성한 HTML을 엽니다. Python 3.9 이상만 필요합니다.

```sh
python3 skills/t3-design/scripts/preview.py --title "Release Desk" --output demo.html
```

예제는 탐색, 목록 필터, 상세 탭, 명령 검색, 키보드 이동을 지원합니다. 실제 프로젝트에서는 예제 데이터를 교체하고 도메인에 맞춰 작업 흐름을 바꾸세요. 검증한 소스 위치와 디자인 선택은 [시스템 문서](skills/t3-design/references/system.md)에 있습니다.
