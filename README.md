<p align="center"><img src="docs/banner.png" alt="Keeper's Scenario Desk. Write, test and prepare your own investigative horror scenario with Claude. Call of Cthulhu 7th Edition, Claude plugin, English and Ukrainian." width="100%"></p>

<p align="center"><b>English</b> · <a href="#українською">Українською</a></p>

You have an idea for a scenario. This plugin helps you turn it into something you can run: scenes, clues, people, handouts and investigators that agree with each other, tested before your players sit down. You make the decisions. Claude offers options, writes them down and looks for the holes.

| | |
|---|---|
| **Game system** | *Call of Cthulhu* 7th Edition, modern era |
| **Runs in** | Claude, as a plugin. The bot game needs Cowork or Claude Code |
| **Languages** | English and Ukrainian, with the terms of each edition |
| **You also need** | Your own copy of the rules. No rulebook text, art or published scenarios are included |
| **Price** | Free, unofficial fan material |

## From idea to first session

| Stage | What you get |
|---|---|
| **1. Foundation** | Questions about your idea, table and limits, and the ground rules written down |
| **2. Idea** | Seven questions answered: what really happened, what the antagonist wants, how it can end |
| **3. Living documents** | Scenes, timeline, investigation, locations, NPCs, handouts and a one-page cheat sheet |
| **4. Tests** | Seven checks of the scenario, each run only after you agree |
| **5. Investigators** | Filled-in sheets, ready to send or print |
| **6. Finish** | A list for the first session: what to send, what to ask, what to keep secret |

## Find the holes before your players do

- **Logic.** Do the documents contradict each other?
- **Player plans.** What if they call the police, go home or burn it all down?
- **Three clues.** Does every important conclusion have three independent ways in?
- **Blind reading.** What does someone understand from the handouts alone?
- **Keeper from scratch.** Can a Keeper who has never seen it find the answers at the table?
- **Bot game.** Separate Claude agents play the investigators, each knowing only their own card.
- **Proofreading.** The last pass before you print.

## Investigator sheet

The sheet works out halves, fifths, hit points, movement, build and damage bonus, and counts the skill points spent. It switches language with one button, takes a portrait and prints on A4.

| English | Українською |
|---|---|
| ![Investigator sheet in English, filled in for journalist Nora Finch](docs/sheet-en.png) | ![Аркуш дослідниці українською, заповнений для журналістки Нори Фінч](docs/sheet-uk.png) |

## Install

1. On this page select **Code > Download ZIP**.
2. In Claude open **Customize > Plugins > Add > Upload plugin** and choose the ZIP.
3. Start a new conversation and try one of these:

> Help me start a new scenario: a lighthouse keeper's logbook describes tomorrow.

> Check my scenario: does every conclusion have three independent clues?

> Make an investigator sheet for a 34-year-old journalist, in Ukrainian.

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

Маєш задум сценарію? Плагін допоможе довести його до гри: сцени, підказки, люди, роздатки й герої, які не суперечать одне одному й перевірені ще до зустрічі з гравцями. Рішення ухвалюєш ти. Claude пропонує варіанти, записує їх і шукає слабкі місця.

| | |
|---|---|
| **Система правил** | «Поклик Ктулху», 7-ма редакція, сучасність |
| **Де працює** | У Claude, як плагін. Для гри на ботах потрібен Cowork або Claude Code |
| **Мови** | Українська й англійська, з термінами кожного видання |
| **Що ще потрібно** | Власна книга правил. Її тексту, малюнків і виданих сценаріїв тут немає |
| **Ціна** | Безкоштовно, неофіційний фанатський матеріал |

### Від задуму до першої гри

| Етап | Що отримуєш |
|---|---|
| **1. Основа** | Запитання про задум, гравців і межі та записані правила роботи |
| **2. Задум** | Відповіді на сім питань: що сталося насправді, чого хоче лиходій, чим усе може скінчитися |
| **3. Живі документи** | Сцени, хронологія, розслідування, локації, НІП, роздатки й шпаргалка на сторінку |
| **4. Перевірки** | Логіка, плани гравців, три підказки на висновок, сліпе читання роздатків, Вартовий із нуля, гра на ботах, вичитка. Кожна лише після твоєї згоди |
| **5. Герої** | Заповнені аркуші з автообчисленням, які можна надіслати або роздрукувати |
| **6. Завершення** | Список до першої гри: що надіслати, про що спитати, що тримати в таємниці |

### Встановлення

1. На цій сторінці натисни **Code > Download ZIP**.
2. У Claude відкрий **Customize > Plugins > Add > Upload plugin** і вибери ZIP.
3. Почни нову розмову й спробуй один із запитів:

> Допоможи почати новий сценарій: у журналі доглядача маяка описано завтрашній день.

> Перевір, чи до кожного висновку ведуть три незалежні підказки.

> Зроби аркуш журналістки, 34 роки, українською.

Гра на ботах запускає окремих агентів Claude, тому помітно витрачає ліміти твого плану. Щось не працює? [Напиши тут](https://github.com/mainglot/keepers-scenario-desk/issues).

Тексти поширюються за ліцензією [CC BY-NC 4.0](LICENSE), код за [MIT](LICENSE-CODE). Сценарії, які ти напишеш, належать тобі. Chaosium цей плагін не видавала й не схвалювала.
