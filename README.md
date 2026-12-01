# 김기남 · duduri97

공간정보 플랫폼과 OpenAPI를 개발하는 Java/Spring 풀스택 개발자입니다. 2D·3D 지도부터 공간데이터 품질검수·API 게이트웨이·대용량 DB 튜닝·실시간 관제 도구까지 개발해 왔습니다.

## 주요 개발 경험

- **공간정보 플랫폼 & 품질검수** — OpenAPI 키 발급·Token Bucket 유량 제어, JavaScript 지도 SDK, PostGIS 위상 검증(`ST_IsValid`) 및 좌표변환(`EPSG:4326/3857/5179/5186`) 개발
- **엔터프라이즈 백엔드** — 실행 계획(`EXPLAIN`) 분석과 Keyset 커서/공간 인덱스 SQL 튜닝, 동시 수정 락 제어, 단일 트랜잭션 75% 로그 프루닝 경량화
- **2D·3D 디지털 트윈** — Three.js `InstancedMesh` 1-Draw-Call 최적화, `ClippingPlane` 단면 절토, OpenLayers(GeoServer WMS) 양방향 분할 연동

## 대표 포트폴리오 (4-Repo 연동 아키텍처)

각 레포지토리는 **단독 실행·검증**이 가능하며, 함께 실행하면 **공간데이터 위상 검수(`:8082`) → 공간정보 OpenAPI 게이트웨이(`:8080`) → 대용량 이력·인덱스 엔진(`:8081`) → 2D·3D 실시간 관제 뷰어(`:5173`)**가 유기적으로 연동됩니다.

- **[realtime-3d-twin](https://github.com/duduri97/realtime-3d-twin)** · **[Live Demo](https://duduri97.github.io/realtime-3d-twin/)** — OpenLayers 2D WMS + Three.js `InstancedMesh`·`ClippingPlane` 3D 트윈 + 안전구역 Point-in-Polygon 감지 + 3탭 로그 모니터
- **[spatial-openapi-sdk](https://github.com/duduri97/spatial-openapi-sdk)** — Spring Boot 공간정보 OpenAPI(초당 Token Bucket · 무잠금 배치 롤업 · `EPSG:5179/5186` 변환 · OGC WMS · 보안차단 모니터) + JS 지도 SDK
- **[sql-tuning-lab](https://github.com/duduri97/sql-tuning-lab)** — Deep `OFFSET` vs Keyset 커서 페이징, 2단계 BBox 공간 인덱스, 75% 상세 로그 프루닝, 비관적·낙관적 락 벤치마크
- **[spatial-data-qa](https://github.com/duduri97/spatial-data-qa)** — PostGIS 위상 검증(`ST_IsValid`) 및 낙관적 리비전(`409`) 안전구역 배포·롤백 대시보드

## 기술 블로그 ([dudurian.tistory.com](https://dudurian.tistory.com/))

- [4-Repo 공간정보 생태계 고도화: Keyset 커서 페이징 · 무잠금 Token Bucket · 3D 단면 절토(ClippingPlane)](https://dudurian.tistory.com/194)
- [활동 로그 상세 행을 75% 줄이면서 포렌식과 통계를 모두 지키는 모니터링 설계기](https://dudurian.tistory.com/193)
- [공간정보 OpenAPI · 대용량 SQL 튜닝 · 2D/3D 디지털 트윈을 하나의 Dual-Mode 아키텍처로 엮기](https://dudurian.tistory.com/192)

## 기술 스택

- **백엔드** — Java, Spring Boot, MyBatis, JPA, Flyway, REST API
- **데이터** — PostgreSQL/PostGIS, Oracle, GeoServer
- **지도·웹** — OpenLayers, CesiumJS, Three.js, React, TypeScript, JavaScript
