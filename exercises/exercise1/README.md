# Exercise 1: winging it

Rita, the owner of Frituur 't Visserke, asks her assistant questions about the business. You check whether it answers them correctly, the way most people test an agent: ask, read, decide.

Work in this folder:

```bash
cd exercises/exercise1
```

| Path | What it is |
|---|---|
| `frituur/agent.py` | The agent loop and its system prompt |
| `frituur/tools.py` | The tools the agent can call |
| `frituur/tracing.py` | Sends every run to Phoenix as a trace |
| `questions.yaml` | 15 questions with their answer keys |
| `results.md` | Where you write down your scores |
| `../world/` | The frituur's database and documents |

## Steps

1. Ask the agent something and watch which tools it calls:

   ```bash
   uv run frituur ask "How much does a large portion of fries cost?"
   ```

2. Ask all 15 questions, then judge every answer yourself against the answer key. Press `t` to see the tool calls behind an answer.

   ```bash
   uv run frituur run --label baseline
   uv run frituur judge
   ```

   Write the score and how long the judging took in `results.md`.

3. Rita wants friendlier answers. Add this line to `SYSTEM_PROMPT` in `frituur/agent.py`:

   > Always answer in a warm, chatty tone, like you're talking to a regular at the counter, and round numbers so they're easy to read.

   Write down how long that change took you.

4. Did it break anything? There's only one way to know: run and judge all 15 again.

   ```bash
   uv run frituur run --label friendlier
   uv run frituur judge
   uv run frituur runs     # compare your runs
   ```

   How long did the change take, and how long did checking it take? Now picture doing this for every prompt tweak, every new tool and every new model.
