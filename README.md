# Three failed logins, then a successful sign-in

**Triage decision — keep the alert open while checking the device and session.**

This is a walkthrough of the simulated login case in my [Cyber Academy](https://ragibkabir.net/#lab). The five events below are training data. The device history and session logs are deliberately left out, so the exercise is about deciding what evidence to request next.

## Timeline

| Lab time | Account | Source IP | Event |
| --- | --- | --- | --- |
| 09:41:05 | sam | 192.0.2.7 | Login failed |
| 09:41:18 | sam | 192.0.2.7 | Login failed |
| 09:41:22 | sam | 192.0.2.7 | Login failed |
| 09:41:36 | sam | 192.0.2.7 | Password accepted |
| 09:42:03 | sam | 192.0.2.7 | MFA approved |

## What caught my attention

The three failures occurred over 17 seconds. The password was accepted 14 seconds after the last failure, and MFA was approved another 27 seconds later. All five records show the same account and IP address.

A user could have mistyped a password and then corrected it. Someone else could also have used the account and triggered a prompt the user approved by mistake. The log doesn’t say who approved the prompt or whether the same device generated each event.

## What I’d check next

| Question | Evidence I’d request | How it would change my assessment |
| --- | --- | --- |
| Was this a familiar device? | Identity provider sign-in records, device ID and previous successful sessions | A new device would make me look more closely at the MFA event. I wouldn’t rely on the IP address alone. |
| Did Sam initiate the sign-in? | MFA event details, session correlation ID and confirmation through a known contact channel | If Sam denied the sign-in, I’d escalate immediately. |
| What happened after authentication? | Session activity, account changes, inbox rules and application access logs | An unexpected forwarding rule or a new recovery method would increase the urgency. |

## Handover note

> Account sam had three failed logins followed by a password success and MFA approval within 58 seconds. Device identity, user confirmation and subsequent activity are missing. Keep the case open pending those checks.

I’d document and close the alert if the device history, user confirmation and session activity supported an ordinary retry. If the user denied the activity or I found unauthorised changes, I’d preserve the relevant records and escalate under the incident response process.
