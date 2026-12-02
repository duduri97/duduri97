# 김기남 · duduri97

공간정보 플랫폼과 OpenAPI를 개발하는 Java/Spring 풀스택 개발자입니다. 2D·3D 지도부터 공간데이터 품질검수·API 게이트웨이·대용량 DB 튜닝·실시간 관제 도구까지 개발해 왔습니다.

## 주요 개발 경험

- **공간정보 플랫폼 & 표준 게이트웨이** — `SHA-256` 상수시간 API 키 인증·Token Bucket 유량 제어, **OGC API - Features(`Content-Crs`) · OpenAPI 3.0**, `EPSG:5186` **지하 매설관로 단면·이격 경보 API**, 리비전 연동 **WMS `ETag`(`304`)·`stale-if-error` 캐시**, PostGIS **`ST_MakeValid` 자동 보정 · 차수별 오류 증감(`Round Delta`)** 및 `afterCommit` 아웃박스 보상 파이프라인 개발
- **엔터프라이즈 백엔드 & DB 안정성** — H2·**PostgreSQL 16** 교차 실행 계획(`EXPLAIN`) 검증과 `(sent_at, id)` Keyset 커서/공간 인덱스 튜닝, 세대 워터마크 기반 **Hot+Cold 무누락 결합기(`Watermark Combiner`)**, **PostgreSQL `pg_try_advisory_xact_lock` 분산 배치 락**, 풀러 격리수준 오염 방어 및 75% 로그 프루닝 경량화
- **2D·3D 디지털 트윈** — **2D 절단선(A→B) → 지하 매설관로 SVG 종단면도(`section2D`) & 3D 지하 파이프 뷰(`section3D`)**, Three.js `InstancedMesh` 1-Draw-Call 최적화, **2D 다각형·반경 드로잉 → 3D 공간 필터링**, **RTC 로컬 원점(`lx, ly, lz`) 부동소수점 떨림 방지**, OpenLayers 양방향 연동 및 `Vitest` 자동 검증

## 대표 포트폴리오 (4-Repo 연동 아키텍처 · `v1.5.0`)

각 레포지토리는 **단독 실행·검증**이 가능하며, 함께 실행하면 **공간데이터 위상 검수(`:8082`) → 공간정보 OpenAPI·OGC 게이트웨이(`:8080`) → 대용량 이력·격리수준 엔진(`:8081`) → 2D·3D 실시간 관제 뷰어(`:5173`)**가 유기적으로 연동됩니다.

| 2D WMS · 3D 디지털 트윈 ([Live Demo](https://duduri97.github.io/realtime-3d-twin/)) | PostGIS 위상 검수 · 배포 콘솔 ([Live Demo](https://duduri97.github.io/spatial-data-qa/)) |
| :---: | :---: |
| [![realtime-3d-twin preview](./assets/preview-twin.png)](https://duduri97.github.io/realtime-3d-twin/) | [![spatial-data-qa preview](./assets/preview-qa.png)](https://duduri97.github.io/spatial-data-qa/) |

- **[realtime-3d-twin](https://github.com/duduri97/realtime-3d-twin)** · **[Live Demo](https://duduri97.github.io/realtime-3d-twin/)** — 2D 절단선→지하 매설관로 SVG 종단면도·3D 지하 관로 뷰·굴착 안전이격(`<0.8m`) 경보, 2D 다각형→3D 공간필터, RTC(`lx, ly, lz`) 정밀도 비교, `InstancedMesh` 및 `Vitest` 자동 검증 (`v1.5.0`)
- **[spatial-openapi-sdk](https://github.com/duduri97/spatial-openapi-sdk)** — `SHA-256` 상수시간 인증, OGC API - Features Part 1·2, `EPSG:5186` 지하 단면 API(`+26.2%` 길이 왜곡 차단), 리비전 연동 WMS `ETag`(`304`)·`stale-if-error` 장애 격리, 청크 스트리밍 Export + PostgreSQL 16 CI (`v1.5.0`)
- **[spatial-data-qa](https://github.com/duduri97/spatial-data-qa)** · **[Live Demo](https://duduri97.github.io/spatial-data-qa/)** — PostGIS `ST_IsValidDetail`·`ST_Overlaps` 검출, `ST_MakeValid` 보정 · `EPSG:5186` vs `3857` 면적 왜곡(`+59.1%`) 검증, 차수별 오류 증감(`Round Delta`), 낙관적 리비전(`409`) 및 `afterCommit` 아웃박스 (`v1.5.0`)
- **[sql-tuning-lab](https://github.com/duduri97/sql-tuning-lab)** — 세대 워터마크 기반 Hot+Cold 무누락 결합기, PostgreSQL `pg_try_advisory_xact_lock` 분산 배치 락, `(sent_at, id)` Row-Value Keyset 커서, 2단계 BBox 공간 인덱스, 풀러 격리수준 방어 및 75% 로그 프루닝 (`v1.5.0`)

## 기술 블로그 ([dudurian.tistory.com](https://dudurian.tistory.com/))

- [지하시설물 2D·3D 단면 분석과 무누락 Hot·Cold 결합 v1.5: EPSG:5186 이격 경보 · Watermark Combiner · Advisory Lock](https://dudurian.tistory.com/197)
- [공간데이터 위상 보정과 게이트웨이 캐시 동기화 v1.4: PostGIS ST_MakeValid · EPSG:5186 면적 왜곡 · Outbox 보상 · WMS ETag](https://dudurian.tistory.com/196)
- [공간정보 게이트웨이와 3D 디지털 트윈 v1.3: SHA-256 상수시간 인증 · OGC API Features · 풀러 격리수준 · RTC 정밀도](https://dudurian.tistory.com/195)
- [4-Repo 공간정보 생태계 고도화: Keyset 커서 페이징 · 무잠금 Token Bucket · 3D 단면 절토(ClippingPlane)](https://dudurian.tistory.com/194)
- [활동 로그 상세 행을 75% 줄이면서 포렌식과 통계를 모두 지키는 모니터링 설계기](https://dudurian.tistory.com/193)
- [공간정보 OpenAPI · 대용량 SQL 튜닝 · 2D/3D 디지털 트윈을 하나의 Dual-Mode 아키텍처로 엮기](https://dudurian.tistory.com/192)

## 기술 스택

- **백엔드** — Java 21, Spring Boot, MyBatis, JPA, Flyway, REST API, OGC API / WMS
- **데이터** — PostgreSQL/PostGIS, Oracle, GeoServer, HikariCP
- **지도·웹** — OpenLayers, CesiumJS, Three.js, React, TypeScript, Vitest
