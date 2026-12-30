<img src="./assets/banner.svg" width="100%" alt="이용범, Flutter · Android Developer" />

<br/>

<p align="center">
  Flutter와 Android 앱을 만드는 신입 개발자입니다.<br/>
  2인 팀으로 앱을 App Store와 Google Play에 출시해 운영하고 있습니다.<br/>
  문제가 생기면 실기기 로그에서 원인을 찾고, 고친 뒤 다시 실기기에서 확인합니다.
</p>

<br/>

<h3 align="center">🔍 Problem Solving 🔍</h3>

<p align="center">Swimming Starter를 개발하며 맡아서 해결한 문제입니다</p>

| 문제 | 원인을 찾고 고친 과정 |
| --- | --- |
| **화면이 꺼지면 워치의 출발 진동이 15~23초 늦음** | **원인** 실기기 로그에서 삼성 배터리 관리가 워치 앱을 멈추는 것을 확인. 포그라운드 서비스로는 해결되지 않음<br/>**해결** 출발 시각마다 AlarmManager가 앱을 깨우게 변경<br/>**결과** Galaxy Watch4 Classic 실기기 테스트에서 오차 0.04초 이내 (워치 앱은 개발 중) |
| **오랜만에 접속하면 강제로 로그아웃됨** | **원인** 여러 요청의 토큰이 동시에 만료되면 대기 목록이 꼬임<br/>**해결** 요청들이 토큰 갱신 하나를 함께 기다리고, 원래 요청을 한 번만 재시도하게 변경 |
| **푸시 알림이 오지 않거나 눌러도 해당 화면으로 가지 않음** | **원인** adb 로그에서 API 키 서명 제한에 따른 403 오류와, 앱이 새로 시작될 때 이동 정보가 사라지는 문제를 확인<br/>**해결** 두 문제를 고치고 10분 중복 방지를 추가 |

<p align="center"><sub>워치 앱 개발과 토큰 문제 수정에는 Claude Code를 함께 썼고, 결과는 실기기 로그로 검증했습니다.</sub></p>

<br/>

<h3 align="center">🛠️ Tech Stack 🛠️</h3>

<p align="center">
  <b>앱 개발에 주로 쓰는 기술</b><br/><br/>
  <img src="./assets/badge-flutter.svg" height="30" alt="Flutter" />
  <img src="./assets/badge-dart.svg" height="30" alt="Dart" />
  <img src="./assets/badge-kotlin.svg" height="30" alt="Kotlin" />
  <img src="./assets/badge-android.svg" height="30" alt="Android" />
  <img src="./assets/badge-compose.svg" height="30" alt="Jetpack Compose" />
  <img src="./assets/badge-firebase.svg" height="30" alt="Firebase" />
</p>

<p align="center">
  <b>함께 쓰는 서버 · 웹 · 도구</b><br/><br/>
  <img src="./assets/badge-java.svg" height="30" alt="Java" />
  <img src="./assets/badge-spring.svg" height="30" alt="Spring Boot" />
  <img src="./assets/badge-postgresql.svg" height="30" alt="PostgreSQL" />
  <img src="./assets/badge-aws.svg" height="30" alt="AWS" />
  <br/>
  <img src="./assets/badge-react.svg" height="30" alt="React" />
  <img src="./assets/badge-javascript.svg" height="30" alt="JavaScript" />
  <img src="./assets/badge-git.svg" height="30" alt="Git" />
  <img src="./assets/badge-claude.svg" height="30" alt="Claude Code" />
</p>

<p align="center">
  <b>다른 프로젝트에서 써 본 기술</b><br/><br/>
  <img src="./assets/badge-python.svg" height="30" alt="Python" />
  <img src="./assets/badge-django.svg" height="30" alt="Django" />
  <img src="./assets/badge-gemini.svg" height="30" alt="Gemini API" />
  <br/>
  <img src="./assets/badge-node.svg" height="30" alt="Node.js" />
  <img src="./assets/badge-express.svg" height="30" alt="Express" />
  <img src="./assets/badge-mysql.svg" height="30" alt="MySQL" />
  <img src="./assets/badge-mariadb.svg" height="30" alt="MariaDB" />
</p>

<br/>

<h3 align="center">📂 Projects 📂</h3>

<p align="center"><b>앱 프로젝트</b></p>

<p align="center">
  <a href="https://tar-rib-e2f.notion.site/43065b348d84800f88a7f84b4a47cc67"><img src="./assets/p-swim.svg" width="49%" alt="Swimming Starter: 관리자 웹 주 개발, 앱과 서버 공동 개발" /></a>
  <a href="https://tar-rib-e2f.notion.site/43065b348d84800f88a7f84b4a47cc67"><img src="./assets/p-sign.svg" width="49%" alt="수어 번역 안경: Android 앱 담당, 인식과 하드웨어는 팀원 담당, 경진대회 은상" /></a>
</p>

<p align="center">
  Swimming Starter는 <a href="https://apps.apple.com/kr/app/swimming-starter/id6753002033">App Store</a>와 <a href="https://play.google.com/store/apps/details?id=com.zalmuk.swim">Google Play</a>에서 확인할 수 있고, 저장소는 비공개입니다.
</p>

<p align="center"><b>그 밖의 프로젝트</b></p>

<p align="center">
  <a href="https://tar-rib-e2f.notion.site/43065b348d84800f88a7f84b4a47cc67"><img src="./assets/p-safety.svg" width="49%" alt="안전 진단 관리 시스템: 점검기관과 점검항목 담당, 점검일지 공동 개발" /></a>
  <a href="https://github.com/G-MainProject/3team"><img src="./assets/p-stock.svg" width="49%" alt="주가 이슈 트래커: 뉴스 감성 분석과 Gemini 분석 모듈 담당" /></a>
  <a href="https://github.com/achievebin/scenee"><img src="./assets/p-scenee.svg" width="49%" alt="Scenee: 1회용 토큰 비밀번호 재설정 담당" /></a>
  <a href="https://tar-rib-e2f.notion.site/43065b348d84800f88a7f84b4a47cc67"><img src="./assets/p-rpa.svg" width="49%" alt="RPA 업무 자동화: Brity RPA와 GPT API로 구현" /></a>
</p>

<br/>

<h3 align="center">🙋 Me 🙋</h3>

<p align="center">
  <a href="https://tar-rib-e2f.notion.site/43065b348d84800f88a7f84b4a47cc67"><img src="./assets/badge-notion.svg" height="30" alt="노션 포트폴리오" /></a>
  <a href="mailto:dldydqja369@gmail.com"><img src="./assets/badge-gmail.svg" height="30" alt="이메일 보내기" /></a>
</p>
