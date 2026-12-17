---
type: outcome
created: 2026-12-17
---

# Frontier brief and creator-watcher fix (17/12/2026)

**Done**
- Research brief: [[frontier-brief-2026-12-17]] (Anthropic releases, top X posts 10-17 Dec, three YouTube methods mapped to training simulators). Linked from the creator themes page and Wiki/index.md.
- `_system/creator-intel/watch.py`: unread videos no longer drop out. New fixed floor `tracking_since: 2026-12-03` in creators.json. Guard test `test_unread_video_behind_moved_cursor_still_reported` returned [] on the old code, 5/5 tests pass after. Live run: 271 unread listed, 0 feeds failed. Backups: *.bak-20261217 beside each file.

**Still missing**
- 271-video backlog at 40 a run.
- Not committed or pushed to brain-1.

- Added on Phill's yes: `official.py` (Anthropic changelog RSS, 3/3 tests pass, live run listed 41 then 0 after --mark) and steps 6a-6c in the scheduled task (official releases, top X posts via 3 Exa searches, dated frontier brief). Task backup: SKILL.md.bak-20261217.

**Next action:** check the first run's refresh note on Tuesday 22/12/2026.
