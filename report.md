# Fork watch, 2026-12-21

Changes since the previous run (2026-12-14T13:26:53Z).

## Tests against the latest Home Assistant

- Home Assistant 2026.10.4: **failure**

```
ror: <module 'habluetooth.util' from '/opt/hostedtoolcache/Python/3.14.11/x64/lib/python3.14/site-packages/habluetooth/util.py'> does not have the attribute 'recover_adapter'
/opt/hostedtoolcache/Python/3.14.11/x64/lib/python3.14/unittest/mock.py:1480: AttributeError
_ ERROR at setup of test_spa_not_heated_by_a_heater_not_assigned_to_it[panel_objects0-0.2] _
        except (AttributeError, KeyError):
>           raise AttributeError(
E           AttributeError: <module 'habluetooth.util' from '/opt/hostedtoolcache/Python/3.14.11/x64/lib/python3.14/site-packages/habluetooth/util.py'> does not have the attribute 'recover_adapter'
/opt/hostedtoolcache/Python/3.14.11/x64/lib/python3.14/unittest/mock.py:1480: AttributeError
_ ERROR at setup of test_spa_heated_by_a_heater_not_assigned_to_it[panel_objects0-0.2] _
        except (AttributeError, KeyError):
>           raise AttributeError(
E           AttributeError: <module 'habluetooth.util' from '/opt/hostedtoolcache/Python/3.14.11/x64/lib/python3.14/site-packages/habluetooth/util.py'> does not have the attribute 'recover_adapter'
/opt/hostedtoolcache/Python/3.14.11/x64/lib/python3.14/unittest/mock.py:1480: AttributeError
_ ERROR at setup of test_nothing_reported_while_the_spa_doesnt_need_heat[panel_objects0-0.2] _
        except (AttributeError, KeyError):
>           raise AttributeError(
E           AttributeError: <module 'habluetooth.util' from '/opt/hostedtoolcache/Python/3.14.11/x64/lib/python3.14/site-packages/habluetooth/util.py'> does not have the attribute 'recover_adapter'
/opt/hostedtoolcache/Python/3.14.11/x64/lib/python3.14/unittest/mock.py:1480: AttributeError
_ ERROR at setup of test_pool_only_heater_with_no_spa_heat_source[panel_objects0] _
        except (AttributeError, KeyError):
>           raise AttributeError(
E           AttributeError: <module 'habluetooth.util' from '/opt/hostedtoolcache/Python/3.14.11/x64/lib/python3.14/site-packages/habluetooth/util.py'> does not have the attribute 'recover_adapter'
/opt/hostedtoolcache/Python/3.14.11/x64/lib/python3.14/unittest/mock.py:1480: AttributeError
________ ERROR at setup of test_issues_of_earlier_versions_are_removed _________
        except (AttributeError, KeyError):
>           raise AttributeError(
E           AttributeError: <module 'habluetooth.util' from '/opt/hostedtoolcache/Python/3.14.11/x64/lib/python3.14/site-packages/habluetooth/util.py'> does not have the attribute 'recover_adapter'
/opt/hostedtoolcache/Python/3.14.11/x64/lib/python3.14/unittest/mock.py:1480: AttributeError
_ ERROR at setup of test_nothing_reported_while_disconnected[panel_objects0-0.5] _
        except (AttributeError, KeyError):
>           raise AttributeError(
E           AttributeError: <module 'habluetooth.util' from '/opt/hostedtoolcache/Python/3.14.11/x64/lib/python3.14/site-packages/habluetooth/util.py'> does not have the attribute 'recover_adapter'
/opt/hostedtoolcache/Python/3.14.11/x64/lib/python3.14/unittest/mock.py:1480: AttributeError
```

## Forks with new commits

### [josehumbertoco/intellicenter](https://github.com/josehumbertoco/intellicenter) (fork of dwradcliffe/intellicenter)

