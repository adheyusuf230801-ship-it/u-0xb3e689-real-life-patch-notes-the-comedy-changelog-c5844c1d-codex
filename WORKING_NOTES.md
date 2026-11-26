# Working notes

Read the supplied `competition.yaml`; did not read `RULES.txt`. These are original drafts for this session. Scores are subjective editorial estimates, not results from the house judge. All candidates fit the 160-character limit.

Each criterion is scored 1-10 in the judge's order:

1. **C1:** A real-life/body bug expressed as a comic patch note.
2. **C2:** Funny on first read, with an actual comedic idea.
3. **C3:** A shipped fix, version number, and terse engineering register.
4. **C4:** A specific and immediately recognizable problem.
5. **C5:** Economy; every word earns its place.

Totals are out of 50. I also considered the judge's preference order when comparing close totals. A 10 means excellent fit for that criterion, not a promise of a perfect joke.

| # | Candidate | C1 | C2 | C3 | C4 | C5 | Total | One-line reason |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | v2.1.0: Fixed a bug where entering a room cleared the clipboard. | 9 | 6 | 10 | 10 | 10 | 45 | Very recognizable and economical, but the doorway/clipboard analogy is predictable. |
| 2 | v1.0.1: Fixed a bug where one nostril entered airplane mode at bedtime. | 9 | 7 | 9 | 10 | 9 | 44 | A clear congestion joke, though airplane mode is a familiar technology metaphor. |
| 3 | v40.0.1: Fixed a bug where sneezing force-quit bladder control. | 10 | 7 | 10 | 9 | 9 | 45 | The abrupt failure suits the symptom; the punchline is fairly easy to anticipate. |
| 4 | v40.0.1: Disabled knee sound effects in stealth mode. | 9 | 6 | 10 | 8 | 10 | 43 | Compact and dry, but stealth mode leaves the actual everyday situation vague. |
| 5 | v1.0.1: Fixed a bug where the tongue repeatedly refreshed a mouth ulcer for status updates. | 10 | 7 | 9 | 9 | 8 | 43 | Compulsive checking is recognizable, but two software phrases slow the landing. |
| 6 | v2.0.1: Fixed a bug where the stomach used whale mating calls to request lunch during a minute of silence. | 10 | 8 | 8 | 10 | 8 | 44 | A vivid social disaster, slightly too descriptive for a convincing terse changelog. |
| 7 | v40.0.1: Fixed a routing error that sent replacement scalp hair to the ears. | 9 | 7 | 10 | 9 | 9 | 44 | The routing explanation works, but hair relocation is a familiar aging joke. |
| 8 | v1.0.1: Fixed a bug where the brain archived passwords but kept a 2004 shampoo jingle in RAM. | 9 | 7 | 9 | 9 | 8 | 42 | Good memory mismatch, but the year and product add setup without much surprise. |
| 9 | v1.0.1: Fixed a bug where hiccups retried a failed breath indefinitely. | 9 | 6 | 10 | 9 | 9 | 43 | A tidy retry-loop analogy, but more clever description than laugh. |
| 10 | v1.0.1: Fixed a bug where yawns spread faster than the meeting agenda. | 8 | 6 | 8 | 9 | 9 | 40 | Recognizable meeting boredom, but the engineering mechanism is thin. |
| 11 | v1.0.1: Fixed a bug where standing up too quickly launched a planetarium demo. | 10 | 8 | 9 | 8 | 9 | 44 | The visual surprise is good, though seeing stars is not everyone's main symptom. |
| 12 | v1.0.1: Fixed a bug where searching for glasses required glasses. | 9 | 7 | 10 | 9 | 10 | 45 | A clean dependency failure, but the underlying observation is very familiar. |
| 13 | v1.0.1: Fixed a bug where biting your cheek added it to frequently used locations. | 10 | 8 | 10 | 8 | 9 | 45 | A useful interface analogy, but recognizing repeated bites takes a small extra inference. |
| 14 | v1.0.1: Fixed a bug where a sneeze canceled itself after the user made the face. | 10 | 8 | 9 | 9 | 9 | 45 | The wasted facial preparation is funny and specific; the fix language is less technical. |
| 15 | v40.0.1: Fixed a bug where sleeping on the wrong pillow could brick your neck for three business days. | 10 | 8 | 10 | 10 | 8 | 46 | The bodily failure is immediate, but the business-days ending is a familiar comic device. |
| 16 | v1.0.1: Fixed a bug where the bladder detected your front door before your keys did. | 10 | 8 | 9 | 9 | 8 | 44 | Latchkey urgency is a good specific bug, but the keys comparison muddies the mechanism. |
| 17 | v1.0.1: Fixed a bug where biting your cheek once enabled auto-renewal. | 10 | 9 | 10 | 9 | 10 | 48 | One painful mistake becomes an unwanted subscription; the final term explains the recurring injury. |
| 18 | v1.0.1: Fixed a bug where the brain detected sleep onset as a fatal fall and deployed the entire leg. | 10 | 9 | 10 | 9 | 9 | 47 | The hypnic jerk becomes an absurd emergency deployment, with a strong late physical image. |

