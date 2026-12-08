# Threat model
Data flow: customer → order application → restricted customer database → authorized export → support staff → deletion.

Trust boundaries exist between public users and the application, and between the database and exported files.

| Threat | Asset | Proposed safeguard |
|---|---|---|
| Accidental public upload | Customer export | Restricted storage, review before sharing |
| Account takeover | Staff account | MFA and least privilege |
| Unauthorized modification | Export | Trusted hash baseline and access logging |
| Excess retention | Customer records | Retention schedule and deletion review |

These are hypothetical threats, not observed incidents.
