"""What the kit plan-mode holds, each with its planted fault. In the folder of furb: PYTHONPATH=check uv run -q --no-project -p 3.14 --with pyte python -B ../furb-plan-mode/check.py"""
import pathlib
import kit, play

HERE = str(pathlib.Path(__file__).resolve().parent)

def refuses(w):
  """No file changes, no command runs and no other agent gets work, while it still reads"""
  w.go("/plan()")
  assert "bash is refused" in w.go("await bash('echo one > b.txt')")
  assert "write is refused" in w.go("await write('b.txt', 'one')")
  assert "ask is refused" in w.go("await ask(str, 'Write it', 'judge')")
  assert "say to another agent is refused" in w.go("say('Write it', 'judge')") and "refused" not in w.go("await kit('plan-mode')") + w.go("say('I would write it')")
  assert "one of a" in w.go("print(await read('a.txt', span()))")
  assert not pathlib.Path(w.folder, "b.txt").exists()

def his(w):
  """What the person runs himself passes, and only he takes it back"""
  w.go("/plan()")
  w.go("/# @ada\nawait bash('echo one > c.txt')")
  assert pathlib.Path(w.folder, "c.txt").exists()
  assert "only a person" in w.go("plan(False)")
  w.go("/plan(False)")
  assert "refused" not in w.go("await bash('true')").split("#turn")[0]

def stays(w):
  """It holds after a compact, and the agent reads so"""
  w.go("/plan()")
  w.go("forget()")
  assert "only think and answer" in w.past()
  assert "bash is refused" in w.go("await bash('true')")

WINDOW = """plan window 4 | By one key he asks for thinking alone: no file changes and no command runs until he takes it back, and the input shows it
model await bash("touch made")
model say("I would make it")
model await bash("touch made"); say("It ran")
open
see/60 model.py
key ctrl+t
see/30 only think and answer
state model.py plan
type Do it
key enter
see/30 I would make it
holds ! test -e made
key ctrl+t
see/30 commands run again
type Now do it
key enter
see/30 It ran
holds test -e made"""

if __name__ == "__main__":
  kit.prove(HERE, {refuses: [("_may(kind, _looks(kind, *words))", "pass"), ('_may("say to another agent"', '("say"'), ('"look", "kit"', '"look"')], his: ('elif program.get()[:5] == "reply"', "elif False"), stays: ('if on: held.add("plan")', 'if on: held.add("plan "[:4 + (me.sent < 1)])')}, files={"a.txt": "one of a"})
  play.prove(HERE, {"plan": (WINDOW, ("on=not on_()", "on=on_()"))})
