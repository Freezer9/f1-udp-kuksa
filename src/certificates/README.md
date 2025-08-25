# Certificates and Authentication Overview

This directory contains essential files for authentication in the AGL project:

- **CA.pem**: Certificate Authority file used to validate `Server.pem`.
- **Server.pem**: Server certificate signed by `CA.pem`, enabling secure server authentication.
- **jwt.key**: Private key used by `createToken.py` to generate JWT tokens.
- **createToken.py**: Script that creates JWT tokens for authentication using `jwt.key`.
- **actuate-provide-all.json**: Standard JSON schema defining the required claims and structure for tokens used in AGL authentication.

## Workflow

1. **Server Authentication**:

- `Server.pem` is validated against `CA.pem` to ensure secure connections.

2. **Token Generation**:

- `createToken.py` uses `jwt.key` to sign tokens.
- Tokens are structured according to `actuate-provide-all.json`.

3. **Token Usage**:

- Generated tokens are used for authentication in AGL services.

## References

- Ensure all certificates and keys are kept secure.
- Follow the schema in `actuate-provide-all.json` when generating tokens.
