---
name: Decision (core / plan)
about: Something that needs sign-off before it proceeds.
title: "[decision] "
labels: "decision: core"
---

<!-- Lead with the decision block so any assistant can parse it and surface the
     choice to its operator. Set `awaiting` to whoever must act next, and make
     that person the issue assignee. Add the `preapproved` label + preapproved_by
     if you are pre-blessing the options so the other person can just pick. -->

```yaml
# decision
type: core              # core | plan
awaiting: "@handle"     # whose action we are waiting on (= issue assignee)
preapproved_by: "@handle"   # who preapproved all options; omit if not preapproved
options:                # omit for a yes/no approval rather than a choice
  A: "short label"
  B: "short label"
recommendation: "A"     # optional
```

## What is being decided

<one or two sentences, and why now>

## Options

<the realistic choices with trade-offs; mark your recommendation. Omit for yes/no.>

## Sign-off

- [ ] Tommy
- [ ] Will
