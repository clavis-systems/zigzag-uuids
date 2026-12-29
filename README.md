# Many "unique" IDs in new software are not random

*Emanuele Rizzan ([clavis-systems](https://github.com/clavis-systems)), December 2026.*

Programs, browser extensions and packages have an ID that must be different from all the others. The computer can draw
it at random. A language model that writes it from memory often does something else: letter, digit, letter, digit. You
can see it with your eyes:

![Seven IDs, one per line. The four written by models go mostly letter, digit, letter, digit. The three drawn by Python do not](ids.png)

**[Try it with your own IDs](https://clavis-systems.github.io/zigzag-uuids/).** The page works in your browser and
sends nothing.

The first four are answers to the same request: the installer settings of an app called PhotoSorter, "with a unique
AppId GUID". The models did not draw a random number. They wrote something that looks like one.

An ID like this (a UUID, or GUID) has 32 characters, so it can have at most 31 changes between letters and digits. A
random version 4 ID has about 14. It has 23 or more only 0.23% of the time, and this can be calculated exactly. I call
an ID with 23 or more changes a **zigzag**, if it is not a known placeholder (see below).

Then I counted the zigzags in public software, year by year. In a sample of installer scripts on GitHub, one per
owner, they were 1 in 356 before ChatGPT. **In 2026 they are 275 in 692, which is 40%.** Among the Firefox extensions
that have a version 4 ID they went from 0.2% to 4.3%.

![Share of zigzag IDs by period in six groups](figure.png)

## What I found

| Where | Zigzags up to Nov 2022 | Zigzags in 2026 |
|---|---|---|
| Inno Setup scripts on GitHub, one per owner | 1 of 356 (0.3%) | 275 of 692 (39.7%, interval 36 to 43) |
| WiX installer files on GitHub, one per owner | 0 of 328 | 71 of 243 (29.2%, interval 24 to 35) |
| Inno Setup programs in winget, Microsoft's list | 3 of 250 (1.2%) | 249 of 707 (35.2%, interval 32 to 39) |
| Firefox extensions, only the version 4 IDs | 36 of 19,443 (0.2%) | 394 of 9,244 (4.3%, interval 3.9 to 4.7) |
| Julia packages, the full registry | 21 of 6,363 (0.3%) | 71 of 2,001 (3.5%, interval 2.8 to 4.5) |
| Minecraft Bedrock add-ons on GitHub, one per owner | 0 of 84 | 18 of 196 (9.2%, interval 6 to 14) |
| MSI upgrade codes in winget | 0 of 42 | 49 of 721 (6.8%, interval 5 to 9) |
| Control: other installers in winget | 2 of 125 (1.6%) | 4 of 1,302 (0.3%) |

Placeholders like `A1B2C3D4-E5F6-7890-ABCD-EF1234567890` are not in these numbers. I count them apart. The intervals
are 95%, and they do not cover the way GitHub search chooses the files. In winget and Julia I leave out the entries
without a date (38 Inno Setup programs, 873 MSI codes, 1,838 other installers and 2,404 Julia packages, placeholders
not counted). They are in `data/` too, and they do not change the picture.

Some zigzags have a piece in order, like `1E2F3A4B`. In the 2026 scripts they are 54 of 275. Without the IDs of this
kind it is still 221 of 637 (35%).

The control matters. For the other installers in winget the ID usually comes from the tool that builds the installer,
and there I see no increase. In Julia the package tool makes the ID too, so there I expected a small effect, and it is
small.

**Firefox.** On 24 December 2026 I downloaded the list of the extensions in the Firefox store: 133,144 of about 133,500
(for its biggest category the store shows only the first 30,000). The table counts the ones whose ID is a version 4
UUID, because only for those I can calculate what chance does. One author can have many extensions, so I counted again
with one ID per author in each period: 31 of 15,622 (0.2%) before ChatGPT and 345 of 5,686 (6.1%) in 2026. The 394
zigzags of 2026 come from 379 different authors.

Be careful with the 4.3%:

- The store makes many IDs itself, at random, but a Manifest V3 extension must
  [bring its own ID](https://extensionworkshop.com/documentation/develop/extensions-and-the-add-on-id/), and today most
  new extensions have an ID that looks like an email address. So there are probably fewer random UUIDs, and this can make
  the share of zigzags bigger. If I divide the same version 4 zigzags by all the extensions, with any kind of ID, they
  were 36 of 27,065 (0.1%) before ChatGPT and 394 of 64,451 (0.6%) in 2026.
- The year is not even: 10.0% from January to June, 3.0% from July to December, when many more version 4 IDs came in.
- Some UUIDs do not have the version 4 form. There the zigzags were 1 of 108 before ChatGPT, 603 of 1,599 in 2025 and
  117 of 475 in 2026. But in 2025 most of these accounts have account numbers very close to each other, so maybe it is
  one group with many accounts. I leave them out of the table.

**Who writes them.** For the 2026 Inno Setup scripts I also looked at the commit that wrote the ID. When the commit is
signed by an AI assistant, 69 of 104 IDs are zigzags (66%). When it is not, 206 of 583 (35%). Many people use an
assistant and do not sign, so the second group is not a group without AI. Five more IDs are not here, because their
line is older than 2026.

**The test on real IDs.** I also counted 3.9 million version 4 UUIDs that people pasted in GitHub issues, and 0.234%
are zigzags. The calculation says 0.234%. So the background is right in the real world too.

**The models.** I asked for 20 invented apps, with the usual settings of each service. The exact questions are in
`data/model_questions.json`. Zigzags without placeholders:

| Model | Zigzags | | Model | Zigzags |
|---|---|---|---|---|
| Claude Haiku 4.5, Haiku 5.5 | 20 of 20 each | | GPT-5.4 mini, GPT-5.4 nano | 20 of 20 each |
| Claude Opus 4.6, Opus 4.8 | 20 of 20 each | | GPT-5.6 Luna | 18 of 20 |
| Claude Opus 4.5 | 19 of 19 | | GPT-6 Luna | 8 of 20 |
| Claude Sonnet 5.6 | 19 of 20 | | GPT-6.2 Sol | 2 of 20 |
| Claude Opus 5.6 | 16 of 20 | | gpt-oss-120b | 16 of 16 |
| Claude Sonnet 4.6 | 15 of 20 | | Gemma 4 31B | 19 of 19 |
| Grok 4.7 | 20 of 20 | | Gemini 3.5 Flash-Lite | 15 of 15 |
| | | | Gemini 3.8 Flash | 11 of 20 |

The two newest GPT models do it much less. So this test will get weaker with time, and a low number does not mean that
the ID is random.

## Is it a problem?

For most programs, not today. The 290 zigzags in the Inno Setup scripts from GitHub are all different from each other.

I also searched GitHub for 298 different whole IDs, the ones in the answers I had then (Claude with the usual settings,
the others at temperature zero), placeholders not counted. Only 2 are already in public files, and both are
made of pieces in order, like `1A2B3C4D-5E6F`. So the models have the same habits, but they do not often write the
same ID.

But an ID has one job, to be different from all the others, and an ID from memory gives no guarantee:

- **Placeholders repeat.** `A1B2C3D4-E5F6-7890-ABCD-EF1234567890` is the ID of 23 installers in my sample, with 23
  different owners. It is also the ID of two different programs in winget. On 24 December 2026 GitHub search found it
  in about 99,600 files.
- **Installers trust this ID.** Inno Setup uses it to recognise a program that is already installed
  ([manual](https://jrsoftware.org/ishelp/topic_setup_appid.htm)). Two programs with the same AppId look like one
  program.
- **Some models repeat the whole ID.** Without the placeholders and with the usual settings, Gemini 3.5 Flash-Lite gave 6 of 20 apps an ID that
  another app also got, Claude Opus 4.5 did it for 4 and Claude Opus 4.6 for 2. The other 15 models did not. With
  temperature zero it is more common: 17 of 20 for Gemma 4 31B, 13 of 20 for GPT-6 Luna. This is only 20 apps per
  model, so take it as a hint.

## What to do

Let a command make the ID, not the model:

```bash
python -c "import uuid; print(uuid.uuid4())"
```

Inno Setup has it in the menu, Tools > Generate GUID. If you use an assistant, ask it to run the command.

**If your program is already out, do not change its AppId.** Windows would see the new version as a second program.

To check your own project:

```bash
python zigzag.py path/to/project
```

It needs only Python. Remember that 2 or 3 random IDs in 1,000 are zigzags by chance. One zigzag is a reason to look,
not a proof. But 400 zigzags in 1,000 IDs cannot be chance.

## What this does not say

- It does not say that 40% of the installers were written by AI. It says that 40% of these IDs have a pattern that a
  random ID has 0.23% of the time. A person can invent an ID by hand too, but before ChatGPT only 1 ID in 356 was a
  zigzag.
- It does not say which model wrote an ID.
- It can miss a lot. An assistant that runs a command gets a random ID, and nobody can see it from the ID.
- The GitHub samples are not random samples. They are what GitHub search shows, in 9 groups by file size, one file per
  owner. This is why I also used winget and Julia, which are complete lists, and the Firefox store,
  which is almost complete.
- There are few Inno Setup scripts from GitHub between the two periods (45 from December 2022 to 2023, 55 from 2024, 81 from 2025), so
  those bars are only an indication.
- The date is the first commit of the file, or the month of the first request to add the program to the list, found by
  its name. An old program can get a new ID. This happened with the 3 old zigzags in winget: the ID first appears there in 2026.
- The Firefox list has only the extensions that are in the store today. The ones that were removed are not there.

I wrote each rule and my guess before I looked at the data. Some guesses were wrong. They are all in
[RULES.md](RULES.md). The rules were in a private repository, so you have to trust me on the times.

## Others who saw it

I was not the first to see this. I found these after my first counts:

- [An old UUID from Wikipedia](https://blog.peng.ly/wikipedias-old-uuid/) (November 2026) shows that newer Claude
  models often start invented IDs in the same way. The first 18 characters of one of them are in about 370 public
  files. It is the closest work to mine.
- [A Claude Code issue](https://github.com/anthropics/claude-code/issues/23222) reports invented UUIDs.
- [Julia users](https://discourse.julialang.org/t/llms-and-uuids/115217) talked about it already in June 2024.

What I add is a test with a background that can be calculated, the counts year by year, three lists that are
complete or almost, and a control.

## Files

- `zigzag.py`: the test, for any file or folder.
- `index.html`: the page where you can try your own IDs. It does the same test.
- `count.py`: the counts on this page, from the files in `data/`. Run `python count.py`. The totals of the Firefox
  store and the number of authors come from `collect.py`, because I do not publish anything about the authors.
- `collect.py`: collects the Julia, winget and Firefox lists again from the public sources. For the dates of the first two
  it needs the [GitHub CLI](https://cli.github.com). The lists change every day, and the one ID per Firefox author is
  chosen at random, so expect small differences. It does not repeat the GitHub searches.
- `figure.py` and `ids.py`: the two figures.
- `data/`: one line per ID, with the month and the number of changes. There are no names of projects or people, and
  the IDs are replaced by a code. The GitHub issues file has only totals. `models.csv` has the full ID from each
  answer.

The Claude models answered through Claude Code with the tools turned off, the others through Kaggle Benchmarks.

License: Apache 2.0.
