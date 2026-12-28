# Contributing

Suggestions are welcome from anyone, including the people who make the tool.

## What a listing needs

1. **A working link** to the tool, or to its source repo if it has one. Link to the original, not a fork, and leave out affiliate and referral links.
2. **A clear fit with one section of the README.** Go by what the tool is mainly for, not a side feature.
3. **A plain one-line description** of what it does. If it needs a paid plan, say so.
4. **Your connection to it.** "I built it", "I work there" and "none" are all fine answers. We ask so readers and reviewers know who is recommending what.

You don't need to prove that you've used it, and it doesn't need to be popular or open source.

## What doesn't belong

- Tools with no clear use for people who create content, do knowledge work or ship ideas. Sales prospecting and lead generation are outside that scope.
- Thin wrappers around a single API call
- Tools that take deep engineering setup with no payoff for creators
- Papers, courses and guides, which go in [AI Learning Resources](https://github.com/conorbronsdon/ai-learning-resources)

A listing can be edited for length, moved to a better section, or removed if its link dies or its description stops being true.

## How to submit

**Open an issue.** The [tool suggestion form](https://github.com/conorbronsdon/ai-tools-for-creators/issues/new?template=suggest-a-tool.yml) asks for the four things above. One tool per issue.

**Or open a PR.** Add one row at the end of the right table in `README.md`:

```markdown
| [tool-name](https://github.com/someone/tool-name) | One line on what it does. | [@someone](https://github.com/someone) |
```

A small check runs on PRs. It reads the table format and looks for dead links among the lines you added. To run the format part yourself: `python scripts/check_list.py`.

Fixes to existing entries, such as a dead link or an outdated description, are just as welcome.

## The ✅ mark

✅ means the maintainer has used the tool in real work. Only the maintainer adds it, so please leave it out of your row. You don't need it to be listed.
