---
name: bumble-signup
description: >-
  Register a Bumble account and fill its profile on one Telephort device
  that is already running, with Bumble already installed. Use when the user
  asks to register, sign up, or fill a Bumble account. Does not create the
  device, sign into Play, install Bumble, warm the account, pay, or send a
  message. Warming is the bumble-warm skill.
compatibility: Any agent with the device-hand skill.
---

# Bumble signup

This skill is the registration and the profile. Speak the user's language. It starts on **Create an account** and ends when the People tab is on screen.

The screens and the rules are `registration.md` next to this file. Follow that file in order. `scripts/prepare.py` prints one account's random plan and does not touch a device. Run it once when the profile screens start, and keep that plan. Do not reuse another account's name, birthday, height, chips, or sentences. The random fields are the rule. Two accounts are not meant to match.

`scripts/buy_number.py` buys one SMSPool line when Bumble asks for a phone. The SMS costs less than 20 cents, or less than 30 cents when nothing under 20 cents can be bought. If the API key is not already kept for this project, ask the person for it. Do not print the key or the number. The photo library is asked for before the device is created.

Taps, the keyboard, and leaving the app follow the device-hand skill. Bumble is an attended app: open it by tapping its icon. On a virtual Pixel, send half of the picked screen pixel.

A puzzle or a captcha already on screen is the app-puzzle skill. A captcha uses that skill the same way a puzzle does.

This skill does not create a device, sign into Play, install Bumble, warm the account, pass verification, pay, or send a message. The прогрев after the People tab is the bumble-warm skill.
