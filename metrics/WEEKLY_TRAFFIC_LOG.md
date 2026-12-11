# Weekly Portfolio Traffic & Engagement Log

매주 6개 레포지토리(`duduri97.github.io` 포함)의 GitHub 14일 트래픽(`Views`, `Unique Visitors`, `Referrers`, `Stars`)과 활성 체류시간/자가 피드백을 누적 기록합니다.
(`scripts/update_traffic_log.ps1`로 갱신)

## Benchmark Targets (GIS / Digital Twin Portfolio Reference)
- **Discoverability**: 외부 Referrer(`tistory.com`, `google.com`, `naver.com`, 커뮤니티) 주간 유입 비율 `> 30%`
- **Engagement**: 라이브 데모 평균 활성 체류시간 `>= 90s` (Cesium Ion / Deck.gl 인터랙티브 데모 수준 참고)
- **Conversion**: 2D↔3D 전환·좌표 복사·품질 진단 등 핵심 인터랙션 발생률 `>= 40%`

---

## Weekly Snapshots

| Date (KST) | `realtime-3d-twin` Views (Uniq) | `spatial-openapi-sdk` Views (Uniq) | `sql-tuning-lab` Views (Uniq) | `spatial-data-qa` Views (Uniq) | `duduri97` Views (Uniq) | `duduri97.github.io` Views (Uniq) | Total Uniques | Top Referrers | Self-Feedback & Next Action |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :--- |
| **2026-12-10** (Baseline) | 59 (9) | 47 (7) | 46 (8) | 16 (2) | 18 (1) | - | **27** | `github.com` only (external 0) | 외부 유입 0건 & 프로필 프리뷰 이미지가 `<details>`에 숨겨져 있음 → ① 상단 프리뷰 노출 ② `spatial-openapi-sdk` HTTP 부하 실측(`11,182 TPS`) 추가 ③ 다음 주 Tistory `v1.9/v2.0` 기술 글 + `?from=tistory` 유입 측정 |
| **2026-12-11** (`v2.6.0` SEO Hub) | 59 (9) | 47 (7) | 46 (8) | 16 (2) | 18 (1) | 0 (0) | **27** | `github.com` only (external 0) | 포털 허브(`duduri97.github.io`) + 검색 의도별 전용 도구 4종(`/tools/crs-converter`, `/tools/hikaricp-calculator`, `/tools/geojson-qa`, `/tools/crypto-blind-index`) + Cloudflare 비콘 연동 + 네이버 서치어드바이저·Tistory `#201` 발행 완료 → 다음 주 GSC 루트 사이트맵 반영 후 검색 유입 변화 측정 |
