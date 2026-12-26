# Flutter API client

The secure API client must:

- Use HTTPS only in release builds
- Store tokens in platform secure storage
- Never embed secrets in the app
- Enforce upload size and image format limits
- Support retry and offline/error states
- Present disclaimers and human-review escalation
- Version API endpoints and handle schema changes
