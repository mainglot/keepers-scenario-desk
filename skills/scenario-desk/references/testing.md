# Testing a scenario

Each test ends in numbered proposals. The Keeper picks, you apply the picks to every document, and only then comes the next test. Never test outdated texts.

| No. | Test | When | Finds |
| --- | --- | --- | --- |
| 1 | Logic | Core, scenes and timeline exist | Contradictions, weak motives, an ending that is too cheap, wrong dates |
| 2 | Player plans | Scenes and locations exist | What breaks the scenario |
| 3 | Three clues | Investigation exists | Conclusions with a single path |
| 4 | Blind reading | Handouts exist | What players understand and where they get lost |
| 5 | Keeper from scratch | All documents exist | Whether they are enough to run the game |
| 6 | Bot game | Fixes from 1 to 5 are in | Pace, tension, dull spots |
| 7 | Proofreading | Before export | Leftovers of old rules, language, names, dates |

After big changes (new investigators, another finale) repeat 3, 5 and 7. One repeat of the bot game is enough to see whether the fixes helped.

- **1 and 7.** Read every document in full. For each finding: where, a quote, why it matters, weight (critical, medium, minor), a ready fix.
- **2.** List 20 to 30 plans players would really come up with, across all acts. For each: what the documents say, what is missing.
- **3.** For each conclusion list the paths. ✅ three or more independent, ⚠️ few, dependent or late, ❌ one or none. Mark clues the players get for certain.
- **4.** The reader sees only the player texts, without notes. Pass A: each player alone with their own handouts. Pass B: everyone has shared. Ask what is going on, what they would do next, what is unclear. Compare with the intent.
- **5.** The reader has only the documents and answers 30 to 40 questions players would ask. Grade each: found at once / had to search / documents disagree / had to invent. Fix the last two groups; long searches belong on the cheat sheet.

Tests 4 and 5 need a reader who does not know the scenario. If you can start separate agents, the Keeper's "yes" to the test covers that. If you cannot, ask the Keeper to start a new chat outside the project and paste only the needed texts, and give them the prompt. Agents may see bits of project memory, so say in the report that the test was not fully blind.

**Report:** the conclusion in one paragraph, numbered proposals the Keeper can pick by number, and the limits of the test.

## Bot game

You are the Keeper; a separate bot plays each investigator. This needs separate agents and Python. Without them, offer a walkthrough: you run the scenes and the Keeper answers for the players.

The script is `${CLAUDE_SKILL_DIR}/scripts/bot_table.py`. It uses only the standard library, works in the folder you name and sends nothing anywhere.

1. `python3 bot_table.py example en > players.json` (or `uk`). Fill in the investigators. Make the players differ: careful, impatient, talkative, beginner, sceptic. A sheet holds only what that investigator knows.
2. `python3 bot_table.py start TABLE players.json en`. Each player gets a folder with a card, notes and a record of play.
3. Each turn: write the Keeper's words to a file, run `say`, start one new agent for each player the scene concerns, run `collect`.
4. Pick an agent that can only read and edit files, with no project memory if there is such a choice. Its task: "Read card.md, notes.md and new.md in <folder>. Put your answer in reply.md as the card says. Do not open other folders."
5. Roll only with `roll` and `dice`, and accept the results. When the documents have no answer, invent one and record it in an `@log` block: these are future fixes.
6. Follow the table habits the Keeper chose.
7. After the finale ask each bot what it thinks happened, what it liked, where it was bored and what stayed unclear.
8. `python3 bot_table.py page TABLE "Title"` makes a coloured log page. Write the analysis separately: how it ended, what worked, where it dragged, proposals.
9. State the limits: the bots think alike; living players argue more and wander off more often.
