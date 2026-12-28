# Sa2web 빠른 시작 및 실전 가이드 제2판

[2번 출간](index.qmd)에서 시작하여 고객 서비스 액세스 주문 시스템을 사용하여 배포, 권한, 감사, 자동화 및 AI 에이전트 협력을 학습합니다. 책에서 일반 사용자와 그룹 외부 사용자에 대한 통제 테스트를 제공하여 액세스 권한을 취소하는 방법과 연습 복구를 설명합니다.

## 책과 함께 연습

[주문 문의 연습 페이지](labs/orders.html)을 열고 각각 A100, B200, Z999을 문의하십시오. 페이지들은 단지 허위 데이터를 사용해서 새로워지는 초안을 비어 놓습니다. Sa2web의 기록, AI 에이전트 또는 웹사이트 구성 기능을 사용하려면 [독서](index.qmd)을 클릭하여 브라우저 시스템으로 접근 가능한 테스트 사이트에 올려주십시오.

[경험평가를 배우는 방법](REVIEW.md)장별 심사결과와 심사 추천을 기록합니다.

## 경로를 읽어보세요

| 일부 | 제1장 | 실제 임무 |
|---|---|---|
| 배포와 업무 접속 | 1–7 | [Sa2web 설치](chapters/01-install-deploy.qmd), Keeper 연결, 계정과 워크스페이스 할당 |
| 접속 보호 및 사이트 설정 | 8–13 | 주소 보호, 워터마크, [녹화 검색](chapters/10-record-replay.qmd), MCP 및 플러그인 설정 |
| 개발 참고 자료 및 인증 | 14–15 | [스크립트 API 조회](chapters/14-script-api.qmd) 및 패스키 검증 |
| 네트워크, 데이터 보호 및 협업 | 16–18 | 프록시 확인, [DLP 테스트](chapters/17-dlp.qmd), 채팅 및 기기 알림 활성화 |
| 자동화 및 에이전트 | 19–22 | [워크플로 녹화](chapters/19-workflow.qmd), 모델 연결, 지식 기반 참조, [여러 사이트 결과 검증](chapters/22-webagents.qmd) |
| 운영 및 부록 | 23장 및 부록 | [백업, 복구 및 업그레이드](chapters/23-operations.qmd), 문제 해결 및 용어 확인 |

초판 독자는 설치 경로와 Keeper 포트를 확인하세요. 새 배포의 기본 포트는 `6061`입니다. Linux amd64/arm64, macOS, Windows WSL2 요구 사항은 1장을 참고하세요.

## 검증 및 빌드

`ko/`에서 다음 명령을 실행하세요. Quarto가 HTML, PDF, DOCX, EPUB을 `_book/`에 저장합니다. PDF에는 XeLaTeX, xeCJK, fvextra, Noto Sans, Noto Sans Mono, Noto Sans CJK KR이 필요합니다.

```bash
bash scripts/render.sh
```

웹페이지만 생성하면 `quarto render --to html`을 실행할 수 있다. 예시로 구성하고 이미 있는 포맷을 유지하면 명령에 `--no-clean`를 추가한다. 현지 미리보기에서는 `quarto preview`를 사용합니다.

## 자료 자료

공식 및 신규 버전의 시트라인은 [Sa2web 공식 중국 문헌](https://www.sa2web.com/docs/zh/)에서 선택되었으며 연습 단계에 따라 재구성되었습니다. 관리 엔드 및 브라우저 시스템에서 소스 코드 검증 범위를 참조 [기록 개정](CHANGELOG.md). `images/` 및 `images/v2/`에 저장된 사진들은 인접한 소스 코드 저장소를 구축하지 않고 있습니다.
