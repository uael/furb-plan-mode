"""plan-mode: only thinks and answers, with no file changed, when a person wants to talk first."""
COMMANDS = {"plan": "Only think and answer: no file changes and no command runs until /plan no"}
FIRST = {"plan_mode": lambda: planned()}
LOOKS = "read", "files", "look"
ASKS = "sessions", "find", "past", "whole", "context", "settings", "models"  # what `furb` can be asked with nothing changed

def plan(on: bool = True):
  """Only think and answer, for a person who wants to talk before anything is done: no file changes and no command runs until he takes it back by /plan no."""
  if on: held.add("plan")  # a name in `held` stays after a compact, and each window reads it in the state of the session
  elif program.get()[:5] == "reply": raise Refused("only a person takes this back, by /plan no or ctrl+t. Say what you would do")
  else: held.discard("plan")
  tell("plan", planned() or "Files can change and commands run again")

def planned():
  if "plan" not in held: return None
  runs = [id for id, a in calls.items() if id[:4] == "bash" and not a.done()]
  return "You only think and answer now. Look with read(), and say what you found and what you would do. No file changes, no command begins and no other agent gets work until a person takes this back by /plan no" + f". What runs goes on: {', '.join(runs)}" * bool(runs)

def _looks(kind, first="", *_):
  return kind in LOOKS or kind == "ask" and (first[:1] == "@" or first == me.name) or kind == "furb" and first["do"] in ASKS

def call(kind, *words, **how):
  if "plan" in held and program.get()[:3] in ("rep", "job") and not _looks(kind, *words):
    raise Refused(f"{kind} is refused: a person wants you to only think and answer. Look with read(), and say what you would do")
  return below["call"](kind, *words, **how)  # what a person runs and what a kit does by itself passes, and job1 is a def that the agent planned
