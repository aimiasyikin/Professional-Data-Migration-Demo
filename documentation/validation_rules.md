# Data Validation Rules

| Dataset | Rule |
|---|---|
| Clients | Client ID must be unique |
| Clients | Client Name must not be blank |
| Clients | Email should follow valid format |
| Contacts | Client ID must exist in Clients |
| Matters | Matter ID must be unique |
| Matters | Client ID must exist in Clients |
| Matters | Open Date must be valid |
| Transactions | Transaction ID must be unique |
| Transactions | Matter ID must exist in Matters |
| Transactions | Amount must be numeric |
| Transactions | Transaction Date must be valid |

## Validation Status

Each validation rule produces either:

- PASS
- FAIL

Failed records should be reviewed before migration.
