# 김기남 · duduri97

공간정보 플랫폼과 OpenAPI를 개발하는 Java/Spring 풀스택 개발자입니다. 2D·3D 지도부터 공간데이터 API, 대용량 DB 튜닝, 실시간 관제 도구까지 개발해 왔습니다.

## 주요 개발 경험

- **공간정보 플랫폼** — OpenAPI 신청·승인·키 발급, JavaScript 지도 SDK, 2D·3D 지도 및 좌표변환(`EPSG:4326/3857/5179`) 개발
- **엔터프라이즈 백엔드** — 실행 계획 분석과 SQL 튜닝, 동시 수정 제어(낙관적·비관적 락), 운영 로그 롤업 경량화
- **3D 디지털 트윈** — Three.js `InstancedMesh` 렌더링 최적화, 실시간 설비 센서 스트림 및 알람 관제 시각화

## 대표 포트폴리오 (3-Repo 연동 아키텍처)

각 레포지토리는 **단독 실행·검증**이 가능하며, 함께 실행하면 **공간좌표 OpenAPI(`:8080`) + 대용량 알람 이력·동시성 엔진(`:8081`) + 3D 실시간 관제 뷰어(`:5173`)**가 유기적으로 연동됩니다.

- **[realtime-3d-twin](https://github.com/duduri97/realtime-3d-twin)** · **[Live Demo](https://duduri97.github.io/realtime-3d-twin/)** — OpenLayers 2D WMS 지도 + Three.js `InstancedMesh` 3D 디지털 트윈 + **3탭 활동·보안 로그 모니터링 콘솔**
- **[spatial-openapi-sdk](https://github.com/duduri97/spatial-openapi-sdk)** — Spring Boot 공간정보 OpenAPI(`EPSG:5179` 변환 · OGC WMS · `X-Request-Id` 상관관계 추적 · 차단 경로 카탈로그 & PII 마스킹) + JS SDK
- **[sql-tuning-lab](https://github.com/duduri97/sql-tuning-lab)** — 대용량 이력 SQL 튜닝(`EXPLAIN` 비교), **단일 트랜잭션 75% 상세 로그 프루닝 아카이버**, 비관적·낙관적 락 벤치마크
- **[기술 블로그](https://dudurian.tistory.com/)**
  - [활동 로그 상세 행을 75% 줄이면서 포렌식과 통계를 모두 지키는 모니터링 설계기](https://dudurian.tistory.com/193)
  - [공간정보 OpenAPI · 대용량 SQL 튜닝 · 2D/3D 디지털 트윈을 하나의 Dual-Mode 아키텍처로 엮기](https://dudurian.tistory.com/192)

## 기술 스택

- **백엔드** — Java, Spring Boot, MyBatis, JPA, REST API
- **데이터** — PostgreSQL/PostGIS, Oracle, GeoServer
- **지도·웹** — OpenLayers, CesiumJS, Three.js, React, TypeScript, JavaScript
