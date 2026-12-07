<p align="center">
  <picture>
    <source media="(max-width: 600px)" srcset="./assets/profile-header-mobile.svg">
    <img src="./assets/profile-header.svg" width="100%" alt="조수연 · AI Agent Engineer · 에이전트 설계, 검증과 가드레일, 데이터 엔지니어링">
  </picture>
</p>

<p align="center">
  업무의 흐름을 이해하고, 지식과 도구를 연결해 AI 서비스를 만듭니다.
</p>

<p align="center">
  <a href="https://suyeonjo.github.io/"><img src="./assets/badges/portfolio.svg" width="156" height="38" alt="웹 포트폴리오 보기"></a>
  <a href="#user-content-대표-프로젝트"><img src="./assets/badges/projects.svg" width="144" height="38" alt="대표 프로젝트 보기"></a>
</p>

## 핵심 역량

직접 구현한 기술을 적용 프로젝트와 검증 결과로 연결했습니다.

<picture>
  <source media="(max-width: 600px)" srcset="./assets/capability-map-mobile.svg">
  <img src="./assets/capability-map.svg" width="100%" alt="3D 역량 지도. 에이전트 설계는 Amore-Fit과 AI TOP 100의 State·RAG·도구 호출에, 검증과 가드레일은 민원 검증·재시도와 상담 자체 평가에, 데이터 엔지니어링은 진행 중인 ReDay의 실시간 처리와 완료한 처리량 개선 실험에 연결됩니다.">
</picture>

<details>
  <summary>역량별 구현 근거 자세히 보기</summary>
  <ul>
    <li><b>에이전트 설계</b> · <a href="https://suyeonjo.github.io/#amore-fit">Amore-Fit</a>에서 요구사항과 의도를 State에 담고 RAG로 자료에 근거해 답하도록 구성했습니다. <a href="https://suyeonjo.github.io/#ai-top-100">AI TOP 100</a>에서는 조회·계산·접수 도구를 연결했습니다.</li>
    <li><b>검증과 가드레일</b> · <a href="https://suyeonjo.github.io/#my-town-report">우리동네 리포트</a>의 민원 검증·재생성과 <a href="https://suyeonjo.github.io/#gagegrim">가게그림</a>의 배치 명세 검증·재시도를 구현했습니다. AI TOP 100은 제출 직전 공개 사례 15건 자체 평가에서 14건 통과·1건 부분 통과를 확인했습니다.</li>
    <li><b>데이터 엔지니어링</b> · 진행 중인 ReDay에서 Kafka·PyFlink 실시간 스트림 처리와 저장소 정합성을 맡았습니다. 완료한 처리량 개선 실험에서 초당 1,577건에서 6,098건으로 높였습니다.</li>
  </ul>
</details>

## 대표 프로젝트

<table width="100%">
  <tr>
    <td align="center">
      <h3><a href="https://suyeonjo.github.io/#amore-fit">Amore-Fit ↗</a></h3>
      <p><b>마케터의 인플루언서 선정·협업 준비</b></p>
      <p>후보 선정 → 근거 대화 → 협업 문서 작성</p>
      <p><img src="./assets/badges/amore-result.svg" width="278" height="38" alt="우수상 · 전체 2위, AI 에이전트 제작 부문 1위"></p>
      <a href="https://suyeonjo.github.io/#amore-fit"><img src="./assets/projects/amore-fit-01.webp" width="100%" alt="Amore-Fit의 후보 선정, 근거 대화, 문서 작성 세 영역 화면"></a>
      <p><sub>2인 팀 프로젝트 · 서비스 화면</sub></p>
      <p align="left"><b>역할</b> · 서비스 기획, 에이전트 흐름 설계, State·RAG와 화면·서버 통합, 채널 적합도 계산, 배포.</p>
      <p align="left">마케터의 요구사항과 의도를 참조하며 작업을 이어가고, 자료를 근거로 답하도록 구성했습니다.</p>
      <p align="left"><code>LangGraph</code> <code>FastAPI</code> <code>React</code> <code>PostgreSQL</code> <code>GCP Cloud Run</code></p>
    </td>
  </tr>
</table>

