### 안녕하세요 👋 공간정보를 다루는 백엔드 개발자입니다.

Java·Spring·PostgreSQL로 API를 만들고, 공간데이터를 검수해 2D·3D 지도로 보여 줍니다.

[🏠 포트폴리오](https://duduri97.github.io/?from=github) · [✍️ 블로그](https://dudurian.tistory.com/) · [💼 LinkedIn](https://www.linkedin.com/in/%EA%B8%B0%EB%82%A8-%EA%B9%80-382b7236b/)

## 💡 일하면서 풀어 본 것

**백엔드**

- 실행계획을 보고 쿼리와 인덱스를 바꿔 느린 이력 조회를 **18.6초 → 0.02초**로 ([과정](https://dudurian.tistory.com/183) · [예제 코드](https://github.com/duduri97/blog-examples/tree/main/183-slow-history-query))
- 먼저 저장한 값이 늦은 저장에 덮이던 문제를, 처음 읽은 값을 수정 조건에 넣어 막음 ([과정](https://dudurian.tistory.com/186) · [예제 코드](https://github.com/duduri97/blog-examples/tree/main/186-lost-update))
- 보안 점검 지적 **363건** 중 350건을 고치고 13건은 근거를 남김

**공간정보**

- 3D 지도가 까맣게 되던(502) 원인을 게이트웨이 연결 고갈에서 찾아 해결 ([과정](https://dudurian.tistory.com/205) · [예제 코드](https://github.com/duduri97/blog-examples/tree/main/205-gateway-304-leak))
- CesiumJS로 땅의 높낮이를 반영한 거리·면적 재기와 가시권 분석을 만듦
- SHP의 도형과 속성을 검증해 DB로 옮기고, 위성영상 타일을 서비스 중단 없이 발행

## 🗺️ 만든 것

| [![공간 OpenAPI: 점 100만 건의 넓은 화면 타일을 515ms에서 2.7ms로](./assets/cards/openapi.webp)](https://github.com/duduri97/spatial-openapi-sdk) | [![공간데이터 QA](./assets/cards/qa.webp)](https://duduri97.github.io/spatial-data-qa/?from=github) | [![SQL 튜닝 실험실: 읽은 버퍼 281에서 23으로](./assets/cards/sql.webp)](https://github.com/duduri97/sql-tuning-lab) |
| :-- | :-- | :-- |
| **[공간 OpenAPI](https://github.com/duduri97/spatial-openapi-sdk)**<br>PostGIS로 지도 타일을 내주는 API | **[공간데이터 QA](https://github.com/duduri97/spatial-data-qa)**<br>꼬인 도형을 PostGIS로 찾아 고치고 배포 | **[SQL 튜닝 실험실](https://github.com/duduri97/sql-tuning-lab)**<br>실행계획으로 느린 조회 줄이기 |
| [![2D·3D 지도 뷰어](./assets/cards/map-viewer.webp)](https://duduri97.github.io/spatial-map-viewer/?from=github) | [![3D 디지털 트윈](./assets/cards/twin.webp)](https://duduri97.github.io/realtime-3d-twin/?from=github#preset=subsurface) | [![포트폴리오 월드](./assets/cards/world.webp)](https://duduri97.github.io/world/?from=github) |
| **[2D·3D 지도 뷰어](https://github.com/duduri97/spatial-map-viewer)**<br>가상 섬 도시를 2D 지도와 3D 지형·건물로 | **[3D 디지털 트윈](https://github.com/duduri97/realtime-3d-twin)**<br>설비 1만 대, 땅속 관로 단면 | **[포트폴리오 월드](https://github.com/duduri97/duduri97.github.io/tree/main/world-src)**<br>섬을 걸으며 프로젝트 둘러보기 |

- **[실내 대피 경로](https://github.com/duduri97/indoor-evacuation-router)** — 불이 난 곳을 피해 건물 모든 지점의 나가는 길과 유도등 방향을 다시 계산 ([데모](https://duduri97.github.io/indoor-evacuation-router/?from=github))

## ✍️ 읽어 볼 글

- [지도가 까맣게 되던 502, 게이트웨이 연결 누수 찾기](https://dudurian.tistory.com/205)
- [Oracle 조회가 느릴 때, WHERE절보다 먼저 본 것](https://dudurian.tistory.com/183)
- [먼저 저장한 값이 뒤늦은 수정에 덮이는 문제](https://dudurian.tistory.com/186)
- [PostgreSQL로 분산 스케줄러 락과 서킷브레이커 구현](https://dudurian.tistory.com/200)
- [브라우저에서 한국 좌표계 변환기 만들기](https://dudurian.tistory.com/201)

![Java](https://img.shields.io/badge/Java_21-ED8B00?style=flat-square&logo=openjdk&logoColor=white)
![Spring Boot](https://img.shields.io/badge/Spring_Boot-6DB33F?style=flat-square&logo=springboot&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white)
![PostGIS](https://img.shields.io/badge/PostGIS-008080?style=flat-square)
![OpenLayers](https://img.shields.io/badge/OpenLayers-1F6B75?style=flat-square&logo=openlayers&logoColor=white)
![Cesium](https://img.shields.io/badge/CesiumJS-6CADDF?style=flat-square&logo=cesium&logoColor=white)
![Three.js](https://img.shields.io/badge/Three.js-000000?style=flat-square&logo=threedotjs&logoColor=white)
![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white)
