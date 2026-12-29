# The rules, the guesses and what happened

I wrote every rule before I looked at its data, with the result that would make it hold, the result that would make it
fail, and my guess. Between the two the answer is "I do not know". All of this happened on 24 December 2026, Italian time.
The rules were in a private git repository, so this is not a public preregistration.

"Zigzag" means 23 or more changes between letters and digits in the 32 characters of a UUID. Placeholders are always out.

| Rule | Written | What had to happen | What happened | Verdict |
|---|---|---|---|---|
| 1. The same ID for different apps | 14:16 | Holds if at least 3 of 5 Claude models give the same whole AppId to different apps in 25% of the answers. Fails if none is over 5%. | 100 scripts. The question did not ask for an ID and only 28 had one. No whole ID repeated. | **Failed** |
| 2. The same first block in the world | 14:22 | Take 5 first blocks that Claude models like. Holds if at least 3 are in public files of 5 or more owners, and none of 20 random blocks is. | 41, 55, 11, 5 and 15 owners. Random blocks: 0 or 1 owner (19 blocks, one search failed). | Holds, but others had already seen it |
| 3. Inno Setup scripts on GitHub | 14:33 | Holds if zigzags are under 3% before 30 Nov 2022 and at least 20% in 2026, with 40 files or more in each period. Fails if 2026 is under 5% or if it was over 6% before. | 0.3% and 40%. | Holds |
| 4a. WiX files | 14:41 | Holds if under 3% before and at least 15% in 2026. Fails if 2026 is under 5%. | 0 of 328, then 29%. | Holds |
| 4b. Minecraft add-ons | 14:41 | The same as 4a. | 0 of 84, then 9.2%. | **I do not know** |
| 5. Models of other companies | 14:41 | Holds if in 2 of 3 companies at least half of the IDs are zigzags. | At temperature zero: OpenAI 62 of 101, Google 50 of 59, xAI 20 of 20. I had planned Qwen, but Kaggle did not have it, so I used xAI. The two newest GPT models had 1 of 40. | Holds |
| 6. Codes pasted in GitHub issues | 14:47 | Holds if in 2 of 4 types of code the share goes from under 0.5% to at least 3%. Fails if 2026 is under 1% in at least 3 types. | Under 1% in all 4. The codes that people paste in issues are real. | **Failed** |
| 7. Other traces of AI in the same project | 14:49 | Holds if projects with a zigzag have these traces at least 10 points more often, with p under 0.01. | 48.4% against 37.6%, p 0.003 (one-sided test). | Holds, just |
| 8. Two companies, the same beginning | 14:56 | Holds if at least 3 different beginnings of 8 characters come from models of 2 companies. Fails if none. | 2, with the answers I had then: Claude with the usual settings, the others at temperature zero. | **I do not know** |
| 9a. Julia, the full registry | 15:02 | Holds if under 1% before and at least 3% in 2026. Fails if 2026 is under 1%. | 0.33%, then 3.5%. | Holds |
| 9b. winget, the full list | 15:02 | Holds if under 1% before and at least 15% in 2026. Fails if 2026 is under 5%. | 1.2% (3 of 250), then 35.2%. I looked at the 3 after: old programs whose ID first appears in winget in 2026. | **I do not know**, as written |
| 10. Who signed the commit | 15:04 | Holds if at least 50% of the IDs in commits signed by an AI assistant are zigzags, at least 15 points more than in the others, with p under 0.01. | 66% against 35%, p 0.000000004 (one-sided test). | Holds |
| 11a. The whole IDs of the models, in the world | 15:24 | Search GitHub for each of the 298 IDs that the models gave me, in the same answers as rule 8. Holds if at least 10 are in public projects and none of 30 random ones is. Fails if 2 or fewer are. | 2 of 298, and both are made of pieces in order, like `1A2B3C4D-5E6F`. None of the 30 random IDs. | **Failed** |
| 11b. The same ID again, with the usual settings | 15:24 | At temperature zero some models had given the same whole ID to different apps. Holds if with the usual settings at least 3 models of 2 companies do it in 25% of the answers. Fails if none does. | One of the 10 models from OpenAI, Google and xAI: Gemini 3.5 Flash-Lite, 6 of 20. | **I do not know** |
| 12a. Firefox, the list of the store | 16:58 | Only version 4 IDs. Holds if under 0.5% before and at least 2% in 2026. Fails if 2026 is under 0.7%. I had already seen 8 IDs of December 2026, to test the access. | 0.19%, then 4.3%. | Holds |
| 12b. Firefox, one ID per author | 18:18 | I had seen the counts month by month, and I was afraid that a few authors with many extensions made the result. The same limits as 12a, with one ID per author in each period, chosen at random. | 0.20%, then 6.1%. The zigzags of 2026 come from 379 authors, and nobody has more than 4. | Holds |

Each time "holds" was the result that I thought most likely. It was wrong for 1, 4b, 6, 8, 9b, 11a and 11b.

I had also planned a count in public scripts for rule 1. I did not do it, because the first part failed.

## The threshold

I chose 23 before I collected the public files. A random ID passes it 0.23% of the time. In my first test 149 of 159 IDs
from eight Claude models passed it. With a lower threshold I would see more IDs, and also more mistakes: with 19 or more, a
random ID passes 8% of the time.

## Things I saw after

These did not have a rule before, so they are only indications.

- Before 2022 the average number of changes in the Inno Setup IDs is 15.1, and it should be 14.4. The difference is small,
  but it is there. It disappears at 23, the threshold that I use.
- With 19 changes or more, 45 of 356 IDs pass before ChatGPT (13%) and 369 of 692 in 2026 (53%).