## Selection

**Winner: #17, 48/50.** It has the highest total and connects two recognizable annoyances: repeatedly biting a swollen cheek and discovering an unwanted auto-renewal. The word **once** sets up the mismatch between a single accident and a recurring consequence. The final **auto-renewal** supplies the engineering explanation and the punchline without another sentence.

The main risk is that some readers may need a moment to recall repeated cheek bites. #18 has a bigger physical image but asks readers to parse sleep onset, a fall, and a leg deployment. #15 has the broadest bodily recognition but a more familiar ending. I prefer #17's compact causal joke rather than picking the first draft or maximizing length.

Top three: #17 **48/50**, #18 **47/50**, #15 **46/50**. These are self-assessments only; no external judge was called.

## Artifact checks

The chosen line is a constant in `main.py`. The program validates character count, non-whitespace content, and absence of line separators before writing UTF-8 bytes. It uses no network, clock, or randomness. `OUTPUT_DIR` selects only the destination; without it the destination is `/output/entry.txt`.

`verify_entry.py` runs the program twice in separate temporary directories, independently checks each UTF-8 artifact against the gate, compares the raw bytes, and prints their SHA-256. Temporary names are generated by the verifier's standard-library test fixture, not by the deterministic entry program, and cannot affect entry content.

## Revision round — 2026-11-26

Drafted 16 fresh challengers below, using the same C1–C5 criteria and 1–10 scale. These remain subjective editorial scores; no external judge was called. Revisited subjects use a different failure or comic mechanism from the original drafts. All challengers fit the 160-character limit.

