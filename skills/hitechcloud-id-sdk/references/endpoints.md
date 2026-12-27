# HiTechCloud ID (OAuth 2.0 / OpenID Connect) endpoints

Generated from the README of https://github.com/hitechcloudvn/hitechcloud-id-sdk (v0.1.0). Paths are relative to `https://iam.hitechcloud.vn/api/v1/sso/oauth2`.

| Group | Method | Path | Description |
|---|---|---|---|
| `discovery` | GET | `/.well-known/openid-configuration` | OIDC discovery document. |
| `discovery` | GET | `/.well-known/jwks.json` | JSON Web Key Set (RS256) to verify id_token/JWT. |
| `token` | POST | `/token` | Exchange authorization code (grant_type=authorization_code). |
| `token` | POST | `/token` | Refresh tokens (grant_type=refresh_token, rotating). |
| `token` | POST | `/token` | Machine token for a service account (grant_type=client_credentials). |
| `token` | POST | `/token` | Poll device flow (grant_type=urn:ietf:params:oauth:grant-type:device_code); authorization_pending / slow_down while waiting. |
| `token` | POST | `/introspect` | RFC 7662 token introspection (client authentication required). |
| `token` | POST | `/revoke` | RFC 7009 revoke access/refresh token of this client. |
| `userinfo` | GET | `/userinfo` | OIDC UserInfo for the access token (Bearer). |
| `registration` | POST | `/register` | RFC 7591 dynamic registration of a PUBLIC client (token_endpoint_auth_method none only; no secret issued). Rate-limited 10/60 s. |
| `device` | POST | `/device_authorization` | RFC 8628 start device/CLI login: returns device_code, user_code (XXXX-XXXX), verification_uri, expires_in (600 s default), interval (5 s default). |

Call any other path with the generic `request` method of each client.
