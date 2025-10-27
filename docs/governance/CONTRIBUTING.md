# Contributing to Talk2Car

Development guidelines for contributors.

## Code Style
- Kotlin with KtLint
- 4-space indentation
- Meaningful variable names
- 80-character line limit

## Branching Strategy
- feature/... for new features
- fix/... for bug fixes
- docs/... for documentation
- refactor/... for refactoring

## Commit Messages
Format: [TYPE] Description

Types:
- [FEAT] for features
- [FIX] for bug fixes
- [DOCS] for documentation
- [TEST] for tests
- [REFACTOR] for refactoring

## Testing Requirements
- 80%+ code coverage
- Unit tests for all features
- Integration tests for audio
- Run: ./gradlew test

## Pull Request Process
1. Create feature branch
2. Commit with messages
3. Ensure tests pass
4. Create PR with description
5. Address review comments
6. Squash and merge

See DEVELOPMENT_SETUP.md for environment setup.
