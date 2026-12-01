# 김기남 · duduri97

공간정보 플랫폼과 OpenAPI를 개발하는 Java/Spring 풀스택 개발자입니다. 2D·3D 지도부터 공간데이터 품질검수·API 게이트웨이·대용량 DB 튜닝·실시간 관제 도구까지 개발해 왔습니다.

## 주요 개발 경험

- **공간정보 플랫폼 & 표준 게이트웨이** — `SHA-256` 상수시간 API 키 인증·Token Bucket 유량 제어, **OGC API - Features(`Content-Crs`) · OpenAPI 3.0**, JavaScript 지도 SDK, PostGIS 위상 검증(`ST_IsValid`) 및 좌표변환(`EPSG:4326/3857/5179/5186`) 개발
- **엔터프라이즈 백엔드 & DB 안정성** — 실행 계획(`EXPLAIN`) 분석과 Keyset 커서/공간 인덱스 SQL 튜닝, 커넥션 풀러 환경 트랜잭션 범위 격리수준 안전 제어, 동시 수정 락 제어 및 단일 트랜잭션 75% 로그 프루닝 경량화
- **2D·3D 디지털 트윈** — Three.js `InstancedMesh` 1-Draw-Call 최적화, **2D 다각형·반경 드로잉 → 3D 공간 필터링**, **RTC 로컬 원점(`lx, ly, lz`) 부동소수점 떨림 방지**, `ClippingPlane` 단면 절토, OpenLayers(GeoServer WMS) 양방향 연동

## 대표 포트폴리오 (4-Repo 연동 아키텍처)

각 레포지토리는 **단독 실행·검증**이 가능하며, 함께 실행하면 **공간데이터 위상 검수(`:8082`) → 공간정보 OpenAPI·OGC 게이트웨이(`:8080`) → 대용량 이력·격리수준 엔진(`:8081`) → 2D·3D 실시간 관제 뷰어(`:5173`)**가 유기적으로 연동됩니다.

- **[realtime-3d-twin](https://github.com/duduri97/realtime-3d-twin)** · **[Live Demo](https://duduri97.github.io/realtime-3d-twin/)** — 2D 다각형·반경→3D 공간필터, RTC(`lx, ly, lz`) Float32 정밀도 비교, `InstancedMesh`·`ClippingPlane` 3D 트윈, 안전구역 감지 및 3탭 로그 모니터 (`v1.3.0`)
- **[spatial-openapi-sdk](https://github.com/duduri97/spatial-openapi-sdk)** — 평문 없는 `SHA-256` 상수시간 인증, OGC API - Features Part 1·2, OpenAPI 3.0 Swagger UI, 초당 Token Bucket · 무잠금 배치 롤업 · `EPSG:5179/5186`·RTC 변환 + JS 지도 SDK (`v1.3.0`)
- **[sql-tuning-lab](https://github.com/duduri97/sql-tuning-lab)** — Deep `OFFSET` vs Keyset 커서, 2단계 BBox 공간 인덱스, 커넥션 풀러 세션 격리수준 오염 방어, 75% 상세 로그 프루닝, 비관적·낙관적 락 벤치마크 (`v1.3.0`)
- **[spatial-data-qa](https://github.com/duduri97/spatial-data-qa)** — PostGIS 위상 검증(`ST_IsValid`) 및 낙관적 리비전(`409`) 안전구역 배포·롤백 대시보드

## 기술 블로그 ([dudurian.tistory.com](https://dudurian.tistory.com/))

- [공간정보 게이트웨이와 3D 디지털 트윈 v1.3: SHA-256 상수시간 인증 · OGC API Features · 풀러 격리수준 · RTC 정밀도](https://dudurian.tistory.com/195)
- [4-Repo 공간정보 생태계 고도화: Keyset 커서 페이징 · 무잠금 Token Bucket · 3D 단면 절토(ClippingPlane)](https://dudurian.tistory.com/194)
- [활동 로그 상세 행을 75% 줄이면서 포렌식과 통계를 모두 지키는 모니터링 설계기](https://dudurian.tistory.com/193)
- [공간정보 OpenAPI · 대용량 SQL 튜닝 · 2D/3D 디지털 트윈을 하나의 Dual-Mode 아키텍처로 엮기](https://dudurian.tistory.com/192)

## 기술 스택

- **백엔드** — Java, Spring Boot, MyBatis, JPA, Flyway, REST API, OGC API / WMS
- **데이터** — PostgreSQL/PostGIS, Oracle, GeoServer, HikariCP
- **지도·웹** — OpenLayers, CesiumJS, Three.js, React, TypeScript, JavaScript
