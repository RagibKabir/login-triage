# Three failed logins, then a successful sign-in

**Triage decision — keep the alert open while checking the device and session.**

This is a walkthrough of the simulated login case in my [Cyber Academy](https://ragibkabir.net/#lab). The five events below are training data. The device history and session logs are deliberately left out, so the exercise is about deciding what evidence to request next.

## Timeline

![Three failed logins over 17 seconds, password accepted 14 seconds later and MFA approved after another 27 seconds.](timeline.svg)

[View the five simulated authentication records](authentication.csv)

<details>
<summary>Reproduce the timing with Python</summary>

The [CSV](authentication.csv) contains the five events from the exercise. The [replay script](replay.py) calculates the gaps between events for one account and source IP on the same lab day. It cannot establish who signed in.

Download both files to the same folder. From that folder, run `python replay.py` with Python 3.9 or later. No extra packages are required.

```text
09:41:05  + 0s  Login failed
09:41:18  +13s  Login failed
09:41:22  + 4s  Login failed
09:41:36  +14s  Password accepted
09:42:03  +27s  MFA approved
Failed logins: 3
First to last failure: 17s
Total elapsed: 58s
```

</details>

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
