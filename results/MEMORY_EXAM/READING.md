# Does the new project memory help? A blind exam (25 December 2026, 11:12)
**Question.** Can a fresh agent find what is known in this project better with the new memory (map, 26 topic cards, search program) than with the project as it was that morning?
**How.** Another agent wrote [24 questions and a key](questions.txt) without telling me any topic, with every answer sourced from the state before the new memory (commit a40c336). Four fresh agents answered all of them, at most 70 tool calls each: two in a copy of the old project, two in a copy with the new memory (bac2155). Two graders marked the answers without knowing who wrote them; the letters were mixed anew for every question.

|project|taker|score, both graders the same|tool calls|
|---|---|---|---|
|old|k|95.8%|32|
|old|m|95.8%|41|
|new memory|n|100%|34|
|new memory|p|100%|41|

**Gain: 4.2 points. My forecast (#238, 55%) was at least 15. Missed.** The stop rule written beforehand said: under 5 points, drop the cards, keep only the hook and the short handoff. **Done:** the cards and the helper that showed them are gone (last version: `git show 53a5f07:research/CARDS.md`), the map was cut to rules.

**What the exam shows.** Whoever is asked a clear question *and looks* finds the answer in the old notes, too. So the knowledge was findable. The two slips of the old group were a withdrawn result quoted as valid (question 18: only the first report was read, not its review) and two answers without one required part.
**What it does not show.**
- *The marks are at the ceiling:* 21 of 24 questions have four full marks. A harder exam could have told more; the rule was fixed before, so it counts as it is.
- *The case that started all this was another one:* the owner asked about HRLR, his words lay on my screen, and I still answered from a wrong roadmap line. That is failing to look, not failing to find. Every exam question asked the takers to look.
- *No taker was quite empty:* a three-line memory note (one line says what HRLR means, question 1) and the titles of the last five commits (question 21) stood in the context of all four.
- Two takers per group are few. Without the three doubtful questions (1, 21, 24) the picture is the same: 95.2% against 100%.

**What stays, and why.** The *brief* at the start and after every compression puts the owner's last messages, word for word, and the live state in front of me without my having to look. It was seen working after a compression on 25 December. The *guard* refuses commands that would open the closed files; seen working. Neither was tested by the exam.
**Second forecast (#239, 70%), missed as well.** The topic helper brought the owner's words for HRLR, but the right card for only 5 of 10 other real messages ([test](topic_helper_test.py), [output](topic_helper_test.txt)). Which messages, and which card counts as right, was fixed before I saw any output, by me. The owner usually describes a topic instead of using its name, and a helper that looks for names then shows the wrong card. That is a second reason for dropping it.
