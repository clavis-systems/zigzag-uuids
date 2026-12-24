# Many "unique" IDs in new software are not random

*Emanuele Rizzan ([clavis-systems](https://github.com/clavis-systems)), December 2026.*

An installer made with Inno Setup has an ID that must be different from all the others. The computer can draw it at
random. I looked at public scripts on GitHub. Before ChatGPT, 1 ID in 356 had a pattern that random IDs almost never
have. **In 2026 it is 275 in 692, which is 40%.**

You can see the pattern with your eyes. I asked some models for the installer settings of an app called PhotoSorter,
"with a unique AppId GUID". These are four of the answers, and then three IDs made by Python. "Changes" means how many
times the ID goes from a letter to a digit, or from a digit to a letter:

```text
Claude Opus 4.8   8F3A1C2D-4B5E-4A6F-9C7D-1E2F3A4B5C6D   31 changes
GPT-5.4 nano      B4D8B7F1-6A9F-4C7C-9B9F-2B1A6B9E3C4D   30 changes
Gemma 4 31B       A4B2C8D1-7E3F-4C92-B0A5-D6E1F2A3B4C5   29 changes
Grok 4.7          7C4E9A21-B6D3-4F18-9E52-A1D80C3F6B47   24 changes

uuid.uuid4()      9FDBC396-C57F-4F14-B898-0AFDCCE862E6   14 changes
uuid.uuid4()      07778303-73BC-4165-8E18-4EAF0AA7DBC3   10 changes
uuid.uuid4()      79A60E77-4B67-4C0F-9044-32E0FFAB55C1   16 changes
```

Letter, digit, letter, digit. The model did not draw a random number. It wrote something that looks like one.

An ID like this (a UUID, or GUID) has 32 characters, so it can have at most 31 changes. A random version 4 ID has
about 14. It has 23 or more only 0.23% of the time, and this can be calculated exactly. I call an ID with 23 or more
changes a **zigzag**. Then I counted the zigzags in public software, year by year.

![Share of zigzag IDs by period in four groups](figure.png)

## What I found

| Where | Zigzags up to Nov 2022 | Zigzags in 2026 |
|---|---|---|
| Inno Setup scripts on GitHub, one per owner | 1 of 356 (0.3%) | 275 of 692 (39.7%, interval 36 to 43) |
| WiX installer files on GitHub, one per owner | 0 of 328 | 71 of 243 (29.2%, interval 24 to 35) |
| Inno Setup programs in winget, Microsoft's list | 3 of 250 (1.2%) | 249 of 707 (35.2%, interval 32 to 39) |
| Julia packages, the full registry | 21 of 6,363 (0.3%) | 71 of 2,001 (3.5%, interval 2.8 to 4.5) |
| Minecraft Bedrock add-ons on GitHub, one per owner | 0 of 84 | 18 of 196 (9.2%, interval 6 to 14) |
| MSI upgrade codes in winget | 0 of 42 | 49 of 721 (6.8%, interval 5 to 9) |
| Control: other installers in winget | 2 of 125 (1.6%) | 4 of 1,302 (0.3%) |

Placeholders like `A1B2C3D4-E5F6-7890-ABCD-EF1234567890` are not in these numbers. I count them apart. The intervals
are 95%, and they do not cover the way GitHub search chooses the files. In winget and Julia I leave out the entries
without a date (38 Inno Setup programs, 873 MSI codes, 1,838 other installers and 2,404 Julia packages). They are in
`data/` too, and they do not change the picture.

Some zigzags have a piece in order, like `1E2F3A4B`. In the 2026 scripts they are 54 of 275. Without the IDs of this
kind it is still 221 of 637 (35%).

The control matters. For the other installers in winget the ID usually comes from the tool that builds the installer,
and there nothing changed. In Julia the package tool makes the ID too, so there I expected a small effect, and it is
small.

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

I also searched GitHub for 298 whole IDs that the models gave me. Only 2 are already in public files, and both are
made of pieces in order, like `1A2B3C4D-5E6F`. So the models have the same habits, but they do not often write the
same ID.

But an ID has one job, to be different from all the others, and an ID from memory gives no guarantee:

- **Placeholders repeat.** `A1B2C3D4-E5F6-7890-ABCD-EF1234567890` is the ID of 23 installers in my sample, with 23
  different owners. It is also the ID of two different programs in winget. On 24 December 2026 GitHub search found it
  in about 99,600 files.
- **Installers trust this ID.** Inno Setup uses it to recognise a program that is already installed
  ([manual](https://jrsoftware.org/ishelp/topic_setup_appid.htm)). Two programs with the same AppId look like one
  program.
- **Some models repeat the whole ID.** With the usual settings, Gemini 3.5 Flash-Lite gave 6 of 20 apps an ID that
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
  owner. This is why I also used winget and Julia, which are complete lists.
- There are few GitHub files between the two periods (45 from December 2022 to 2023, 55 from 2024, 81 from 2025), so
  those bars are only an indication.
- The date is the first commit of the file, or the day the program entered the list. An old program can get a new ID.
  This happened with the 3 old zigzags in winget: the ID first appears there in 2026.

I wrote each rule and my guess before I looked at the data. Some guesses were wrong. They are all in
[RULES.md](RULES.md). The rules were in a private repository, so you have to trust me on the times.

## Others who saw it

I was not the first to see this. I found these after my first counts:

- [An old UUID from Wikipedia](https://blog.peng.ly/wikipedias-old-uuid/) (November 2026) shows that newer Claude
  models often start invented IDs in the same way. The first 18 characters of one of them are in about 370 public
  files. It is the closest work to mine.
- [A Claude Code issue](https://github.com/anthropics/claude-code/issues/23222) reports invented UUIDs.
- [Julia users](https://discourse.julialang.org/t/llms-and-uuids/115217) talked about it already in June 2024.

What I add is a test with a background that can be calculated, the counts year by year, two complete lists, and a
control.

## Files

- `zigzag.py`: the test, for any file or folder.
- `count.py`: the counts on this page, from the files in `data/`. Run `python count.py`.
- `collect.py`: collects the Julia and winget lists again from the public sources. For the dates it needs the [GitHub
  CLI](https://cli.github.com). The lists change every day, so expect small differences.
- `figure.py`: the figure.
- `data/`: one line per ID, with the month and the number of changes. There are no names of projects or people, and
  the IDs are replaced by a code. The GitHub issues file has only totals. `models.csv` has the full ID from each
  answer.

The Claude models answered through Claude Code with the tools turned off, the others through Kaggle Benchmarks.

License: Apache 2.0.
