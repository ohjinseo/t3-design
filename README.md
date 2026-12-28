# t3-design

코드 편집기, 로그 뷰어, 운영 도구 같은 데스크톱 작업 공간을 설계하는 Codex 스킬입니다. [T3 Code](https://github.com/pingdotgg/t3code)의 공개 소스에서 확인한 다크 테마와 조작 규격을 활용합니다. 독립 프로젝트입니다.

## 설치

Codex에서 다음과 같이 요청하세요.

```
$skill-installer https://github.com/ohjinseo/t3-design/tree/main/skills/t3-design
```

또는 저장소를 복제한 뒤 skills/t3-design 폴더를 ~/.codex/skills 아래에 복사합니다. 기존 설치가 있다면 먼저 변경 사항을 비교하세요.

## 사용

- `$t3-design 배포 실패를 조사하는 앱 시안을 만들어줘. 서비스별로 묶고 실패한 단계와 로그를 연결해줘.`
- `$t3-design 기존 레이아웃을 유지하면서 검색창과 테이블 선택 상태만 다듬어줘.`
- `$t3-design 키보드로 작업을 끝낼 수 있는지 검수해줘. 파일은 수정하지 마.`

## 오프라인 예제

저장소 루트에서 아래 명령을 실행하고 생성한 HTML을 엽니다. Python 3.9 이상만 필요합니다.

```sh
python3 skills/t3-design/scripts/preview.py --title "Release Desk" --output demo.html
```

예제는 탐색, 목록 필터, 상세 탭, 명령 검색, 키보드 이동을 지원합니다. 실제 프로젝트에서는 예제 데이터를 교체하고 도메인에 맞춰 작업 흐름을 바꾸세요. 검증한 소스 위치와 디자인 선택은 [시스템 문서](skills/t3-design/references/system.md)에 있습니다.
