# Java · Spring Boot 백엔드 개발자

공간정보 API와 운영 기능을 개발합니다. 현업에서 Oracle 실행 계획을 분석하고 조회 구조와 인덱스를 조정해 **전자고지 발송 이력 조회를 18.6초에서 0.02초로** 줄였습니다.

## 대표 데모

- [공간데이터 QA·배포 대시보드](https://duduri97.github.io/spatial-data-qa/?from=github) · 샘플 오류를 골라 지도에서 위치를 확인하고 자동 보정 전후를 비교할 수 있습니다.
- [2D·3D 디지털 트윈](https://duduri97.github.io/realtime-3d-twin/?from=github#preset=replay) · 사고 리플레이 타임라인을 움직여 설비 이상이 퍼지는 과정을 확인할 수 있습니다.

## 개인 프로젝트

| 프로젝트 | 구현한 내용 |
| --- | --- |
| [공간데이터 QA·배포](https://github.com/duduri97/spatial-data-qa) | GeoJSON 검증, 지도 오류 표시, 버전 배포·롤백, 동시 배포 충돌 검사 |
| [SQL 튜닝 실험실](https://github.com/duduri97/sql-tuning-lab) | PostgreSQL에서 파티션, 인덱스, 동시 실행 제어를 실험하고 결과 비교 |
| [공간정보 OpenAPI](https://github.com/duduri97/spatial-openapi-sdk) | Spring Boot 기반 지도 API, 좌표 변환, 동일 WMS 요청의 원본 호출 합치기 |
| [2D·3D 디지털 트윈](https://github.com/duduri97/realtime-3d-twin) | 2D 지도와 3D 설비 화면 연동, 공간 필터링, 반복 설비 인스턴싱 |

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
| **⑦ 통합 인증 & PII 암복호화 (`v2.0.0`)** | 단일 통합 계정(`auth_accounts`) · **AES-256-GCM(랜덤 IV) + HMAC Blind Index + PBKDF2** · ID/PW·SSO·Email OTP | [**▶ 열기**](https://duduri97.github.io/realtime-3d-twin/?from=github#preset=auth) |

---

## 🖥️ 라이브 프리뷰 갤러리 (`v1.6.0`)

| 2D WMS · 3D 지하관로 단면 & 트렌치 볼륨 ([Live Demo](https://duduri97.github.io/realtime-3d-twin/?from=github#preset=subsurface)) | PostGIS 위상 검수 · `ST_MakeValid` 자동 보정 ([Live Demo](https://duduri97.github.io/spatial-data-qa/?from=github)) |
| :---: | :---: |
| [![realtime-3d-twin subsurface preview](./assets/preview-twin.png)](https://duduri97.github.io/realtime-3d-twin/?from=github#preset=subsurface) | [![spatial-data-qa preview](./assets/preview-qa.png)](https://duduri97.github.io/spatial-data-qa/?from=github) |

---

## 🏗️ 4-Repo 연동 아키텍처 & 정량 검증 성과 (`v2.0.0`)

모든 레포지토리는 **단독 실행·자동화 테스트(CI)**가 가능하며, 루트 `docker-compose.ecosystem.yml` 하나로 **PostGIS 16 + 백엔드 3종 + 프론트엔드 2종** 전체 생태계를 연동 기동할 수 있습니다.

| 레포지토리 | 역할 & 핵심 구현 (`v2.0.0`) | 정량 · 자동화 검증 성과 | 바로가기 |
| :--- | :--- | :--- | :---: |
| **[spatial-openapi-sdk](https://github.com/duduri97/spatial-openapi-sdk)** | **통합 인증(ID/PW·SSO·Email OTP) & AES-256-GCM/HMAC Blind Index** · 2단계 동기화 스케줄러 · MVT v2.1 · SSE · WMS `Singleflight` | MVT **`~90%` 절감** · 동시 미스 **`24→1`** · SSO 리플레이 `409` 차단 · `26/26` JUnit | [Code](https://github.com/duduri97/spatial-openapi-sdk) · [v2.0.0](https://github.com/duduri97/spatial-openapi-sdk/releases/tag/v2.0.0) |
| **[sql-tuning-lab](https://github.com/duduri97/sql-tuning-lab)** | **PG16 Partial Unique Index 분산 락 + Stale Reaper + Writable CTE** · `BRIN` vs `B-Tree` · `PARTITION BY RANGE` · Hot/Cold 결합기 | **1 Winner / 7 Skip** · Writable CTE **`60/60` 원자 감사** · `BRIN` `90~99%` 절감 · `11/11` JUnit | [Code](https://github.com/duduri97/sql-tuning-lab) · [v1.8.0](https://github.com/duduri97/sql-tuning-lab/releases/tag/v1.8.0) |
| **[realtime-3d-twin](https://github.com/duduri97/realtime-3d-twin)** | **통합 인증·암복호화 인스펙터(Web Crypto)** · **양방향 2D↔3D 카메라·줌·방위각 동기화 & 나침반 HUD** · 60틱 리플레이 · `10,000대` Web Worker | **`10,000대` `1 Draw Call`** · RTC **`456mm→0.008mm`** · `14/14` Vitest + **Playwright E2E CI** | [Code](https://github.com/duduri97/realtime-3d-twin) · [v2.0.0](https://github.com/duduri97/realtime-3d-twin/releases/tag/v2.0.0) |
| **[spatial-data-qa](https://github.com/duduri97/spatial-data-qa)** | PostGIS `ST_IsValidDetail`·`ST_MakeValid` 원클릭 승격 · Zero-DOM 스트리밍 DoS 방어 · 스트리밍 GeoJSON/NDJSON 내보내기 · Outbox 보상 | 메모리 `O(1)` 좌표폭탄 차단 · **`+59.1%` 면적 보정** · `CWE-113` 안전 스트리밍 Export | [Code](https://github.com/duduri97/spatial-data-qa) · [Live](https://duduri97.github.io/spatial-data-qa/?from=github) |

---

</details>

## ✍️ 기술 블로그 ([dudurian.tistory.com](https://dudurian.tistory.com/))

- [Redis 없이 PostgreSQL Partial Unique Index로 분산 스케줄러 락·서킷브레이커·Writable CTE 구현하기 (v1.8.0)](https://dudurian.tistory.com/200)
- [래스터 WMS에서 MVT 벡터 타일(-90% 대역폭)로: SSE Last-Event-ID · PostgreSQL 16 BRIN · 3D 60틱 사고 리플레이 (4-Repo v1.7.0)](https://dudurian.tistory.com/199)
- [WMS Singleflight 캐시 스탬피드 방어부터 PostgreSQL 16 파티션 프루닝, 평행 굴착 복도 버퍼까지 (4-Repo v1.6.0 고도화)](https://dudurian.tistory.com/198)
- [지하시설물 2D·3D 단면 분석과 무누락 Hot·Cold 결합 v1.5: EPSG:5186 이격 경보 · Watermark Combiner · Advisory Lock](https://dudurian.tistory.com/197)
- [공간데이터 위상 보정과 게이트웨이 캐시 동기화 v1.4: PostGIS ST_MakeValid · EPSG:5186 면적 왜곡 · Outbox 보상 · WMS ETag](https://dudurian.tistory.com/196)
- [공간정보 게이트웨이와 3D 디지털 트윈 v1.3: SHA-256 상수시간 인증 · OGC API Features · 풀러 격리수준 · RTC 정밀도](https://dudurian.tistory.com/195)
- [4-Repo 공간정보 생태계 고도화: Keyset 커서 페이징 · 무잠금 Token Bucket · 3D 단면 절토(ClippingPlane)](https://dudurian.tistory.com/194)
- [활동 로그 상세 행을 75% 줄이면서 포렌식과 통계를 모두 지키는 모니터링 설계기](https://dudurian.tistory.com/193)
- [공간정보 OpenAPI · 대용량 SQL 튜닝 · 2D/3D 디지털 트윈을 하나의 Dual-Mode 아키텍처로 엮기](https://dudurian.tistory.com/192)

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
