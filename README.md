<img src="./assets/header.svg" width="100%" alt="이용범, Flutter · Android 개발자. 수영 훈련 앱을 2인 팀으로 만들어 App Store와 Google Play에 출시하고 운영합니다. 가입자 127명." />

<p align="center">
  <a href="https://apps.apple.com/kr/app/swimming-starter/id6753002033"><img src="./assets/btn-appstore.svg" width="24%" alt="App Store에서 보기" /></a>
  <a href="https://play.google.com/store/apps/details?id=com.zalmuk.swim"><img src="./assets/btn-play.svg" width="24%" alt="Google Play에서 보기" /></a>
  <a href="https://tar-rib-e2f.notion.site/43065b348d84800f88a7f84b4a47cc67"><img src="./assets/btn-notion.svg" width="24%" alt="노션 포트폴리오" /></a>
  <a href="mailto:dldydqja369@gmail.com"><img src="./assets/btn-mail.svg" width="24%" alt="이메일 보내기" /></a>
</p>

## Swimming Starter

수영 인터벌 훈련 타이머와 커뮤니티를 담은 앱입니다. 2025년 12월부터 2인 팀으로 개발해 운영하고 있습니다. 저장소는 비공개입니다.

| 역할 | 맡은 일 |
| --- | --- |
| **Flutter 앱**<br/>공동 개발 | 출석 체크, 영어 지원, FCM 푸시, 구독 결제와 광고 연동, 스토어 심사 대응 |
| **관리자 웹**<br/>주 개발 | React로 가입 추이, 구독 · 광고 매출, 신고 관리 화면 개발 |
| **API 서버**<br/>공동 개발 | Spring Boot로 관리자 · 출석 · 푸시 API 개발 |
| **갤럭시 워치 앱**<br/>개발 중 | Kotlin · Compose, 심박 · 칼로리 · 거리를 휴대폰을 거쳐 서버에 저장 |

### 해결한 문제

<img src="./assets/watch.svg" width="100%" alt="화면이 꺼진 워치의 출발 진동 지연을 15~23초에서 0.04초 이내로 줄임. 개발 중인 앱의 실기기 테스트 결과." />

- **오랜만에 접속하면 로그아웃되던 문제**: 동시에 만료된 요청들이 토큰 갱신 하나를 함께 기다리고, 원래 요청을 한 번만 재시도하게 바꿨습니다.
- **정지한 계정이 앱을 계속 쓰던 보안 결함**: 로그인, 토큰 갱신, 모든 API 요청의 세 단계에서 차단했습니다.
- **푸시 알림이 오지 않던 문제**: adb 로그에서 API 키 서명 제한에 따른 403 오류를 찾아 해결했습니다.

## 다른 프로젝트

<p>
  <a href="https://tar-rib-e2f.notion.site/43065b348d84800f88a7f84b4a47cc67"><img src="./assets/p-sign.svg" width="49%" alt="수어 번역 안경: Android 앱 개발, AI 활용 우수사례 경진대회 은상" /></a>
  <a href="https://github.com/G-MainProject/3team"><img src="./assets/p-stock.svg" width="49%" alt="주가 이슈 트래커: 뉴스 감성 분석, 키워드 추출, Gemini 분석 모듈" /></a>
</p>
<p>
  <a href="https://tar-rib-e2f.notion.site/43065b348d84800f88a7f84b4a47cc67"><img src="./assets/p-safety.svg" width="49%" alt="안전 진단 관리 시스템: 점검기관 · 점검항목 담당, 점검일지 공동 개발" /></a>
  <a href="https://github.com/achievebin/scenee"><img src="./assets/p-scenee.svg" width="49%" alt="Scenee: 1회용 토큰 비밀번호 재설정, bcrypt 비밀번호 저장" /></a>
</p>

연습 저장소: [pro](https://github.com/YouDownForTonkatsu/pro) (Django 회원 관리 대시보드와 게시판), [demo](https://github.com/YouDownForTonkatsu/demo) (Spring Boot · MyBatis CRUD)

## 기술

<img src="./assets/stack.svg" width="100%" alt="앱과 워치: Flutter, Riverpod, Kotlin, Compose for Wear OS. 서버: Spring Boot, PostgreSQL, MySQL, Node.js, Django. 웹과 연동: React, FCM, RevenueCat, AdMob, Gemini API. 운영: AWS EC2 · S3, adb, Git, Claude Code" />

## 이력

| 기간 | 내용 |
| --- | --- |
| 2025.12 ~ 현재 | Swimming Starter 개발 · 운영 |
| 2025.04 ~ 2025.10 | 글로벌아카데미 차세대 AI 예측 Solution 개발 과정 |
| 2025.02 | 연성대학교 정보통신과 졸업 |
| 2024.12 | AI 활용 우수사례 경진대회 은상 (수어 번역 안경) |