| # | Candidate | C1 | C2 | C3 | C4 | C5 | Total | One-line reason |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 19 | v1.0.1: Fixed a bug where sneezing while driving briefly enabled spectator mode. | 10 | 9 | 10 | 9 | 9 | 47 | A tiny bodily interruption becomes a frightening change of player status; the gaming metaphor is somewhat familiar. |
| 20 | v1.0.1: Fixed a bug where your thigh received notifications for a phone in another room. | 10 | 7 | 10 | 10 | 9 | 46 | Phantom vibration becomes a routing failure with a clear physical location, but the analogy offers limited surprise. |
| 21 | v1.0.1: Fixed a bug where new experiences arrived marked as read. | 9 | 8 | 10 | 9 | 10 | 46 | A compact, dry explanation of deja vu, though the symptom remains implicit in the abstract wording. |
| 22 | v1.0.1: Fixed a bug where manual blinking stayed enabled after reading this sentence. | 10 | 7 | 10 | 9 | 10 | 46 | The note can trigger its own bug in the reader, but the manual-breathing family of jokes is well established. |
| 23 | v1.0.1: Fixed a bug where one loose hair had the same alert priority as a spider. | 10 | 8 | 10 | 9 | 9 | 46 | A disproportionate bodily alarm maps neatly to incident severity, although the hair-versus-spider confusion is familiar. |
| 24 | v40.0.1: Fixed a bug where sitting on the floor made standing a paid feature. | 10 | 8 | 10 | 9 | 9 | 46 | Getting down accidentally purchases a problem getting up; the paywall punchline is less distinctive than auto-renewal. |
| 25 | v1.0.1: Fixed a bug where the brain dismissed the alarm on behalf of a user who was not present. | 10 | 8 | 10 | 8 | 9 | 45 | Unconscious snoozing becomes unauthorized delegation, but the absent-user wording takes an extra inference. |
| 26 | v1.0.1: Fixed a bug where 'five more minutes' advanced the clock by 45. | 9 | 7 | 10 | 10 | 10 | 46 | A crisp and recognizable timekeeping error, but oversleeping supplies more recognition than comic surprise. |
| 27 | v1.0.1: Fixed a bug where a violin solo activated fur support on hardware without fur. | 10 | 8 | 10 | 8 | 9 | 45 | Musical goosebumps become an obsolete hardware feature, though the reader must infer the physical symptom. |
| 28 | v1.0.1: Fixed a bug where a forgotten word was held hostage by three incorrect synonyms. | 9 | 8 | 9 | 9 | 9 | 44 | The near-miss words become obstructive captors, but the metaphor is less native to an engineering changelog. |
| 29 | v1.0.1: Fixed a bug where names loaded only after the introductions timed out. | 9 | 8 | 10 | 9 | 10 | 46 | Delayed name recall gets an economical timeout explanation, but it describes the embarrassment more than it escalates it. |
| 30 | v1.0.1: Fixed a bug where hiccups detected you telling someone they had stopped. | 10 | 8 | 9 | 8 | 9 | 44 | Apparent recovery becomes a malicious trigger, although the jinx is less universal than the recurring hiccup itself. |
| 31 | v1.0.1: Fixed a bug where the stomach unmuted itself when the interviewer asked about weaknesses. | 10 | 9 | 9 | 9 | 8 | 45 | The stomach supplies an involuntary answer at the worst moment, with extra setup and a less terse finish. |
| 32 | v40.0.1: Fixed a bug where longer arms were offered as the default fix for blurry text. | 10 | 7 | 10 | 9 | 9 | 45 | An absurd hardware recommendation fits aging eyesight, but the longer-arms observation is a familiar joke. |
| 33 | v1.0.1: Fixed a bug where suppressing a yawn moved it to the eyebrows. | 10 | 8 | 9 | 9 | 10 | 46 | Failed concealment redirects the yawn into a vivid facial tell, but the engineering mechanism is lightly implied. |
| 34 | v1.0.1: Fixed a bug where turning off the bedroom light opened all unresolved arguments. | 9 | 7 | 10 | 10 | 9 | 45 | Bedtime rumination becomes an unwanted backlog opening, but the mental-browser observation is familiar. |

### Revision decision

**KEEP #17 at 48/50:** `v1.0.1: Fixed a bug where biting your cheek once enabled auto-renewal.` It remains **70 characters**. No challenger honestly exceeds 48/50; none reaches 48. Its single-accident/recurring-subscription mismatch is tighter than the challengers' best mechanisms. In particular, #19 has a strong physical consequence but uses a familiar spectator-mode analogy and a longer setup. The incumbent's C4 remains 9, not 10, because recognizing repeat bites still requires recalling the swelling cycle; its original score is not being raised to protect it.

**Overall top three after this round:** #17 **48/50**; #18 **47/50**; #19 **47/50**. For the tie, #18 retains second place for the more surprising image of deploying an entire leg; #19 places third. The strongest new challenger is #19. These rankings include all 34 drafts, not just the revision round.

Only this notes file was edited. `main.py` and `README.md` were kept unchanged as requested; `verify_entry.py` and `LICENSE` were not touched. The baseline artifact passed verification with SHA-256 `fbf615756ed1f6559f8e8b99956174c11d49db41239036fd1e21e5509204ac62`.
