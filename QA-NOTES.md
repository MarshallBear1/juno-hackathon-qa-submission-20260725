# QA notes

## Purpose

This repository exercises the real GitHub URL validator, submission editor,
deck link, video preview, judge authorization, scoring, and cleanup paths.
It contains no attendee data and is clearly labeled as a test fixture.

## Expected judge presentation

- Project: **Care Quest**
- Repository: this public repository
- Demo video: the public ElevenLabs coupon tutorial
- Deck: `care-quest-qa-deck.pdf`
- Status: visible only while temporary QA accounts and submission rows exist
- Score: never included in real event results

## Cleanup

After production QA, delete the temporary submission, judge scores, team,
join requests, attendee identities, and access-code fixtures from the
hackathon backend. Keep real credential-pool counts unchanged.
