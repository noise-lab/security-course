# Grading notes: Security, Privacy, and Consumer Protection final, Autumn 2026

Instructor decisions about this exam that grading must follow. The `grade-exam` skill reads this file before grading and before entering or returning any grade. Notes that change scoring are also mirrored as a `note:` on the part in `rubric.yaml`, so the grader applies them; this file is the source of truth, and the two must agree. Exam given 2026-12-02 (24 questions, 80 points, 6 pages); source published in `security-course/docs/final/2026/`.

## Standing policy

The instructor's standing grading policy applies to this exam as to every exam: benefit of the doubt on marks, the higher of two independent grades, partial credit everywhere, one correct reason answers "why or why not", a correct answer not in the key gets credit, ambiguity goes to the student, and a class-wide fix never lowers a score. It is written out in the `grade-exam` skill (instructor-tools) and built into the grader's prompts. This file records only decisions specific to this exam.

## Grader settings (2026-12-02)

`image_if_confidence: 0.8`, `second_opinion: higher`, `ambiguous_bubbles: favor_student`, per the standing policy. The rubric committed before the exam (d1bbbbe) was missing these three lines; the first grading pass ran without them, they were added the same evening, and `grade` was re-run before any grade was looked at or released. Rubric notes written before the exam was given, from the solution text: 5c, 7b, 12a, 18b, 18c, 21 (see `rubric.yaml`).

## Bubble reading fixes (gradescope, 2026-12-02)

- The first sheets through the feeder were skewed enough that the page alignment was off by up to half a row; reading each bubble alone let empty options settle on filled neighbours and read as marked (on one Q1, three filled read as five). Bubbles are now located as a block per question. Every reading that changed was checked by eye against the scan.
- Two light-pencil fills (grey, not dark) read as blank; light fills now read as ambiguous, so `favor_student` applies to them.

## Roster

60 exams, 60 active students on the roster: everyone took the final. Nine name boxes were unreadable to OCR and three were weak matches; all twelve were read by eye and recorded under `matches:` in overrides.yaml.

## Scans (2026-12-02)

- 13 copier emails from tree2 (Canon, files 0515_001 to 0515_338, contiguous, 354 pages) plus one exam taken remotely (6 pages), appended last.
- Combined in that order into `final-scans/final-master.pdf` (360 pages); originals kept in `final-scans/raw/`. Backed up off-site.

## Decisions while grading (2026-12-02)

Five reviewers each reread one block of questions against every scan crop below full marks, every flagged mark, and the class splits in `analysis.md`. Their rubric notes are in `rubric.yaml` (marked "Review Dec 2 2026"); every regraded part kept the higher of the old and new score, and per-answer raises are `points:` overrides. No score was lowered.

Class-wide decisions:

- **Q6 (CPRA opt-out requirements):** B (header/footer link) and C (GPC disclosed in the privacy policy) are credited whether marked or blank (`correct: either`). The class slide presents them as alternative ways to comply ("a site can pick one"), so leaving one blank is a reasonable reading of "requirements discussed in class". 22% left C blank.
- **Q16 (encrypted DNS, who can still learn the hostname):** A (the on-path network operator) is credited whether marked or blank. 50% left it blank; the assignment taught the SNI leak, but the DNS slide says DoH "defeats on-path eavesdropping" without the SNI caveat. B (the coffee shop's resolver) stays wrong.
- **Q18c (the factor behind the authors' best argument at stage D):** the key is factor 4 (market effect) and half the class wrote something else. Factor 1 offered as the authors' argument (the outputs serve the same purpose as the books; not transformative) also earns full credit: "best argument" is a judgment, and since Warhol factor 1 also asks whether a use serves the same purpose. A stage letter, factor 2 or 3, or an argument for the defendant earns nothing.
- **One correct reason answers the question (standing policy 4), applied where the grader had used the model answer as a checklist:** 2b (deception without the words "Section 5"), 4 (the default decides, with class evidence; the opt-out dark-pattern reading also credited), 7b (the page cannot show back-end sharing), 9b (vendor-tool failure modes from the lecture notes), 12a (any justice reason for the verdict), 13 (the data/instruction confusion and its SQL/XSS link may be one sentence), 14b (local logs are still subject to subpoena; NYT v. OpenAI not required), 19a, 19b, 20 (one factor tied to the declarations/implementations distinction; factor 4 not required), 21 (one reason the law tilts to takedown).
- **Q10** is scored as its two questions, 2 + 2: the federal basis (FTC Act Section 5) and the family (obstruction). "Asymmetry" and the Amazon case are examples, not requirements.
- **5a, 5b:** consistency notes so the same answer earns the same points.
- **Marks** (recorded per exam in `overrides.yaml`): arrows drawn at options instead of filled bubbles counted as marks (one exam, Q11); an x written beside an option counted (one exam, Q16). Q23b: two difficulty ratings the reader missed were read by eye.
- **Higher of independent runs:** the exam was graded more than once tonight (before and after the settings and bubble fixes); where an earlier run gave a written part a higher grade on the same answer, the higher grade stands.

## Released (2026-12-02)

Grades entered in the gradebook and posted to each student's Gradebook issue the evening of the exam. Regrade requests: comment on the Gradebook issue.

## Regrade batch log

- **2026-12-10.** 1 regrade request about the final on 3 questions (Q6,
  Q10, Q17). All 3 kept as graded, each under a rule applied to every
  exam (select-all scoring for Q6 and Q17; the class-wide rule for Q10's
  legal basis), with the reason given on the issue. No score changed.
  Class mean 76.19 of 80 (median 77.5).
