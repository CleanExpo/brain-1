---
title: Academy Dashboard
type: dashboard
tags: [academy, dashboard]
updated: 2026-07-12
---

# 📊 Academy Dashboard (Dataview)

Auto-updating views of every Academy source, driven from page frontmatter. These queries
render as live tables **only if the [Dataview](https://github.com/blacksmithgu/obsidian-dataview)
community plugin is installed** (Settings → Community plugins → Browse → "Dataview" → Install → Enable).
Without it, the blocks below show as inert code — the static [[Academy MOC]] and [[index]] still work.

Once new sources are added in Phase 2, these tables update automatically — no re-editing.

## All sources by domain
```dataview
TABLE WITHOUT ID
  link(file.link, title) AS "Source",
  institution AS "Institution",
  source_type AS "Type",
  evidence_grade AS "Grade"
FROM "Wiki/knowledge"
WHERE domain
SORT domain ASC, evidence_grade ASC
```

## Source count + grade mix per domain
```dataview
TABLE
  length(rows) AS "Sources",
  length(filter(rows.evidence_grade, (g) => startswith(g, "A"))) AS "A-grade",
  length(filter(rows.evidence_grade, (g) => startswith(g, "B"))) AS "B-grade"
FROM "Wiki/knowledge"
WHERE domain
GROUP BY domain
SORT length(rows) DESC
```

## Highest-authority sources (A1 only)
```dataview
LIST link(file.link, title)
FROM "Wiki/knowledge"
WHERE evidence_grade = "A1"
SORT domain ASC
```

## Sources grounding RestoreAssist
```dataview
TABLE WITHOUT ID link(file.link, title) AS "Source", domain AS "Domain", evidence_grade AS "Grade"
FROM "Wiki/knowledge"
WHERE contains(grounds, "restoreassist")
SORT domain ASC
```
