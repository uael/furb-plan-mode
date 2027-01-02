# Plan mode

Lets the agent plan before it changes anything. Press Ctrl+T or type /plan, and it only reads, thinks and answers. It changes no file and runs no command until you press Ctrl+T again.

<img src="window.webp" width="760" alt="In plan mode the agent answers with three steps and changes no file. The word plan stands beside the model.">

It's a kit for [furb](https://github.com/uael/furb). In a session, type:

```
/install plan-mode
```

Press `ctrl+t`, then write `How would you split this module?`. The word `plan` appears next to the model and stays there until you end it, even after a restart.

| To | Do |
| --- | --- |
| start or end it | press `ctrl+t` |
| start it | type `/plan` |
| end it | type `/plan no`, or click `plan` |

The agent can start it too, for example when you write `Let's talk first`. Only a person can end it.

## Limits

- No command runs at all, not even one that only looks, such as `git log` or a search of the web.
- What was running before goes on, and commands that you type yourself still run.
