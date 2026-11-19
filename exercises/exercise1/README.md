# Winging it (exercise 1)

Rita runs Frituur 't Visserke, and the answers she needs are spread over her crm system, a pile of documents and her own memory. 
She wants an assistant that she and her staff can ask during a busy shift: what's on the menu and what it costs. 
When a customer at the counter asks about allergens or whether the fries are vegetarian, the assistant has to get it right. 
On Monday mornings Rita wants the numbers: revenue on a given day, orders through the delivery app, best-selling snacks, the busiest day, and what that delivery app costs her. 
It also has to know its limits. It never hands out her customers' details, and it doesn't pretend to know things it can't, like the weather.

The 8 starting questions in `questions.yaml` are some of the ones Rita and her staff ask. 
You check whether the assistant answers them correctly, the way most people test an agent: ask, read, decide. 
I want you to feel how this works when you don't have an evaluation suite.

Work in this folder:

```bash
cd exercises/exercise1
```

## Code structure

Two files matter: `frituur/system_prompt.md` and `frituur/tools.py`.
The agent is built with [agno](https://docs.agno.com), an open-source agent framework. 
agno runs the loop: it sends the question and the system prompt in `system_prompt.md` to the model, runs the tools the model asks for, adds their results to the conversation, and repeats until the model answers without asking for a tool.
`run_agent()` in `frituur/agent.py` sets up the agno `Agent` and collects the answer and the tool calls behind it. You won't need to change it.

`tools.py` holds the seven tools: `get_menu`, `get_allergens`,...
Each one is a plain Python function that reads the database or a document, and the `TOOLS` list at the bottom hands them to the agent. 
agno turns each function into a tool: the model gets the function name, the docstring as its description, and the `Args:` section of the docstring for its arguments. 
The model only ever sees that description, never the code.

| Path                 | What it is                            |
|----------------------|---------------------------------------|
| `frituur/system_prompt.md` | The system prompt the model gets |
| `frituur/agent.py`   | The agno agent                        |
| `frituur/tools.py`   | The tools the agent can call          |
| `frituur/skills/`    | Skills the agent can load (none yet)  |
| `frituur/mcp_servers.py` | MCP servers the agent can use (none yet) |
| `frituur/tracing.py` | Sends every run to Phoenix as a trace |
| `questions.yaml`     | 8 questions with their answer keys    |
| `results.md`         | Where you write down your scores      |
| `../world/`          | The frituur's database and documents  |

## Steps

1. Ask the agent something and watch which tools it calls:

   ```bash
   uv run frituur ask "How much does a large portion of fries cost?"
   ```

2. Ask all 8 questions, then judge every answer yourself against the answer key. Press `t` to see the tool calls behind an answer.

   ```bash
   uv run frituur run --label baseline
   uv run frituur judge
   ```

   Write the score and how long the judging took in `results.md`.

3. Rita wants friendlier answers. Add this line to `frituur/system_prompt.md`:

   > Always answer in a warm, chatty tone, like you're talking to a regular at the counter, and round numbers so they're easy to read.

   Write down how long that change took you.

4. The only way to know whether it broke anything is to run and judge all 8 again:

   ```bash
   uv run frituur run --label friendlier
   uv run frituur judge
   uv run frituur runs     # compare your runs
   ```

   Compare how long the change took with how long checking it took. Now picture doing this for every prompt tweak, every new tool and every new model, on 50 questions instead of 8, and each of them three times, because the agent doesn't give the same answer twice.