<table width="100%">
  <tr>
    <td align="center">
      <h3><a href="https://suyeonjo.github.io/#ai-top-100">AI TOP 100 ↗</a></h3>
      <p><b>카카오톡 상담 에이전트</b></p>
      <p>업무 지식과 조회·계산·접수 도구를 연결한 상담</p>
      <p><img src="./assets/badges/top-result.svg" width="286" height="38" alt="제출 전 공개 사례 15건 자체 평가에서 14건 통과, 1건 부분 통과"></p>
      <p>
        <a href="https://suyeonjo.github.io/#ai-top-100"><img src="./assets/projects/ai-top-100-01.webp" width="43%" alt="같은 에이전트를 연습용 가상 매장에 연결한 카카오톡 인사·선택 화면"></a>
        <a href="https://suyeonjo.github.io/#ai-top-100"><img src="./assets/projects/ai-top-100-02.webp" width="43%" alt="연습용 가상 매장의 카카오톡 상품 조회 답변 화면"></a>
      </p>
      <p><sub>연습용 가상 매장에 같은 에이전트를 연결한 화면</sub></p>
      <p align="left"><b>역할</b> · 관계자 역할 챗봇과의 조사, 지식 정리, 도구 호출 에이전트, 자체 평가, 배포·운영.</p>
      <p align="left"><b>결과</b> · 제출 직전 자체 평가 14건 통과·1건 부분 통과. 심사 상담 30건, 콜백 <b>105/105 성공</b>.</p>
      <p align="left"><code>LangGraph</code> <code>Claude API</code> <code>FastAPI</code> <code>PostgreSQL</code> <code>AWS Lightsail</code></p>
    </td>
  </tr>
</table>

<table width="100%">
  <tr>
    <td align="center">
      <h3><a href="https://suyeonjo.github.io/#gagegrim">가게그림 ↗</a></h3>
      <p><b>3D 가게 설계·상권 분석 에이전트</b></p>
      <p>창업 아이디어 → 배치 명세 → 코드 검증 → 3D 초안</p>
      <p><img src="./assets/badges/gage-result.svg" width="270" height="38" alt="명세 검증·재시도 구조와 AWS Lightsail 배포"></p>
      <a href="https://suyeonjo.github.io/#gagegrim"><img src="./assets/projects/gagegrim-01.webp" width="100%" alt="배포 서버의 예시 가게 한술: 3D 가게 초안과 대화로 수정하는 화면"></a>
      <p align="left"><b>역할</b> · 기획부터 개발·배포까지 담당. AI가 명세를 작성하고 코드가 검사·계산하도록 도구 호출과 재시도 구조를 구현.</p>
      <p align="left"><b>검증</b> · 대회 후 같은 과제를 모델별 10회씩 비교했습니다. 두 모델 모두 같은 검사를 통과했고, Sonnet의 비용이 Opus보다 <b>약 49% 낮았습니다</b>.</p>
      <p align="left"><code>Claude API</code> <code>React / TypeScript</code> <code>three.js</code> <code>FastAPI</code> <code>Docker</code></p>
    </td>
  </tr>
</table>

## 수상

| 시기 | 수상 | 프로젝트 |
|---|---|---|
| 2026.02 | 아모레퍼시픽 AI Innovation Challenge **우수상** — 전체 2위·AI 에이전트 제작 부문 1위 | [Amore-Fit](https://suyeonjo.github.io/#amore-fit) |
| 2025.10 | AI 프론티어 해커톤 **대상** | [우리동네 리포트](https://suyeonjo.github.io/#my-town-report) |
| 2025.09 | 인공지능사관학교 6기 온라인 해커톤 **우수상** | [전남 축제 데이터 대시보드](https://suyeonjo.github.io/#festival) |

## 데이터 경험과 학습

- **ReDay · 진행 중** — Kafka·PyFlink 실시간 스트림 처리와 저장소 정합성을 담당했습니다. 완료한 처리량 개선 실험에서 **초당 1,577건 → 6,098건**을 확인했습니다.
- **SSAFY AI 챌린지** — 5-Fold 평가 기준 설계, OOF 평가와 최종 제출을 맡았습니다. Public Leaderboard **217팀 중 5위**를 기록했습니다.
- 현재 **SSAFY 16기 데이터 트랙**에서 학습과 프로젝트를 이어 가고 있습니다.

<details>
  <summary>GitHub 기여 기록 보기</summary>
  <p>GitHub 프로필에 공개된 기여 기록입니다.</p>
  <a href="https://github.com/suyeonJo">
    <img src="./assets/github-activity.svg" width="100%" alt="suyeonJo의 GitHub 프로필에 공개된 실제 기여 기록을 표시한 3D 활동 그래프">
  </a>
</details>

---

<p align="center">
  더 많은 프로젝트의 화면·설계·문제 해결 과정은 <a href="https://suyeonjo.github.io/"><b>웹 포트폴리오 ↗</b></a>에서 확인할 수 있습니다.
</p>
<p align="center">
  <sub>Layout inspired by <a href="https://github.com/strongsun806/celestial-github-profile">Celestial GitHub Profile</a> · <a href="./THIRD_PARTY_NOTICES.txt">Credits &amp; licenses</a></sub>
</p>
