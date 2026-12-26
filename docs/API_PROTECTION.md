# API protection

- Apply rate limits to login, image upload, diagnosis, and feedback endpoints.
- Limit request and upload sizes and reject repeated malformed requests.
- Use request IDs and structured audit logs.
- Implement timeouts and circuit breakers for model/object-storage dependencies.
- Prefer short-lived signed upload URLs.
- Add bot and abuse controls for public endpoints.
- Return stable error codes without leaking secrets or internal paths.
