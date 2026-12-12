# CHANGELOG

All notable development changes for `T000049-matrix-reasoning` are documented here.

## Unreleased - 2026-12-12

- Separated the experimental item bank from task 48. Added pentagons and new count, layout and rotation cycles.
- Balanced answer positions in each scored level and matched the browser schedule using seed 49049.
- Excluded practice from summary metrics. Kept the warning and full timeout separate and switched duration fields to seconds.
- Added session identity, ordered options and regression tests.

## [v0.1.0-dev] - 2026-04-16

### Added
- Matrix Reasoning task flow with fixation, blank screen, 3x3 matrix presentation, clock warning, practice feedback, and ITI phases.
- Deterministic 15-item short-form bank with 3 practice items and 12 scored items.
- Task-specific sampler simulation support for build, QA, and smoke testing.

### Changed
- Replaced the visual-world scaffold with a nonverbal matrix reasoning proxy built from runtime-generated geometric patterns and four-card answer selection.
- Reworked the runtime around sequential condition ordering so practice items always appear first.
- Updated the task metadata, triggers, README, reference notes, and queue-facing descriptors for Matrix Reasoning.

### Fixed
- Removed sentence-audio and object-card assumptions from the inherited scaffold.
- Aligned the practice feedback path, response timing, and simulation profile with the matrix reasoning workflow.
