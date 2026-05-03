# AI Guidance & Coding Standards

This document outlines the rules and constraints provided to AI assistants (Antigravity/Copilot) to ensure the system remains correct, maintainable, and safe.

## Core Principles

1.  **Safety First**: Never trust client input. Every API endpoint must validate its payload using schemas (Pydantic).
2.  **Explicit > Implicit**: Use Python type hints and explicit function signatures.
3.  **Readability**: Simple, predictable code is preferred over "clever" one-liners.
4.  **No Placeholders**: Always implement full logic. If a feature is deferred, mark it with a clear `TODO` and explanation.

## Backend (Python/Flask)

- **Models**: Use SQLAlchemy with clear relationship definitions.
- **Migrations**: Always use Alembic (or similar) or well-defined initialization scripts.
- **Error Handling**: Use custom exception classes and a centralized error handler to return consistent JSON errors (e.g., `{"error": "string", "details": {}}`).
- **Validation**: Pydantic models must match database constraints.
- **Logging**: Log all mutation operations (POST/PUT/DELETE) and unexpected errors.

## Frontend (React)

- **State Management**: Use React Hooks (useState, useMemo) effectively. Avoid external state management unless the complexity warrants it.
- **CSS**: Use CSS variables for a consistent design system. Follow BEM naming or similar organized structure.
- **Component Safety**: Validate props if using TypeScript (or PropTypes).
- **Feedback**: Every asynchronous action must have Loading and Error states.

## AI Constraints

- **Critique Generation**: When generating complex logic, provide a "Self-Correction" block explaining potential edge cases.
- **Test-Driven**: Prioritize writing unit tests for core business logic.
- **Refactoring**: If a function exceeds 30 lines, suggest a split.