- `fix/ha-2026.11-native-temps-async-services` (new branch), 5 commit(s) of its own:
  - 2026-09-19 [`f409647`](https://github.com/josehumbertoco/intellicenter/commit/f409647) fixes & improvements (josehumbertoco)
  - 2026-09-19 [`39190bf`](https://github.com/josehumbertoco/intellicenter/commit/39190bf) version bump 2.1.0 (josehumbertoco)
  - 2026-09-23 [`8694fbc`](https://github.com/josehumbertoco/intellicenter/commit/8694fbc) 2.1.1: replace deprecated CONCENTRATION_PARTS_PER_MILLION; point metadata at fork (josehumbertoco)
  - 2026-12-16 [`2a7c99f`](https://github.com/josehumbertoco/intellicenter/commit/2a7c99f) 2.2.0: native water heater temperatures, async service calls, minor fixes (claude)
  - 2026-12-16 [`2d99495`](https://github.com/josehumbertoco/intellicenter/commit/2d99495) tests: close the fake server's side of a client connection (josehumbertoco)
- `main` (updated), 4 commit(s) of its own:
  - 2026-12-16 [`2a7c99f`](https://github.com/josehumbertoco/intellicenter/commit/2a7c99f) 2.2.0: native water heater temperatures, async service calls, minor fixes (claude)
  - 2026-12-16 [`2d99495`](https://github.com/josehumbertoco/intellicenter/commit/2d99495) tests: close the fake server's side of a client connection (josehumbertoco)
  - 2026-12-16 [`7644dea`](https://github.com/josehumbertoco/intellicenter/commit/7644dea) Merge pull request #1 from josehumbertoco/fix/ha-2026.11-native-temps-async-services (josehumbertoco)
  - 2026-12-16 [`611ecf2`](https://github.com/josehumbertoco/intellicenter/commit/611ecf2) README: rewrite for this fork; Marketplace install, requirements, credits (josehumbertoco)

### [joyfulhouse/intellicenter](https://github.com/joyfulhouse/intellicenter) (fork of dwradcliffe/intellicenter)

- `feature/evidence-capture` (new branch), 30 commit(s) of its own:
  - 2026-06-01 [`ee4b5f2`](https://github.com/joyfulhouse/intellicenter/commit/ee4b5f2) chore: modernize integration types against HA 2026.5.x API (#55) (#60) (btli)
  - 2026-06-01 [`9d23915`](https://github.com/joyfulhouse/intellicenter/commit/9d23915) docs: changelog for dependency-aware detection (#57) and type modernization (#55) (#61) (btli)
  - 2026-06-01 [`78c77ef`](https://github.com/joyfulhouse/intellicenter/commit/78c77ef) fix: defer PMPCIRC number entity until parent pump is known (#62) (btli)
  - 2026-06-01 [`fcdba40`](https://github.com/joyfulhouse/intellicenter/commit/fcdba40) feat: System Mode sensor (Auto/Service/Timeout) (#63) (btli)
  - 2026-06-01 [`9be678e`](https://github.com/joyfulhouse/intellicenter/commit/9be678e) fix: version is 3.7.0, not 3.8.0 (#64) (btli)
  - 2026-06-02 [`93b1b1e`](https://github.com/joyfulhouse/intellicenter/commit/93b1b1e) docs: finalize 3.7.0 changelog for stable release (#65) (btli)
  - 2026-06-02 [`b807360`](https://github.com/joyfulhouse/intellicenter/commit/b807360) docs: credit @jbonta (HCOMBO) and @merritt925 (retry fix) in 3.7.0 (#66) (btli)
  - 2026-06-02 [`05d75cb`](https://github.com/joyfulhouse/intellicenter/commit/05d75cb) chore: drop pyintellicenter mypy skip, pin >=0.1.19 (#35 follow-up) (#67) (btli)
  - 2026-06-02 [`37cec77`](https://github.com/joyfulhouse/intellicenter/commit/37cec77) docs: bump pyintellicenter pin references to >=0.1.19 (#68) (btli)
  - 2026-06-02 [`6094208`](https://github.com/joyfulhouse/intellicenter/commit/6094208) docs: add Buy Me a Coffee supporter link + FUNDING.yml (#69) (btli)
  - 2026-06-02 [`bf8d46f`](https://github.com/joyfulhouse/intellicenter/commit/bf8d46f) docs: enable GitHub Sponsors + Ko-fi funding (replace Buy Me a Coffee) (#70) (btli)
  - 2026-06-03 [`d8e7434`](https://github.com/joyfulhouse/intellicenter/commit/d8e7434) chore: standardize docs, license, funding, and CODEOWNERS (#71) (btli)
  - 2026-06-10 [`5c6539f`](https://github.com/joyfulhouse/intellicenter/commit/5c6539f) fix: code-review hardening — availability, dead cover platform, flow crashes, unit-aware limits, command error handling  (btli)
  - 2026-06-10 [`b99389b`](https://github.com/joyfulhouse/intellicenter/commit/b99389b) chore: bump version to 3.8.0b1 (pre-release) (#73) (btli)
  - 2026-06-23 [`bb339f7`](https://github.com/joyfulhouse/intellicenter/commit/bb339f7) feat(sensor): per-body Last Temp sensor (LSTTMP) + 3.8.0b2 (#77) (btli)
  - 2026-06-23 [`d65121c`](https://github.com/joyfulhouse/intellicenter/commit/d65121c) chore: release 3.8.0 (#78) (btli)
  - 2026-07-04 [`3bd1c06`](https://github.com/joyfulhouse/intellicenter/commit/3bd1c06) fix(sensor): map hardware SERVICE='TIMOUT' to timeout system mode (#82) (btli)
  - 2026-07-04 [`39f622c`](https://github.com/joyfulhouse/intellicenter/commit/39f622c) chore: release 3.8.1b1 (pre-release) (#83) (btli)
  - 2026-07-05 [`3896ed9`](https://github.com/joyfulhouse/intellicenter/commit/3896ed9) chore: release 3.8.1 (#84) (btli)
  - 2026-07-11 [`63d8771`](https://github.com/joyfulhouse/intellicenter/commit/63d8771) docs(readme): add circulation watchdog automation example (#85) (btli)
  - 2026-07-11 [`0f68643`](https://github.com/joyfulhouse/intellicenter/commit/0f68643) docs(valves): correct ASSIGN mischaracterization; mark design superseded (#87) (btli)
  - 2026-07-11 [`b9d1ad7`](https://github.com/joyfulhouse/intellicenter/commit/b9d1ad7) feat(binary_sensor): built-in 'Not in Auto' panel-mode problem sensor (#88) (btli)
  - 2026-07-12 [`9df14c7`](https://github.com/joyfulhouse/intellicenter/commit/9df14c7) chore: Update docs to mention upgrading firmware before getting started (#89) (bhamiltoncx)
  - 2026-07-12 [`d928cfb`](https://github.com/joyfulhouse/intellicenter/commit/d928cfb) feat: firmware advisory — Repairs warning for known-issue firmware (#101) (#102) (btli)
  - 2026-07-12 [`e622f5a`](https://github.com/joyfulhouse/intellicenter/commit/e622f5a) fix: covers STATUS/POSIT semantics, heater cross-body detection, config-flow firmware warning (#103) (btli)
  - 2026-07-12 [`fa3ded1`](https://github.com/joyfulhouse/intellicenter/commit/fa3ded1) docs(readme): What's New for v3.9.0; covers row reflects POSIT semantics (#104) (btli)
  - 2026-07-13 [`5e98363`](https://github.com/joyfulhouse/intellicenter/commit/5e98363) feat: roadmap #91–#100 — schedules, egg timers, all circuits, light enhancements, chemistry, solar heat, diagnostics, pu (btli)
  - 2026-07-13 [`5beaf36`](https://github.com/joyfulhouse/intellicenter/commit/5beaf36) chore: release 3.10.0b1 (pre-release) (#106) (btli)
  - 2026-07-13 [`a17670d`](https://github.com/joyfulhouse/intellicenter/commit/a17670d) fix: covers no longer go unavailable when STATUS reads OFF (#107) (#108) (btli)
  - 2026-07-13 [`4f943e9`](https://github.com/joyfulhouse/intellicenter/commit/4f943e9) chore: release 3.10.0b2 (pre-release) (#109) (btli)
- `fix/clearer-refusals` (new branch), 30 commit(s) of its own:
  - 2026-06-01 [`ee4b5f2`](https://github.com/joyfulhouse/intellicenter/commit/ee4b5f2) chore: modernize integration types against HA 2026.5.x API (#55) (#60) (btli)
  - 2026-06-01 [`9d23915`](https://github.com/joyfulhouse/intellicenter/commit/9d23915) docs: changelog for dependency-aware detection (#57) and type modernization (#55) (#61) (btli)
  - 2026-06-01 [`78c77ef`](https://github.com/joyfulhouse/intellicenter/commit/78c77ef) fix: defer PMPCIRC number entity until parent pump is known (#62) (btli)
  - 2026-06-01 [`fcdba40`](https://github.com/joyfulhouse/intellicenter/commit/fcdba40) feat: System Mode sensor (Auto/Service/Timeout) (#63) (btli)
  - 2026-06-01 [`9be678e`](https://github.com/joyfulhouse/intellicenter/commit/9be678e) fix: version is 3.7.0, not 3.8.0 (#64) (btli)
  - 2026-06-02 [`93b1b1e`](https://github.com/joyfulhouse/intellicenter/commit/93b1b1e) docs: finalize 3.7.0 changelog for stable release (#65) (btli)
  - 2026-06-02 [`b807360`](https://github.com/joyfulhouse/intellicenter/commit/b807360) docs: credit @jbonta (HCOMBO) and @merritt925 (retry fix) in 3.7.0 (#66) (btli)
  - 2026-06-02 [`05d75cb`](https://github.com/joyfulhouse/intellicenter/commit/05d75cb) chore: drop pyintellicenter mypy skip, pin >=0.1.19 (#35 follow-up) (#67) (btli)
  - 2026-06-02 [`37cec77`](https://github.com/joyfulhouse/intellicenter/commit/37cec77) docs: bump pyintellicenter pin references to >=0.1.19 (#68) (btli)
  - 2026-06-02 [`6094208`](https://github.com/joyfulhouse/intellicenter/commit/6094208) docs: add Buy Me a Coffee supporter link + FUNDING.yml (#69) (btli)
  - 2026-06-02 [`bf8d46f`](https://github.com/joyfulhouse/intellicenter/commit/bf8d46f) docs: enable GitHub Sponsors + Ko-fi funding (replace Buy Me a Coffee) (#70) (btli)
  - 2026-06-03 [`d8e7434`](https://github.com/joyfulhouse/intellicenter/commit/d8e7434) chore: standardize docs, license, funding, and CODEOWNERS (#71) (btli)
  - 2026-06-10 [`5c6539f`](https://github.com/joyfulhouse/intellicenter/commit/5c6539f) fix: code-review hardening — availability, dead cover platform, flow crashes, unit-aware limits, command error handling  (btli)
  - 2026-06-10 [`b99389b`](https://github.com/joyfulhouse/intellicenter/commit/b99389b) chore: bump version to 3.8.0b1 (pre-release) (#73) (btli)
  - 2026-06-23 [`bb339f7`](https://github.com/joyfulhouse/intellicenter/commit/bb339f7) feat(sensor): per-body Last Temp sensor (LSTTMP) + 3.8.0b2 (#77) (btli)
  - 2026-06-23 [`d65121c`](https://github.com/joyfulhouse/intellicenter/commit/d65121c) chore: release 3.8.0 (#78) (btli)
  - 2026-07-04 [`3bd1c06`](https://github.com/joyfulhouse/intellicenter/commit/3bd1c06) fix(sensor): map hardware SERVICE='TIMOUT' to timeout system mode (#82) (btli)
  - 2026-07-04 [`39f622c`](https://github.com/joyfulhouse/intellicenter/commit/39f622c) chore: release 3.8.1b1 (pre-release) (#83) (btli)
  - 2026-07-05 [`3896ed9`](https://github.com/joyfulhouse/intellicenter/commit/3896ed9) chore: release 3.8.1 (#84) (btli)
  - 2026-07-11 [`63d8771`](https://github.com/joyfulhouse/intellicenter/commit/63d8771) docs(readme): add circulation watchdog automation example (#85) (btli)
  - 2026-07-11 [`0f68643`](https://github.com/joyfulhouse/intellicenter/commit/0f68643) docs(valves): correct ASSIGN mischaracterization; mark design superseded (#87) (btli)
  - 2026-07-11 [`b9d1ad7`](https://github.com/joyfulhouse/intellicenter/commit/b9d1ad7) feat(binary_sensor): built-in 'Not in Auto' panel-mode problem sensor (#88) (btli)
  - 2026-07-12 [`9df14c7`](https://github.com/joyfulhouse/intellicenter/commit/9df14c7) chore: Update docs to mention upgrading firmware before getting started (#89) (bhamiltoncx)
  - 2026-07-12 [`d928cfb`](https://github.com/joyfulhouse/intellicenter/commit/d928cfb) feat: firmware advisory — Repairs warning for known-issue firmware (#101) (#102) (btli)
  - 2026-07-12 [`e622f5a`](https://github.com/joyfulhouse/intellicenter/commit/e622f5a) fix: covers STATUS/POSIT semantics, heater cross-body detection, config-flow firmware warning (#103) (btli)
  - 2026-07-12 [`fa3ded1`](https://github.com/joyfulhouse/intellicenter/commit/fa3ded1) docs(readme): What's New for v3.9.0; covers row reflects POSIT semantics (#104) (btli)
  - 2026-07-13 [`5e98363`](https://github.com/joyfulhouse/intellicenter/commit/5e98363) feat: roadmap #91–#100 — schedules, egg timers, all circuits, light enhancements, chemistry, solar heat, diagnostics, pu (btli)
  - 2026-07-13 [`5beaf36`](https://github.com/joyfulhouse/intellicenter/commit/5beaf36) chore: release 3.10.0b1 (pre-release) (#106) (btli)
  - 2026-07-13 [`a17670d`](https://github.com/joyfulhouse/intellicenter/commit/a17670d) fix: covers no longer go unavailable when STATUS reads OFF (#107) (#108) (btli)
  - 2026-07-13 [`4f943e9`](https://github.com/joyfulhouse/intellicenter/commit/4f943e9) chore: release 3.10.0b2 (pre-release) (#109) (btli)
- `release/3.14.0` (new branch), 30 commit(s) of its own:
  - 2026-06-01 [`ee4b5f2`](https://github.com/joyfulhouse/intellicenter/commit/ee4b5f2) chore: modernize integration types against HA 2026.5.x API (#55) (#60) (btli)
  - 2026-06-01 [`9d23915`](https://github.com/joyfulhouse/intellicenter/commit/9d23915) docs: changelog for dependency-aware detection (#57) and type modernization (#55) (#61) (btli)
  - 2026-06-01 [`78c77ef`](https://github.com/joyfulhouse/intellicenter/commit/78c77ef) fix: defer PMPCIRC number entity until parent pump is known (#62) (btli)
  - 2026-06-01 [`fcdba40`](https://github.com/joyfulhouse/intellicenter/commit/fcdba40) feat: System Mode sensor (Auto/Service/Timeout) (#63) (btli)
  - 2026-06-01 [`9be678e`](https://github.com/joyfulhouse/intellicenter/commit/9be678e) fix: version is 3.7.0, not 3.8.0 (#64) (btli)
  - 2026-06-02 [`93b1b1e`](https://github.com/joyfulhouse/intellicenter/commit/93b1b1e) docs: finalize 3.7.0 changelog for stable release (#65) (btli)
  - 2026-06-02 [`b807360`](https://github.com/joyfulhouse/intellicenter/commit/b807360) docs: credit @jbonta (HCOMBO) and @merritt925 (retry fix) in 3.7.0 (#66) (btli)
  - 2026-06-02 [`05d75cb`](https://github.com/joyfulhouse/intellicenter/commit/05d75cb) chore: drop pyintellicenter mypy skip, pin >=0.1.19 (#35 follow-up) (#67) (btli)
  - 2026-06-02 [`37cec77`](https://github.com/joyfulhouse/intellicenter/commit/37cec77) docs: bump pyintellicenter pin references to >=0.1.19 (#68) (btli)
  - 2026-06-02 [`6094208`](https://github.com/joyfulhouse/intellicenter/commit/6094208) docs: add Buy Me a Coffee supporter link + FUNDING.yml (#69) (btli)
  - 2026-06-02 [`bf8d46f`](https://github.com/joyfulhouse/intellicenter/commit/bf8d46f) docs: enable GitHub Sponsors + Ko-fi funding (replace Buy Me a Coffee) (#70) (btli)
  - 2026-06-03 [`d8e7434`](https://github.com/joyfulhouse/intellicenter/commit/d8e7434) chore: standardize docs, license, funding, and CODEOWNERS (#71) (btli)
  - 2026-06-10 [`5c6539f`](https://github.com/joyfulhouse/intellicenter/commit/5c6539f) fix: code-review hardening — availability, dead cover platform, flow crashes, unit-aware limits, command error handling  (btli)
  - 2026-06-10 [`b99389b`](https://github.com/joyfulhouse/intellicenter/commit/b99389b) chore: bump version to 3.8.0b1 (pre-release) (#73) (btli)
  - 2026-06-23 [`bb339f7`](https://github.com/joyfulhouse/intellicenter/commit/bb339f7) feat(sensor): per-body Last Temp sensor (LSTTMP) + 3.8.0b2 (#77) (btli)
  - 2026-06-23 [`d65121c`](https://github.com/joyfulhouse/intellicenter/commit/d65121c) chore: release 3.8.0 (#78) (btli)
  - 2026-07-04 [`3bd1c06`](https://github.com/joyfulhouse/intellicenter/commit/3bd1c06) fix(sensor): map hardware SERVICE='TIMOUT' to timeout system mode (#82) (btli)
  - 2026-07-04 [`39f622c`](https://github.com/joyfulhouse/intellicenter/commit/39f622c) chore: release 3.8.1b1 (pre-release) (#83) (btli)
  - 2026-07-05 [`3896ed9`](https://github.com/joyfulhouse/intellicenter/commit/3896ed9) chore: release 3.8.1 (#84) (btli)
  - 2026-07-11 [`63d8771`](https://github.com/joyfulhouse/intellicenter/commit/63d8771) docs(readme): add circulation watchdog automation example (#85) (btli)
  - 2026-07-11 [`0f68643`](https://github.com/joyfulhouse/intellicenter/commit/0f68643) docs(valves): correct ASSIGN mischaracterization; mark design superseded (#87) (btli)
  - 2026-07-11 [`b9d1ad7`](https://github.com/joyfulhouse/intellicenter/commit/b9d1ad7) feat(binary_sensor): built-in 'Not in Auto' panel-mode problem sensor (#88) (btli)
  - 2026-07-12 [`9df14c7`](https://github.com/joyfulhouse/intellicenter/commit/9df14c7) chore: Update docs to mention upgrading firmware before getting started (#89) (bhamiltoncx)
  - 2026-07-12 [`d928cfb`](https://github.com/joyfulhouse/intellicenter/commit/d928cfb) feat: firmware advisory — Repairs warning for known-issue firmware (#101) (#102) (btli)
  - 2026-07-12 [`e622f5a`](https://github.com/joyfulhouse/intellicenter/commit/e622f5a) fix: covers STATUS/POSIT semantics, heater cross-body detection, config-flow firmware warning (#103) (btli)
  - 2026-07-12 [`fa3ded1`](https://github.com/joyfulhouse/intellicenter/commit/fa3ded1) docs(readme): What's New for v3.9.0; covers row reflects POSIT semantics (#104) (btli)
  - 2026-07-13 [`5e98363`](https://github.com/joyfulhouse/intellicenter/commit/5e98363) feat: roadmap #91–#100 — schedules, egg timers, all circuits, light enhancements, chemistry, solar heat, diagnostics, pu (btli)
  - 2026-07-13 [`5beaf36`](https://github.com/joyfulhouse/intellicenter/commit/5beaf36) chore: release 3.10.0b1 (pre-release) (#106) (btli)
  - 2026-07-13 [`a17670d`](https://github.com/joyfulhouse/intellicenter/commit/a17670d) fix: covers no longer go unavailable when STATUS reads OFF (#107) (#108) (btli)
  - 2026-07-13 [`4f943e9`](https://github.com/joyfulhouse/intellicenter/commit/4f943e9) chore: release 3.10.0b2 (pre-release) (#109) (btli)

## Our pull requests upstream

- [dwradcliffe/intellicenter#50](https://github.com/dwradcliffe/intellicenter/pull/50) Detect a silent IntelliCenter connection and reconnect by briansteven (open, updated 2026-12-14)
  - comment by parnic (2026-12-14): I'm seeing the same failure on IC 1.064. It froze for about 3 days starting Nov 26 and again early this morning (Dec 14)

## Other pull requests (new or updated)

- [dwradcliffe/intellicenter#57](https://github.com/dwradcliffe/intellicenter/pull/57) Detect dead connections with a keepalive probe by parnic (closed, updated 2026-12-14)
- [joyfulhouse/intellicenter#226](https://github.com/joyfulhouse/intellicenter/pull/226) chore(release): prepare IntelliCenter 3.14.0 by btli (open, updated 2026-12-18)
- [joyfulhouse/intellicenter#228](https://github.com/joyfulhouse/intellicenter/pull/228) Explain refused writes and unknown heater activity (#183, #185, #186) by btli (open, updated 2026-12-18)
- [joyfulhouse/intellicenter#227](https://github.com/joyfulhouse/intellicenter/pull/227) Add opt-in evidence capture to diagnostics (#218, #214, #187, #186, #185, #183) by btli (open, updated 2026-12-18)

## New issues

None.

## New releases

None.
