# Changelog

All notable changes to this project are documented in this file.
The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/).

## [0.3.0] - 2026-12-11

### Added
- **Rich console UI (roadmap Phase 3.5)**: new `src/utils/console.py` with a `Console`
  singleton and a rarity theme (S/A/B/C/D colors, gold/xp/life/damage/debug styles)
- Character/monster sheets rendered as adaptive Rich `Panel` + `Table` (stats,
  equipment grid, inventory grid) — width now adapts to the terminal
- Merchant store rendered as a Rich `Table` (price in green/red depending on funds)
- Fight intro shows both fighters side by side (`rich.Columns`), styled life bars,
  section headers with `console.rule()`
- `--debug` CLI flag (`uv run play.py --debug`) to enable debug commands in the game loop
- `CHANGELOG.md`, `.gitattributes` (LF line endings)
- 30 unit tests, all passing (`uv run pytest`)

### Fixed
- Crash on character death: `delete_save_file` used an undefined `character_uid` (NameError)
- Crash in `display_equipment` (`NotImplementedError` when a slot was occupied)
- Crashes on invalid numeric input / indexes everywhere: new `ask_int()` helper with
  bounds and re-prompt; invalid equipment/slot indexes no longer raise `IndexError`
- Merchant dialogue: broken `if`/`elif` chain, dead code after `return`, unbounded recursion
- `RecursionError` risk: `manage_inventory()`, `Character.save()`, `Merchant.dialogue()` now use loops
- `exit()` inside `fight()` replaced by a `"dead"` return value handled by the game loop
- Linux/macOS crash: imports used `src.Utils` (uppercase) while the package is `src/utils`;
  imports fixed and `sys.path.append` hacks removed
- Random explore monster was not scaled to the player: now uses `generate_ranged`
- Wrong stat name in the debug message of `upgrade_stats`

### Changed
- Dependencies unified in `pyproject.toml` (managed with uv): removed unused
  Flask/numpy/pandas/random2, deleted `requirements.txt`, `requires-python >= 3.10`
- Line endings normalized to LF; stray `nul` artifact removed
- Dead code removed: `Rarity.random_rarity` classmethod, `stat_modifier`, duplicate
  `color_from_rarity` x2, unused `inventory.py`, orphan imports, commented-out block
- `INVENTORY_SIZE` constant replaces hardcoded `4`
- `os.system('cls')` -> `console.clear()`; `print`/`input` -> `console.print`/`console.input`
- `Monster.generate_ranged(character, cr_range=...)` parameters renamed (shadowed builtins)

### Tests
- Repaired the broken test suite (wrong CR formula, 2-tuple `attack()`, `roll_d` called
  on Entity, `maxlevel` 20 vs 25, fragile sheet asserts) and added
  `src/utils/test_display.py` — **30 passed**
