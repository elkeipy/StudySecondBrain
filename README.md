# 🧠 Study Second Brain

공부한 내용을 **인터랙티브 HTML**로 정리해 쌓아두는 개인 지식 저장소입니다.
GitHub Pages로 배포되어 어디서나 브라우저로 볼 수 있습니다.

🔗 **https://elkeipy.github.io/StudySecondBrain/**

## 특징

- 주제마다 시뮬레이터·애니메이션·퀴즈가 들어간 **단일 HTML 파일** (외부 CDN 의존 없음)
- `카테고리/주제/index.html` 2단계 폴더 구조
- 루트 `index.html`에서 전체 주제 검색
- 다크/라이트 모드, 모바일 대응

## 주제 목록

| 카테고리 | 주제 | 내용 |
|---|---|---|
| messaging | [RabbitMQ](messaging/rabbitmq/index.html) | 개념, Exchange 라우팅·ack 시뮬레이터, 패턴, 코드 예제 |
| database | [Redis](database/redis/index.html) | 자료구조 실습 터미널, 영속성·eviction 시뮬레이터, 캐시 전략, 클러스터 슬롯 계산기 |

> 새 주제를 추가하면 이 표와 루트 `index.html`을 함께 갱신합니다.

## 폴더 구조

```
/
├─ index.html              # 전체 목차
├─ CLAUDE.md               # Claude Code 작업 규칙
├─ README.md
└─ <category>/<topic>/
   └─ index.html           # 주제 페이지 (필요 시 하위 페이지 추가)
```

## 새 주제 추가하기

Claude Code에게 요청하면 됩니다.

```
Kafka의 개념, 사용법 등을 설명해줘
```

`CLAUDE.md`의 규칙에 따라 카테고리/주제 폴더와 HTML을 만들고 목차를 갱신합니다.
직접 추가할 때는 `<category>/<topic>/index.html`을 만들고 루트 `index.html`에 카드를 넣으면 됩니다.

## 로컬에서 보기

빌드가 필요 없습니다. `index.html`을 브라우저로 열거나 간단한 서버를 띄웁니다.

```powershell
python -m http.server 8000
```

## 배포

`master` 브랜치에 푸시하면 GitHub Pages가 자동으로 반영합니다 (설정: master / 루트).
