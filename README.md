# Keeper's Scenario Desk

Create your own investigative horror scenario for *Call of Cthulhu* 7th edition together with Claude, in English or Ukrainian. You make the decisions. Claude offers options, keeps the documents consistent and tests the scenario before your players do.

[Українською нижче](#українською)

## What it does

1. **Foundation.** Asks about your idea, table and limits, and records the ground rules.
2. **Idea.** Walks through seven questions: what really happened, what the antagonist wants, how it can end.
3. **Living documents.** Scenes, timeline, investigation, locations, NPCs, handouts and a one-page cheat sheet, all from ready templates.
4. **Tests.** Logic, player plans, three clues per conclusion, blind reading of handouts, a Keeper who knows nothing, a game played by bots, proofreading. Each test runs only after you agree.
5. **Investigators.** A sheet page that works out halves, fifths and derived values, switches between English and Ukrainian, and prints.

You need your own copy of the rules. The plugin contains no rulebook text, art or published scenarios.

## Install

Add it from the Claude directory if it is listed there. Or select **Code > Download ZIP** on GitHub, then in Claude open **Customize > Plugins > Add > Upload plugin** and choose the ZIP.

## Try it

- "Help me start a new scenario: a lighthouse keeper's logbook describes tomorrow."
- "Check my scenario: does every conclusion have three independent clues?"
- "Make an investigator sheet for a 34-year-old journalist, in Ukrainian."

## What it runs

- `skills/scenario-desk/scripts/bot_table.py`: a Python script (standard library only) for the bot game. It rolls dice and keeps the record in a folder you name. Claude runs it only when you agree to a bot game. The bot game also starts separate Claude agents, one per investigator per turn, so it uses noticeably more of your plan's limits. It works in Cowork and Claude Code; in chat, where separate agents are not available, Claude offers a walkthrough instead.
- `skills/scenario-desk/assets/sheet.html`: a web page that keeps your edits in your own browser.

Neither uses the network. See [PRIVACY.md](PRIVACY.md).

## If something goes wrong

- **The skill does not start.** Name it: "Use the scenario-desk skill".
- **The Print button does nothing.** Some viewers block printing. Open the `.html` file in a browser and use its Print command.
- **Edits on a sheet disappeared.** They are kept per browser. Use "Save / load data" on the sheet to keep a copy or move it.
- **Anything else:** [open an issue](https://github.com/mainglot/keepers-scenario-desk/issues).

## Licenses and notice

Texts: [CC BY-NC 4.0](LICENSE). Code: [MIT](LICENSE-CODE). The scenarios you write with it are yours.

This plugin uses trademarks and/or copyrights owned by Chaosium Inc/Moon Design Publications LLC, which are used under Chaosium Inc's Fan Material Policy. We are expressly prohibited from charging you to use or access this content. This plugin is not published, endorsed, or specifically approved by Chaosium Inc. For more information about Chaosium Inc's products, please visit [www.chaosium.com](https://www.chaosium.com). Call of Cthulhu is a registered trademark of Chaosium Inc.

## Українською

Створюй власні сценарії до «Поклику Ктулху» (7-ма редакція) разом із Claude. Рішення ухвалюєш ти, а Claude пропонує варіанти, стежить, щоб документи не суперечили одне одному, і перевіряє сценарій до того, як його побачать гравці.

1. **Основа.** Запитує про задум, гравців і межі, записує правила роботи.
2. **Задум.** Сім питань: що сталося насправді, чого хоче лиходій, чим усе може скінчитися.
3. **Живі документи.** Сцени, хронологія, розслідування, локації, НІП, роздатки й шпаргалка за готовими шаблонами.
4. **Перевірки.** Логіка, плани гравців, три підказки на висновок, сліпе читання роздатків, Вартовий із нуля, гра на ботах, вичитка. Кожна лише після твоєї згоди.
5. **Герої.** Сторінка-аркуш з автообчисленням і друком, англійською та українською.

**Встановлення.** З каталогу Claude, якщо плагін там уже є. Або завантаж ZIP на GitHub (**Code > Download ZIP**) і додай його в Claude: **Customize > Plugins > Add > Upload plugin**.

**Спробуй:**
- «Допоможи почати новий сценарій: у журналі доглядача маяка описано завтрашній день».
- «Перевір, чи до кожного висновку ведуть три незалежні підказки».
- «Зроби аркуш журналістки, 34 роки, українською».

Потрібна власна книга правил: її тексту, малюнків і виданих сценаріїв у плагіні немає. Гра на ботах запускає окремих агентів Claude, тому помітно витрачає ліміти твого плану. Це безкоштовний фанатський матеріал, Chaosium його не видавала й не схвалювала.
