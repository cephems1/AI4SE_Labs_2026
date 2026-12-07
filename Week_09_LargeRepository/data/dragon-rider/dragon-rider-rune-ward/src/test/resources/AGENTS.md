<!-- Created by: Copilot SDK Assistant (model name unavailable in runtime context) -->

# Local Guidance: `dragon-rider-rune-ward/src/test/resources`

Follow the applicable ancestor `AGENTS.md` instructions. This file adds context for this directory and its descendants.

## Directory context
- This directory contains test-only resources and fixtures. Keep them deterministic and clearly test-scoped; use dummy values rather than real credentials.
- Files here include `applicationContext-dragon-rider-placeholder.xml`, `applicationContext-dragon-rider-rune-ward-test.xml`, `applicationContext-no-annotation.xml`, `dragon-rider-test.xml`, `springctx-dragonridertags-1.xml`, `springctx-dragonridertags-2.xml` (+1 more).

## Repository rules
- This is a legacy multi-module Maven project. The parent POM is authoritative for module membership, shared dependency versions, and compiler settings; retain Java 8 source/target compatibility.
- Keep changes inside this DragonRider checkout and the module responsible for the behavior. Preserve public APIs, feature/property semantics, persistence interfaces, and existing serialized or database formats unless the task explicitly changes them.
- For a storage adapter, maintain the contracts defined by `dragon-rider-core`; do not silently change behavior across other adapters. Update focused tests and relevant fixtures when behavior or a schema changes.
- Tests use the existing Maven/JUnit 4 setup. Start with `mvn -pl <module> -am test` from this repository root; inspect that module's POM and tests first because some adapters may require backend-specific services or fixtures. Run broader reactor tests when the change warrants it.
- Avoid unrelated dependency/version upgrades and unrelated formatting. Keep credentials and real service secrets out of source, test fixtures, and generated documentation.
