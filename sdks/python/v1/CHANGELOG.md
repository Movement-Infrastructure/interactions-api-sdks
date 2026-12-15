# Changelog

Generated from `openapi/v1/swagger.json` by `.github/workflows/generate-*-sdk.yml`.
Do not edit by hand; edits are overwritten on the next spec sync.

## 1.0.0 — 2026-12-15

### POST /v{version}/interactions
- **breaking** removed the enum value `Event` of the request property `interactions/items/method`
- added the new `event` enum value to the request property `interactions/items/method`

## 0.5.0 — 2026-11-06

No changes to the API contract.

## 0.4.0 — 2026-09-28

No changes to the API contract.

## 0.3.0 — 2026-09-14

### POST /v{version}/interactions
- added the media type `application/json` for the response with the status `207`
- added the media type `application/json` for the response with the status `400`
- added the media type `text/json` for the response with the status `207`
- added the media type `text/json` for the response with the status `400`
- added the media type `text/plain` for the response with the status `207`
- added the media type `text/plain` for the response with the status `400`
