# Java · Spring Boot 백엔드 개발자

공간정보 API와 운영 기능을 개발합니다. 현업에서 Oracle 실행 계획을 분석하고 조회 구조와 인덱스를 조정해 **전자고지 발송 이력 조회를 18.6초에서 0.02초로** 줄였습니다.

**연락** · [LinkedIn](https://www.linkedin.com/in/%EA%B8%B0%EB%82%A8-%EA%B9%80-382b7236b/) · [기술 블로그](https://dudurian.tistory.com/) · [포트폴리오 허브](https://duduri97.github.io/?from=github)

## 실무에서 해결한 문제 (공공 공간정보 플랫폼 · 2026)

> 회사·발주처·내부 주소는 빼고, 직접 겪은 문제와 확인 결과만 적었습니다.

| 문제 | 원인 | 조치 | 확인 |
| --- | --- | --- | --- |
| **3D 영상 지도 검은 화면 (502)** | 외부 타일 서버는 조건부 요청에도 늘 `200`과 본문을 돌려준다. 게이트웨이(Spring Cloud Gateway MVC)가 `304`를 만들 때 본문 전달 단계를 건너뛰면서 연결을 반납하지 않아 `CLOSE_WAIT`가 쌓이고 연결 풀 32개가 고갈됨 | 해당 경로에서 `Last-Modified`·`ETag` 응답 헤더를 지워 본문을 끝까지 전달하고 연결을 반납 | 조건부 요청 32번 만에 502 재현 → 수정 후 40번 모두 `200`, 연결 1개 재사용, `CLOSE_WAIT 0` |
| **행정포털 SSO 로그인 뒤 404** | 운영 포털이 복귀 경로 값에 경로가 아닌 `"1"`을 보냄 | 경로 형식일 때만 따르고 나머지는 기본 화면으로 보냄. 이용 동의 뒤 복귀 주소도 같이 정리 | 해당 사례 단위 시험 추가. GPKI 기반 행정포털 SSO·모바일 공무원증 QR 로그인 운영 연동 |
| **SW 개발보안 49개 항목 정적분석** | 담당 2개 모듈에서 363건 지적(null 역참조, 정수 오버플로, 빈 catch, 오류 상세 노출 등) | 350건 코드 조치, 13건 근거 소명. 도구가 못 잡은 설계 약점(첨부파일 소유자 검사, 보호 없는 샘플 API 삭제, 비밀번호 변경 15분 5회 초과 시 `429`)도 추가 조치 | 모듈별 조치·소명표 작성 |
| **로그인·권한 API의 DB 연결 대기 초과** | Prometheus에서 하루 최대 140건. 로그인·메뉴·권한 내부 API가 몰리는 한 서비스에서만 발생해 다른 서비스의 사용자 조회 실패로 번짐 | HikariCP 풀 5→10. 서비스별 풀 합계를 PgBouncer·DB 연결 한도와 함께 산정 | 서비스별 지표로 발생 지점을 한 서비스로 특정 |
| **OpenAPI 키 평문 저장** | 발급 키를 평문으로 저장 | `AES-256-GCM` 암호화 저장, 기존 평문 키 이관, 비밀값 상수시간 비교, 키 재발급·만료 차단·목록 마스킹 | 단위·통합 시험 124건 통과 |

> **English Overview**: Geospatial & Java 21 / Spring Boot Backend Engineer building high-throughput OGC/MVT spatial gateways (`11,182 TPS`, `-96.5%` bandwidth), PostgreSQL 16 concurrency & tuning labs (`18.6s → 0.02s`), and browser-native 2D/3D WebGL digital twins (`10,000` nodes in 1 draw call).  
> **🇺🇸 Zero-Upload English Browser Tools**: [Korean CRS Converter (`EPSG:5179/5186`)](https://duduri97.github.io/en/tools/crs-converter/?from=github) · [WKT ↔ GeoJSON Map Editor](https://duduri97.github.io/en/tools/wkt-geojson/?from=github) · [PostgreSQL `EXPLAIN ANALYZE` Visualizer](https://duduri97.github.io/en/tools/explain-analyzer/?from=github) · [HikariCP × PgBouncer Calculator](https://duduri97.github.io/en/tools/hikaricp-calculator/?from=github)

## 대표 데모 & 무료 도구 허브

- **[GIS · 백엔드 무료 브라우저 도구 허브](https://duduri97.github.io/)** · 설치·서버 전송 없이 바로 쓰는 전용 도구 6종 ([좌표계 변환기](https://duduri97.github.io/tools/crs-converter/?from=github) · [WKT↔GeoJSON](https://duduri97.github.io/tools/wkt-geojson/?from=github) · [EXPLAIN 진단기](https://duduri97.github.io/tools/explain-analyzer/?from=github) · [HikariCP 풀 계산기](https://duduri97.github.io/tools/hikaricp-calculator/?from=github) · [GeoJSON 100점 QA](https://duduri97.github.io/tools/geojson-qa/?from=github) · [AES-256-GCM](https://duduri97.github.io/tools/crypto-blind-index/?from=github))
- [공간데이터 QA · 100점 품질 프로파일러 · 좌표 변환기](https://duduri97.github.io/spatial-data-qa/?from=github) · 지도 클릭 4종 좌표계 동시 복사, CSV/GeoJSON 100점 품질 진단, CSV 일괄 변환, 브라우저 공간분석(Buffer/거리/교차), PostGIS 위상 자동 보정
- [2D·3D 디지털 트윈 · 관망 밸브 차단 · 7대 지하시설물 이격 진단](https://duduri97.github.io/realtime-3d-twin/?from=github#preset=replay) · `dFdx/dFdy` 백색 입체 GLSL 셰이더, BFS 지하관망 사고·밸브 차단 시뮬레이터, 연도별 VRAM 트리밍, 작업 북마크(5개), 7대 지하시설물 이격 진단 JSON, 양방향 2D↔3D 동기화

| 2D·3D 디지털 트윈 · 지하관로 & 리플레이 ([Live](https://duduri97.github.io/realtime-3d-twin/?from=github#preset=subsurface)) | PostGIS 위상 검수 · `ST_MakeValid` 보정 ([Live](https://duduri97.github.io/spatial-data-qa/?from=github)) |
| :---: | :---: |
| [![realtime-3d-twin animated tour](./assets/demo-tour.gif)](https://duduri97.github.io/realtime-3d-twin/?from=github#preset=subsurface) | [![spatial-data-qa preview](./assets/preview-qa.png)](https://duduri97.github.io/spatial-data-qa/?from=github) |

## 개인 프로젝트 & 아키텍처 한눈에 보기

```mermaid
flowchart LR
    Portal["duduri97.github.io — 무료 GIS·DB 도구 6종 (KO/EN · Ctrl+K)"] --> QA["spatial-data-qa — PostGIS ST_MakeValid · 100점 QA"]
    Portal --> Twin["realtime-3d-twin — 2D/3D · GLSL 셰이더 · BFS 밸브 차단"]
    QA -->|"Outbox Webhook"| SDK["spatial-openapi-sdk — MVT 11k TPS · Singleflight · RoleProxy · JaCoCo 87.9%"]
    Twin -->|"MVT / SSE / Auth"| SDK
    SDK --> PG[("PostgreSQL 16 + PostGIS 3.4 — sql-tuning-lab: BRIN · TMP-to-SERVICE 게이트")]
```

| 프로젝트 | 구현한 내용 | 검증 지표 |
| --- | --- | --- |
| [공간정보 OpenAPI](https://github.com/duduri97/spatial-openapi-sdk) | MVT v2.1 · WMS Singleflight · 통합 인증(`AES-256-GCM`) · 한시 권한 위임(`RoleProxy`) · CIDR 정책 · 6종 공간분석 | **`11,182 TPS` (`-96.5%`) · JaCoCo `87.9%` · `39/39` JUnit** |
| [SQL 튜닝 실험실](https://github.com/duduri97/sql-tuning-lab) | `TMP→SERVICE` 품질 게이트 · 폭주 로그 `10m→5s` 이분할 · Writable-CTE 원장 · Partial Index 락 · `BRIN` | **1 Winner/7 Skip · `BRIN` `-90~99%` · `16/16` JUnit (PG16)** |
| [2D·3D 디지털 트윈](https://github.com/duduri97/realtime-3d-twin) | BFS 지하관망 밸브 차단 시뮬레이터 · `dFdx/dFdy` GLSL 셰이더 · 7대 시설물 이격 진단 · 양방향 2D↔3D 동기화 | **`10,000대` 1 Draw Call · `25/25` Vitest + Playwright E2E** |
| [공간데이터 QA·배포](https://github.com/duduri97/spatial-data-qa) | PostGIS `ST_MakeValid` 보정 · 100점 CSV/GeoJSON 품질 프로파일러 · 한국 4종 좌표계 변환기 · Outbox 보상 | **`+59.1%` 면적 보정 · `O(1)` DoS 방어 · `15/15` Vitest** |

[기술 블로그](https://dudurian.tistory.com/)

<details>
<summary>전체 데모 시나리오와 기술 검증 기록</summary>

<div align="center">
  <img src="./assets/hero-banner.svg" alt="김기남 duduri97 — Geospatial & Enterprise Backend Engineer" width="100%" />
  <br /><br />
  <a href="https://duduri97.github.io/realtime-3d-twin/?from=github#preset=subsurface">
    <img src="https://img.shields.io/badge/▶_Live_3D_Twin_Demo-EPSG:5186_Subsurface-0ea5e9?style=for-the-badge" alt="Live 3D Twin Demo" />
  </a>
  <a href="https://duduri97.github.io/realtime-3d-twin/?from=github#preset=parallel">
    <img src="https://img.shields.io/badge/▶_Parallel_Trench_Demo-denom==0_Buffer-f43f5e?style=for-the-badge" alt="Parallel Trench Demo" />
  </a>
  <a href="https://duduri97.github.io/realtime-3d-twin/?from=github#preset=replay">
    <img src="https://img.shields.io/badge/▶_60--Tick_3D_Replay-10k_Web_Worker-f59e0b?style=for-the-badge" alt="60-Tick 3D Replay" />
  </a>
  <a href="https://duduri97.github.io/spatial-data-qa/?from=github">
    <img src="https://img.shields.io/badge/▶_PostGIS_QA_Console-ST__MakeValid_Demo-10b981?style=for-the-badge" alt="PostGIS QA Console" />
  </a>
  <a href="https://dudurian.tistory.com/">
    <img src="https://img.shields.io/badge/Tech_Blog-dudurian.tistory.com-6366f1?style=for-the-badge" alt="Tech Blog" />
  </a>
</div>

<br />

## Live Demos

> 별도 설치 없이 브라우저에서 각 시나리오를 바로 확인해 볼 수 있습니다.

| 시나리오 | 핵심 엔지니어링 포인트 | 바로 체험 |
| :--- | :--- | :---: |
| **① 사선 지하관로 단면 (A→B)** | 한국 중부원점(`EPSG:5186`) 실거리 투영(`+26.1%` 왜곡 보정) · 6종 매설관로 SVG 종단면도 & 3D 지하 투시 | [**▶ 열기**](https://duduri97.github.io/realtime-3d-twin/?from=github#preset=subsurface) |
| **② 평행 근접굴착 (`denom == 0`)** | 1D 선분 교차 사각지대를 **트렌치 반폭 버퍼(`±1.1m`)**와 2D/3D 복도 볼륨으로 탐지 (`광통신관 침범`) | [**▶ 열기**](https://duduri97.github.io/realtime-3d-twin/?from=github#preset=parallel) |
| **③ 2D → 3D 실시간 공간필터** | OpenLayers 다각형·반경 드로잉 → `InstancedMesh` 1-Draw-Call 유지 부분 하이라이트 & RTC 정밀도 비교 | [**▶ 열기**](https://duduri97.github.io/realtime-3d-twin/?from=github#preset=filter) |
| **④ PostGIS 위상 검수 & 자동 보정** | 자기교차(`ST_IsValidDetail`) 검출 · **`ST_MakeValid` 원클릭 보정** · `EPSG:5186` `+59.1%` 면적 보정 · NDJSON 내보내기 | [**▶ 열기**](https://duduri97.github.io/spatial-data-qa/?from=github) |
| **⑤ 60틱 사고 리플레이** | 60틱 열·진동 이상 전파 타임슬라이더 스크러버 · **`10,000대` Web Worker 오프로딩** · OpenLayers MVT 벡터 타일 토글 | [**▶ 열기**](https://duduri97.github.io/realtime-3d-twin/?from=github#preset=replay) |
| **⑥ 마스터 동기화 & 서킷브레이커** | Zero-Redis Partial Unique Index 락 · 순수 함수 Diff Planner(`Dry-Run`) · 원천 0건 / `>20%` 대량중단 자동 차단 | [**▶ 열기**](https://duduri97.github.io/realtime-3d-twin/?from=github#preset=reconcile) |
| **⑦ 통합 인증 & PII 암복호화** | 단일 통합 계정(`auth_accounts`) · **AES-256-GCM(랜덤 IV) + HMAC Blind Index + PBKDF2** · ID/PW·SSO·Email OTP | [**▶ 열기**](https://duduri97.github.io/realtime-3d-twin/?from=github#preset=auth) |

---

## 🖥️ 라이브 프리뷰 갤러리

| 2D WMS · 3D 지하관로 단면 & 트렌치 볼륨 ([Live Demo](https://duduri97.github.io/realtime-3d-twin/?from=github#preset=subsurface)) | PostGIS 위상 검수 · `ST_MakeValid` 자동 보정 ([Live Demo](https://duduri97.github.io/spatial-data-qa/?from=github)) |
| :---: | :---: |
| [![realtime-3d-twin subsurface preview](./assets/preview-twin.png)](https://duduri97.github.io/realtime-3d-twin/?from=github#preset=subsurface) | [![spatial-data-qa preview](./assets/preview-qa.png)](https://duduri97.github.io/spatial-data-qa/?from=github) |

---

## 🏗️ 4-Repo 연동 아키텍처 & 정량 검증 성과

모든 레포지토리는 **단독 실행·자동화 테스트(CI)**가 가능하며, 루트 `docker-compose.ecosystem.yml` 하나로 **PostGIS 16 + 백엔드 3종 + 프론트엔드 2종** 전체 생태계를 연동 기동할 수 있습니다.

| 레포지토리 | 역할 & 핵심 구현 | 정량 · 자동화 검증 성과 | 바로가기 |
| :--- | :--- | :--- | :---: |
| **[spatial-openapi-sdk](https://github.com/duduri97/spatial-openapi-sdk)** | **통합 인증(ID/PW·SSO·Email OTP) & AES-256-GCM/HMAC Blind Index** · **한시 권한 위임(`RoleProxy`) & CIDR/업무시간 정책** · 동적 CSP 임베드·SDK `.zip` · 6종 공간분석(`Semaphore`) · MVT v2.1 · WMS `Singleflight` | MVT **`11,182 TPS` (`p95 11.55ms`, `-96.5%` 대역폭)** · JaCoCo **`87.9%`** · `39/39` JUnit | [Code](https://github.com/duduri97/spatial-openapi-sdk) · [Load](https://github.com/duduri97/spatial-openapi-sdk/blob/main/docs/LOAD_TEST_REPORT.md) |
| **[sql-tuning-lab](https://github.com/duduri97/sql-tuning-lab)** | **스테이징 품질 게이트(`TMP→SERVICE` 원자 승격·Dry-Run·롤백)** · **폭주 로그 `10m→5s` 이분할 아카이버** · **Writable-CTE 불변 차단 원장** · HikariCP×PgBouncer 진단 · PG16 Partial Index 락 · `BRIN` | **1 Winner / 7 Skip** · Writable CTE **`60/60` 원자 감사** · `BRIN` `90~99%` 절감 · `16/16` JUnit | [Code](https://github.com/duduri97/sql-tuning-lab) |
| **[realtime-3d-twin](https://github.com/duduri97/realtime-3d-twin)** | **BFS 지하관망 사고·밸브 차단 영향권 시뮬레이터** · **`dFdx/dFdy` 백색 입체 GLSL 셰이더** · 작업 북마크(5개) & 7대 지하시설물 이격 진단 JSON · 양방향 2D↔3D 동기화 · `10,000대` Web Worker | **`10,000대` `1 Draw Call`** · RTC **`456mm→0.008mm`** · `25/25` Vitest + **Playwright E2E CI** | [Code](https://github.com/duduri97/realtime-3d-twin) |
| **[spatial-data-qa](https://github.com/duduri97/spatial-data-qa)** | **100점 CSV/GeoJSON 품질 프로파일러** · **한국 4종 좌표계 변환기 & 지도 피커** · PostGIS `ST_IsValidDetail`·`ST_MakeValid` 원클릭 승격 · Zero-DOM 스트리밍 DoS 방어 | 메모리 `O(1)` 좌표폭탄 차단 · **`+59.1%` 면적 보정** · `15/15` Vitest + Backend CI | [Code](https://github.com/duduri97/spatial-data-qa) · [Live](https://duduri97.github.io/spatial-data-qa/?from=github) |

---

</details>

## 기술 블로그

- [브라우저 로컬 한국 좌표계(EPSG:5179·5186) 변환기 · HikariCP 풀 계산기 · 3D GLSL 셰이더 구현기](https://dudurian.tistory.com/201)
- [PostgreSQL로 분산 스케줄러 락과 서킷브레이커 구현](https://dudurian.tistory.com/200)
- [PostGIS 위상 보정과 게이트웨이 캐시 동기화](https://dudurian.tistory.com/196)
- [WMS에서 MVT로 전환하고 3D 사고 리플레이 연결](https://dudurian.tistory.com/199)

[전체 글 보기](https://dudurian.tistory.com/)

---

## 🛠️ Core Tech Stack

![Java 21](https://img.shields.io/badge/Java_21-ED8B00?style=flat-square&logo=openjdk&logoColor=white)
![Spring Boot](https://img.shields.io/badge/Spring_Boot_4-6DB33F?style=flat-square&logo=springboot&logoColor=white)
![PostgreSQL 16](https://img.shields.io/badge/PostgreSQL_16-4169E1?style=flat-square&logo=postgresql&logoColor=white)
![PostGIS](https://img.shields.io/badge/PostGIS_3.4-008080?style=flat-square)
![GeoServer](https://img.shields.io/badge/GeoServer_OGC-0284c7?style=flat-square)
![Three.js](https://img.shields.io/badge/Three.js-000000?style=flat-square&logo=threedotjs&logoColor=white)
![OpenLayers](https://img.shields.io/badge/OpenLayers-1F6B75?style=flat-square&logo=openlayers&logoColor=white)
![React 19](https://img.shields.io/badge/React_19-61DAFB?style=flat-square&logo=react&logoColor=black)
![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white)
![Docker](https://img.shields.io/badge/Docker_Compose-2496ED?style=flat-square&logo=docker&logoColor=white)
