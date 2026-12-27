# HiTechCloud Private PKI — Public Repository endpoints

Generated from the README of https://github.com/hitechcloudvn/hitechcloud-pki-sdk (v0.1.0). Paths are relative to `https://pki-repo.hitechcloud.vn`.

| Group | Method | Path | Description |
|---|---|---|---|
| `repository` | GET | `/{slug}/root.crt` | Root CA certificate (DER, application/pkix-cert). |
| `repository` | GET | `/{slug}/issuing.crt` | Issuing CA certificate (DER). |
| `repository` | GET | `/{slug}/chain.pem` | Issuing + root certificates (PEM, application/x-pem-file). |
| `repository` | GET | `/{slug}/root.crl` | Root CRL (DER, application/pkix-crl, cached 300 s). |
| `repository` | GET | `/{slug}/issuing.crl` | Issuing CA CRL (DER). |
| `ocsp` | POST | `/{slug}/ocsp` | OCSP request (RFC 6960, DER body ≤4 KB) → application/ocsp-response. |
| `ocsp` | GET | `/{slug}/ocsp/{request_b64}` | OCSP GET with base64(url)-encoded DER request (8..2048 chars). |

Call any other path with the generic `request` method of each client.
