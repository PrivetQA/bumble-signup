# Bumble signup

This skill registers a Bumble account and fills the profile, from **Create an account** until the People tab is on screen.

The instructions are `.agents/skills/bumble-signup/SKILL.md`. The screens are `.agents/skills/bumble-signup/registration.md`.

Raw file: https://raw.githubusercontent.com/PrivetQA/bumble-signup/main/.agents/skills/bumble-signup/SKILL.md

Warming is https://github.com/PrivetQA/bumble-warm

## Use with any agent

Point the agent at this repository, or give it the raw URL above. The hand for taps is the device-hand skill. A puzzle or a captcha is the app-puzzle skill.

- `.agents/skills/bumble-signup/SKILL.md` is the shared copy
- `.cursor/skills/bumble-signup` and `.claude/skills/bumble-signup` point at that same directory

`scripts/prepare.py` prints one account's random plan. It does not touch a device.
