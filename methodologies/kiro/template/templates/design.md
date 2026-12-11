# Design: <feature-name>

## Overview
<How the feature works, in a paragraph. Link to requirements.md.>

## Architecture
```mermaid
flowchart LR
  A[<entry point>] --> B[<component>] --> C[(<storage>)]
```

## Components and Interfaces
### <Component>
- Responsibility: <…>
- Interface: `<signature or endpoint>`
- Satisfies: <criterion ids>

## Data Models
```
<types, fields, constraints>
```

## Error Handling
| Condition | Behaviour | Criterion |
|-----------|-----------|-----------|
| <invalid input> | <message, exit code / status> | <id> |

## Testing Strategy
- Unit: <what>
- Integration: <what>
- Each acceptance criterion maps to at least one test.
