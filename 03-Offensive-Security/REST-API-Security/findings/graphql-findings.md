# GraphQL training labs

Five PortSwigger reports describe completed exercises. The public summary excludes credentials, exact attack requests and challenge answers.

| ID | Lab | Reported weakness | Recommended control |
| --- | --- | --- | --- |
| GQL-01 | Accessing private GraphQL posts | Private content/fields exposed | Enforce resolver-level object and field authorization. |
| GQL-02 | Accidental exposure of private GraphQL fields | Sensitive account fields exposed | Remove secret fields from public schema; authorize fields and mutations. |
| GQL-03 | Bypassing GraphQL brute force protections | Request-level controls insufficient for multiple operations | Limit authentication attempts per account and operation; cap query cost. |
| GQL-04 | Finding a hidden GraphQL endpoint | Hidden API and unauthorized operations reported | Inventory endpoints; enforce resolver authorization; restrict schema discovery. |
| GQL-05 | Performing CSRF exploits over GraphQL | State-changing requests lacked sufficient CSRF protection | Require CSRF protection for cookie-authenticated mutations; validate origins and content types. |
