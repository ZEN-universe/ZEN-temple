## Changelog

## v0.10.5 (2026-12-09)

- Update ZEN-explorer to [version 0.9.20](https://github.com/ZEN-universe/ZEN-explorer/releases/tag/v0.9.20).

## v0.10.4 (2026-12-08)

- open release PRs for new ZEN-explorer releases and pin the bundled ZEN-explorer version
- Update ZEN-explorer to [version 0.9.18](https://github.com/ZEN-universe/ZEN-explorer/releases/tag/v0.9.18).

## v0.10.3 (2026-12-04)

- fix mypy errors from typed zen-garden 3.4 and remove unused models/solution.py
- fix next-version bump after a full release in release workflow
- Update ZEN-explorer to [version 0.9.16](https://github.com/ZEN-universe/ZEN-explorer/releases/tag/v0.9.16).

## v0.10.2 (2026-09-08)

- Update pyproject.toml version and CHANGELOG.md for v0.10.2.dev1
- fix to show correct carrier in production map
- Update ZEN-explorer to [version 0.9.15](https://github.com/ZEN-universe/ZEN-explorer/releases/tag/v0.9.15).

## v0.10.2.dev1 (2026-09-08)

- fix to show correct carrier in production map
- Update ZEN-explorer to [version 0.9.15](https://github.com/ZEN-universe/ZEN-explorer/releases/tag/v0.9.15).

## v0.10.1.dev3 (2026-09-07)

- Release v0.10.1.dev3
- Improve release workflow README
- Update ZEN-explorer to [version 0.9.15](https://github.com/ZEN-universe/ZEN-explorer/releases/tag/v0.9.15).

## v0.10.1.dev3 (2026-09-07)

- Improve release workflow README
- Update ZEN-explorer to [version 0.9.15](https://github.com/ZEN-universe/ZEN-explorer/releases/tag/v0.9.15).

## v0.10.1.dev2 (2026-09-07)

- Release v0.10.1.dev2
- Release v0.10.0.dev1
- Update ZEN-explorer to [version 0.9.15](https://github.com/ZEN-universe/ZEN-explorer/releases/tag/v0.9.15).

## v0.10.1.dev2 (2026-09-07)

- Release v0.10.0.dev1
- Update ZEN-explorer to [version 0.9.15](https://github.com/ZEN-universe/ZEN-explorer/releases/tag/v0.9.15).

## v0.10.0.dev1 (2026-09-07)

- fix indexing, carrier selection, helpers, fetch explorer pages, improve readme
- fix indexing, carrier selection, helpers, fetch explorer without running frontend, improve readme
- Update ZEN-explorer to [version 0.9.15](https://github.com/ZEN-universe/ZEN-explorer/releases/tag/v0.9.15).

## 0.10.1 (2026-09-07)

- Summarize your changes ...

## v0.10.0 (2026-09-03)

- Adapt ZEN-temple to the changes in ZEN-garden for v3
- Visualization CLI is moved from ZEN-garden to ZEN-temple to remove the circular dependency, which prohibited for publication on conda.

## v0.9.6 (2026-06-30)

- Open ZEN-explorer overview page when starting visualization platform.
- Update ZEN-explorer to [version 0.9.11](https://github.com/ZEN-universe/ZEN-explorer/releases/tag/v0.9.11).

## v0.9.4 (2026-06-23)

- Add new release workflow via GitHub Actions and PRs.
- Install imagemagick and ffmpeg to build ZEN-explorer.
- Move logic to compute energy balance from ZEN-garden.
- Update ZEN-explorer to [version 0.9.9](https://github.com/ZEN-universe/ZEN-explorer/releases/tag/v0.9.9).

## 0.9.3 (2026-03-31)

- Update ZEN-explorer to version 0.9.5.

## 0.9.2 (2026-02-27)

- Update ZEN-explorer to version 0.9.3.

## 0.9.0 (2026-01-05)

- Refactor: move controller logic out of repository.
- Add carrier filter to the endpoints `full_ts` and `total`.
- Use ZEN-garden's index parameter to filter by carriers.
- Validate scenario_name.
- Disable ZEN-garden's cache to reduce memory usage.
- [total] Return empty string when dataframe is empty.

## 0.8.0 (2025-11-24)

- Add objective to SolutionDetail.
- Use LRU cache with appropriate max_size for caching solution details.
- Create debug mode with endpoint to get cache statistics.
- Update ZEN-explorer to v0.8.0, which appears now in an overall new design.
- Test ZEN-temple with Python 3.13.

## 0.7.5 (2025-10-27)

- Update ZEN-explorer to v0.7.6.

## 0.7.4 (2025-10-15)

- Update import of ZEN-garden's `default_config` to new location.

## 0.7.3 (2025-10-02)

- Check whether corresponding scenario folders exist when loading solutions list.
- Skip model folders and show user-friendly error when loading results for a non-existing solution.
- [Nodal] Add duals to energy balance response.

## 0.7.2 (2025-09-22)

- [Nodal, Storage] Quantify timeseries data to reduce network bandwidth.

## 0.7.1 (2025-08-15)

- Pass `convert_to_yearly_unit=True` argument to `results.get_unit`.

## 0.7.0 (2025-08-15)

- Download multiple components at once for get_full_ts and get_total.
- Define number of significant digits in the CSV responses.

## 0.6.2 (2025-06-21)

- Fix no_open_browser option in CLI.
- Do not load import, export, and demand dataframes when loading solution detail.
- Fix #22 by removing unused components property from SolutionDetail.

## 0.6.1 (2025-05-28)

- Make package PEP 561 compliant.
- Add CLI argument to pass a file descriptor to the server process.

## 0.6.0 (2025-05-27)

- Change folder structure for a flat layout by moving `src/zen_temple` to `zen_temple`.
- Add script to automatically run `mypy` on every push to the server.
- Add CLI interface to ZEN temple

## 0.5.0 (2025-05-01)

- Update ZEN Explorer to v0.5.0.

## 0.4.3 (2025-04-03)

- Fix "years stay on x-axis".
- Fix scaleY labels that did not update.
- Load data for storage data all in parallel.
- Show correct unit.

## 0.4.2 (2025-04-02)

- Fix some errors regarding scenarios and simplify scenario settings such as carriers etc.
- Fix error if time series is empty.
- Fix that conversion to reference year happens twice.

## 0.4.0 (2025-03-12)

- Hide results that are numerically insignificant.
- Fix error in `get_full_ts` when there is no data.
- Update ZEN Explorer to v0.4.0
- Set correct version tag in `pyproject.toml`
