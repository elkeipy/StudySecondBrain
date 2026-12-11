# StudySecondBrain

공부한 내용을 **interactive HTML**로 쌓아두고, GitHub Pages 등으로 어디서나 온라인 접속해서 보는 개인 지식 저장소.

## 핵심 규칙: "X 설명해줘" → 자동으로 시각화 HTML 생성

사용자가 `<주제> 설명해줘` (또는 개념/사용법/비교 등 학습성 질문)라고 하면, 별도 지시가 없어도 항상 아래를 수행한다.

1. **카테고리/주제 폴더 생성** – `<카테고리>/<주제>/` 2단계 구조로 만든다.
   - 카테고리와 주제 모두 영문 소문자 kebab-case (예: `messaging/rabbitmq`, `database/mysql-index`, `network/http-caching`). 한글 주제도 영문 슬러그로.
   - 카테고리는 기존 폴더 중 알맞은 것을 우선 재사용하고, 없을 때만 새로 만든다. (예: messaging, database, network, devops, language, architecture, os, security, ai …)
   - 이미 있는 주제 폴더면 새로 만들지 말고 기존 폴더에 페이지를 추가/갱신한다.
2. **`<카테고리>/<주제>/index.html` 작성** – 해당 주제의 메인 페이지.
   - 내용이 크면 하위 주제를 별도 파일로 분리(`architecture.html`, `usage.html` …)하고 `index.html`에서 링크.
3. **루트 `index.html`(목차)에 항목 추가** – 새 주제 카드/링크를 반드시 갱신한다. 카드에 카테고리를 표시하고 `data-tags`에 카테고리명을 넣는다.
4. 사용자가 요청하지 않아도 채팅에 장황한 설명을 쓰지 말고 **내용은 HTML에 담고**, 채팅에는 생성 경로와 핵심 요약 1~3줄만 남긴다.

## HTML 작성 기준 (visualize + interactive + detailed)

- **단일 파일 자급자족**: CSS/JS는 인라인. 외부 CDN/폰트/이미지 의존 금지 (오프라인·Pages 어디서나 동작). 다이어그램은 인라인 SVG 또는 Canvas.
- **인터랙티브 필수**: 단순 텍스트 나열 금지. 예) 클릭/호버로 단계 설명, 메시지 흐름 애니메이션, 슬라이더·토글로 파라미터 변경, 시뮬레이터, 퀴즈/접기·펼치기, 코드 탭 전환.
- **디테일하게**: 개념 → 왜 필요한가 → 구조/동작 원리 → 실전 사용법(코드 예제) → 흔한 함정/Best practice → 비교(대안 기술) → 요약/체크리스트 순서를 기본 골격으로 한다.
- 코드 예제는 복사 가능하게(복사 버튼), 실행 결과/출력 예시도 함께.
- 반응형(모바일에서도 읽기 좋게), 다크/라이트 모두 가독성 확보(`prefers-color-scheme`), 한국어 작성(기술 용어는 영문 병기).
- 각 페이지 상단에 `← 목차` 링크(주제 폴더 기준 `../../index.html`), `<title>`·`<meta charset="utf-8">`·viewport 지정.
- 페이지 하단에 작성일과 참고 출처(공식 문서 등) 표기. 불확실한 내용은 추측하지 말고 확인 후 작성.

## 폴더 구조

```
/
├─ index.html          # 전체 목차 (주제 추가 시 항상 갱신)
├─ CLAUDE.md
├─ messaging/                # 카테고리
│  └─ rabbitmq/              # 주제
│     ├─ index.html          # 메인
│     └─ ...                 # 필요 시 하위 페이지
└─ <category>/<topic>/
```

## 배포

- GitHub 공개 저장소 `elkeipy/StudySecondBrain` + GitHub Pages(`master` 브랜치 루트)로 서빙. 푸시하면 반영된다.
- 모든 링크는 **상대 경로**를 쓴다 (Pages가 `/StudySecondBrain/` 하위 경로에서 서빙되므로 `/`로 시작하는 절대경로 금지).

## Git 규칙

- 주제 하나 추가/수정 = 커밋 하나. 메시지 예: `add: rabbitmq 개념/사용법 시각화`, `update: kafka 파티션 섹션 보강`.
- 커밋·푸시는 사용자가 요청할 때만 수행한다.
- **`배포해줘`** 라고 하면: 변경 사항을 위 형식의 메시지로 커밋 → `master`에 푸시 → GitHub Pages로 웹에서 접속 가능하게 한다.
  - 푸시 후 `gh api repos/elkeipy/StudySecondBrain/pages/builds/latest`로 빌드 상태를 확인하고, 완료되면 해당 페이지의 URL(`https://elkeipy.github.io/StudySecondBrain/<카테고리>/<주제>/`)을 알려준다.
  - 커밋할 변경이 없으면 그렇게 알리고, 빌드 상태만 확인한다.
