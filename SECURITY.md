# Security Policy

## Supported versions

Only the latest code on the default branch is supported. Older tags and forks
are not patched by the maintainers.

| Version | Supported |
| --- | --- |
| Default branch | Yes |
| Older releases | No |

## Scope

This is a local desktop game. It does not run a server, does not take accounts,
and does not send scores anywhere.

In scope:

- Bugs that let a crafted save file, maze, or catalog crash the game or write
  outside the intended save directory
- Unsafe handling of local paths or the SQLite database in `~/.pacman-python/`
- Dependency issues in the pinned pygame install path that affect players

Out of scope:

- Cheating, high-score editing, or changing your own local `pacman.db`
- Missing online accounts or a leaderboard (those features are not part of this
  project)
- Issues that only reproduce in a fork or with unreleased local changes
- Social-engineering requests for maintainer credentials

## Reporting a vulnerability

Please do **not** open a public issue for a security report.

Use one of these instead:

1. [GitHub private vulnerability reporting](https://docs.github.com/en/code-security/security-advisories/guidance-on-reporting-and-writing-information-about-vulnerabilities/privately-reporting-a-security-vulnerability)
   on this repository, if it is enabled.
2. If private reporting is not enabled, contact the repository owner through the
   contact listed on their GitHub profile. Do not include a proof of concept in
   a public place.

Include:

- A short description of the impact
- The version or commit you tested
- Your operating system and Python version
- Steps to reproduce, or a minimal save / catalog file
- Whether the issue is already public

## What to expect

- An acknowledgement within 7 days when the maintainer is available
- A decision on whether the report is in scope
- A fix or a documented workaround on the default branch when a fix is warranted
- Credit in the release notes if you want it

There is no bug-bounty program.
