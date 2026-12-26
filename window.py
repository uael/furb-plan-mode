"""plan-mode in the window: `plan` stands beside the model while the agent only thinks and answers. ctrl+t begins and ends it."""

def on_(): return "plan" in view.talk.state.get("held", [])

@draws("model")
def _(below): return [*below(), *[("  plan", "accent", "plan")] * on_()]

@key("ctrl+t")
def turns(_=""):
  """Let the agent only think and answer. The same key lets it work"""
  run("plan({on})", on=not on_())
press("plan", tip="it changes no file and runs no command. A click or ctrl+t ends that")(turns)

@draws("told")
def _(below, s):
  """What the agent reads of it, in his words."""
  if s.who != "plan": return below()
  return column("", text(("It will only think and answer until ctrl+t or /plan no" if s.text[:8] == "You only" else "Files can change and commands run again", "dim"), lead=icon("notice"), left=2, inset=2))
