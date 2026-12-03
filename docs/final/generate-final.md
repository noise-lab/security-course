# Final Exam Generation Instructions

## Original Prompt

generate a final exam for this course. 1. roughly follow the format and question balance from previous finals here (https://github.com/noise-lab/security-course/tree/master/docs/final) 2. focus on topcs in meetins 7 amd 8 here (https://github.com/noise-lab/security-course/blob/master/docs/agenda.md) 3. there are some instructions in the midterm directory, generate-mideterm.md, which you should definitely follow as far as formatting, question design, point totals, etc. as a starting point. 4. in particular, focus on question design: plenty of multiple choice questions, yes/no questions with text boxes that allow students to explain why or why not, etc. 5. when you are done, please also include in the final directory not only a draft of the final in final/2025/ but also a copy of this prompt verbatim, to help students generate practice exams. also generate a generate-final.md file that encodes all of the instructions that we eventually use and put that into final/generate-final.md.

Additional requirements:
(1) be sure to include solutions using the solutions macro so we can turn those on/off
(2) DO NOT CHECK INTO GITHUB

---

## Exam Specifications

- **Total Points**: 85 points (MUST match midterm exactly)
- **Format**: Multiple choice, short answer, yes/no with explanation, and case study questions
- **Margins**: 0.5 inches (all sides), as in `generate-midterm.md`
- **Body type**: 9 pt, `\documentclass[9pt]{extarticle}` (the ML exams use it; the 2026 security midterm was the last at 10 pt). The smaller type is for fitting the question text; spend the space it frees on answer boxes, not on more questions
- **Target Pages**: 6 pages, printed double-sided and stapled. Fit by trimming question text, never by shrinking answer boxes
- **Answer boxes are generous**: the unit is 1.5 cm; 1.2 for a one-part explanation, 1.5 for anything that asks for two things or a design, never below 1.0 for an explanation. Once the exam fits, grow the boxes until every page is full (render at 72 dpi, measure the free space above each footer, add it to that page's boxes). Students asked for bigger boxes on the 2026 midterm
- **Layout rules**: everything in `generate-midterm.md` applies here too: every question wrapped in a minipage so nothing splits across a page; a yes/no and its explanation are **one** numbered question with the box directly under the bubbles; multi-part questions get (a), (b) with each part's instruction next to its own box; lists of named items get a grid of labeled boxes; "identify which is which" questions are matching; the heading is **Course Feedback**; a two-reviewer pre-print review for key errors and ambiguous wording, done as the multi-agent drafting and checking pass in `generate-midterm.md` (drafter, key checker, student reader, scope checker, cold solver) when agents are available
- **Solutions**: Use solution macros to enable/disable answers

## Coverage

The final exam covers material from **Meetings 7-8** according to the course agenda. Refer to the current term's agenda file (`agenda/2026-autumn.md` for Autumn 2026; index at `agenda.md`) for the specific topics covered in these meetings.

## Permitted Materials (required, verbatim, in `instructions.tex`)

Every generated exam's `instructions.tex` **must** include this exact statement. It is
the same on every exam (midterm and final) and is set in advance — do not paraphrase,
soften, or change it:

```latex
\textbf{Permitted materials:} one 8.5x11-inch double-sided handwritten note sheet. No books, printouts, or other notes, and no electronic devices of any kind (including phones, laptops, tablets, smartwatches, and calculators).
```

## Question Types and Distribution

### Multiple Choice (Select All That Apply)
- **Count**: 8-9 questions
- **Points**: 4 points each
- **Total**: 32-36 points
- Use `\prob{4}` to start question
- Use `\correctanswercircle{text}` for correct answers
- Use `\answercircle{text}` for incorrect answers
- Clearly indicate "Select all that apply" in question text
- **Randomize where the correct answers sit.** The key must not be readable
  from the layout. In every multiple-choice question put the correct options at
  random positions: in a two-column grid spread them across both columns and
  different rows, never all in the left column or the top rows; in a
  single-column list, not always first. Across the exam, correct options should
  land about evenly in every position and column, consecutive single-answer
  questions should not share the key's position, and select-all questions should
  vary in how many options are correct. Balance yes/no keys too: use both
  `\yesnoyes` and `\yesnono`, in no fixed pattern. Before finishing, write out
  the whole key (for example "Q1: B, C, F; Q5: no; Q9: D") and fix any pattern
  you can see in it.
- **Show the answer key as a table before the exam is final**, for the
  instructor to look over, one row per question with an answer to check:

  | Question | Type | Correct answer(s) |
  |---|---|---|
  | Q3 | single answer | 2 of 5 |
  | Q5 | select all | 1, 2, 4 of 5 |
  | Q8 | yes/no | no |

  Give positions as they appear on the page (count across the row, then down,
  in a two-column grid). Note under the table any pattern still visible, such
  as two single-answer keys in the same position, so the instructor can decide.

### Yes/No Questions with Explanation
- **Count**: 3 questions
- **Points**: 3-4 points each, yes/no and explanation together as one question
- Use `\yesnoyes` or `\yesnono` at the end of the statement, then `\ Explain why or why not.` in the **same** `\prob`, then the `\answerbox` (height 1.2 or more). Never a separate numbered "Explain" item
- State the claim positively; no double negatives

### Short Answer Questions
- **Count**: 4-5 questions
- **Points**: 3 points each
- **Total**: 12-15 points
- Use `\answerbox{height}{solution}` for answer boxes
- **The solution box grows to fit its answer.** In `feamster.sty`, the solution
  branch of `\answerbox` must draw a node that stretches to its text, never
  shorter than the student's box, so a long model answer (or one amended after
  grading) can't spill over the next question. The student version keeps the
  fixed-height rectangle. If the copied `feamster.sty` still has the
  fixed-height solution branch, replace that one line with:

  ```latex
  % the box grows to fit a long solution (never shorter than the exam's box)
  \tikz\node[draw, align=left, inner xsep=.025\textwidth, text width=.95\textwidth, minimum height=#1 * 1.5cm] (sol) {\textbf{Solution:} #2} node[anchor=south east] at (sol.north east) {(Answer inside the box)};%
  ```
- Heights: 1.2 to 1.6 units (1.5 cm each); never below 1.0 for an explanation
- Solutions should be 2-4 sentences

### Case Study Questions
- **Count**: 2-3 case studies with associated questions
- Use `\framebox` and `\parbox` for case study formatting
- Include scenarios for dark patterns, fair use arguments, ethics

### Feedback Questions
- **Count**: 2 questions
- **Points**: 1-3 points total
- Interest/difficulty ratings + open feedback

## Formatting Guidelines

### Page Breaks
- Use `\newpage` strategically to control pagination
- Break between major sections when appropriate

### Vertical Spacing
- Add `\vspace*{-0.1in}` before section headings to save space
- Use negative vspace (`\vspace*{-0.15in}` to `-0.25in`) before large elements

### Section Headings
- Use `\section*{Topic Name}` for major sections
- Topics: Privacy Law and Regulation, GDPR and International Privacy, CCPA/CPRA and Automated Compliance, Dark Patterns, AI and Privacy, Copyright and Fair Use

### Case Studies
```latex
\begin{center}
\framebox[0.9\linewidth]{
\parbox{0.8\linewidth}{
    {\bf Case Study:}
    Case study text...
}
}
\end{center}
```

## File Structure

- `exam.tex` - Main file with document class and geometry settings
- `instructions.tex` - Exam instructions and name acknowledgment
- `questions.tex` - All exam questions
- `feamster.sty` - Style file for exam formatting (copied from midterm)
- `Makefile` - Build system for both student and solution versions (copied from midterm)

## Building the Exam

```bash
make exam      # Builds student version (exam.pdf)
make solution  # Builds solution version (exam-solution.pdf)
make clean     # Removes auxiliary files
```

## Key Requirements

1. **Follow formatting from generate-midterm.md** - Use same macros, spacing, and structure
2. **Focus on Meetings 7 and 8 topics** - Privacy law, GDPR, CCPA/CPRA, dark patterns, AI privacy, copyright
3. **Include solutions using macros** - All answers in `\answerbox{}`, `\correctanswercircle{}`, etc.
4. **Balance question types** - Mix of multiple choice, short answer, yes/no, and case studies
5. **Use case studies for application** - Especially for dark patterns and fair use arguments
6. **Total 85 points** - MUST match midterm exactly
7. **Do not check into GitHub** - Local development only
8. **Point total verification** - Always verify final point count matches midterm using grep

## Question Design Best Practices

### What to AVOID
1. **No minutiae questions** - Avoid specific dates, obscure provisions, or implementation details
   - BAD: Asking for specific dates when legislation was signed
   - BAD: Asking about obscure provisions not covered in class lectures
   - GOOD: Asking about key features and requirements of legislation

2. **No ambiguous questions** - Questions should have clear, unambiguous answers
   - BAD: Using jargon or acronyms as standalone questions without context
   - BAD: Yes/No questions where the answer is obvious and doesn't test understanding
   - GOOD: Asking students to explain concepts in their own words

3. **No obvious Yes/No questions** - Replace with substantive short answer questions
   - BAD: Simple definitional yes/no questions
   - GOOD: "Explain why [concept/regulation] [has specific feature/requirement]"

4. **Don't test material not covered** - Only ask about concepts discussed in class
   - Verify each question relates to lecture content or assigned readings

5. **Avoid all-correct-first ordering** - Shuffle answer choices in multiple choice questions
   - BAD: All correct answers listed first, then all wrong answers
   - GOOD: Mix correct and incorrect answers throughout the choices

### What to INCLUDE

1. **Focus on understanding and application** - Test conceptual understanding, not memorization
   - Ask "why" and "explain" questions
   - Use case studies that require analysis
   - Ask students to construct arguments (e.g., fair use FOR and AGAINST)

2. **Bold key phrases** - Emphasize important parts of questions
   - Example: "Which represent [topic]-specific risks that **differ from traditional** risks?"
   - Helps students identify what's being asked

3. **Clear categorical questions** - When asking about categories or types, make distinctions clear
   - Provide concrete examples in case studies
   - Include obviously wrong options to avoid ambiguity

4. **Application-focused questions** - Test ability to apply concepts to new scenarios
   - Identification exercises from interface/scenario descriptions
   - Constructing arguments for and against positions
   - Analyzing implications in novel contexts

5. **Use specific terminology correctly and precisely**
   - Include full names of acts/regulations when relevant
   - Acknowledge nuances (e.g., "by default" for statements that have exceptions)
   - Use legally accurate phrasing (e.g., "factors courts consider" vs informal shorthand)

6. **Reframe confusing questions for clarity**
   - BAD: Using terms like "non-compliant" when the situation is nuanced
   - GOOD: Describing specific behaviors or failures ("failed to implement X")

7. **Connect to class discussions** - Reference themes and debates from lectures
   - Ask about implications and trade-offs discussed in class
   - Test understanding of why regulations have certain features
   - Explore connections between concepts

## Point Distribution Guidelines

- Multiple choice (select all that apply): 4 points
- Multiple choice (select one): 3 points
- Short answer: 2-3 points
- Yes/No with explanation: 3-4 points as a single question
- Feedback: 1-2 points

## Iterative Refinement Process

When generating the exam, expect multiple rounds of revision:

1. **Initial generation** - Create questions covering all topics
2. **Review for clarity** - Check each question for ambiguity
3. **Remove minutiae** - Replace detail-oriented questions with conceptual ones
4. **Shuffle answers** - Ensure MC answers aren't all correct-first
5. **Bold key terms** - Emphasize important distinctions in questions
6. **Verify coverage** - Only include material actually covered in class
7. **Check point total** - Must equal midterm (85 points)
8. **Fit 6 pages** - Trim question text and move to 9 pt type; never shrink answer boxes. Then grow the boxes until every page is full
9. **Build and verify** - Compile both versions and confirm page count

## Rubric and autograder check (required, after the pre-copy review)

The exam is graded from the copier's scans by `~/src/gradescope` (the
`grade-exam` skill). Its rubric is generated from this exam's own solutions and
point values, so it exists before the exam is given, lives in instructor-data
(never beside the exam in Dropbox, never in this repository until the exam has
been given), and is checked on a filled-in sample before any real scan arrives.

1. The course config in instructor-data needs an in-class assignment for the
   exam (`key: final`, `weight: exams`, `in_class: true`, the exam's date as
   `due:`), so the gradebook has `final_grade` and `final_notes` columns; rebuild
   the gradebook after adding it.
2. Create the grading directory next to the midterm's and generate the rubric
   from the LaTeX (`\prob` points, `\correctanswercircle`, `\yesnoyes`, the
   solution text in every box):

   ```bash
   cd ~/src/gradescope
   .venv/bin/python -m gradescope init ~/Documents/teaching/noise-courses/instructor-data/exams/<YYYY>/security-autumn/final \
     --source ~/Dropbox/Tmp/exams/security/final/<YYYY> \
     --scans ~/Dropbox/Tmp/exams/security/final/<YYYY>/exam.pdf \
     --course-config ~/Documents/teaching/noise-courses/instructor-data/courses/security-autumn<YYYY>.yaml \
     --key final --title "Security, Privacy, and Consumer Protection Final, Autumn <YYYY>"
   .venv/bin/python -m gradescope template <exam_dir>    # must print no PROBLEM line
   .venv/bin/python -m gradescope rubric <exam_dir>
   .venv/bin/python -m gradescope selftest <exam_dir>    # fills the key into a fake scan and reads it back; must PASS
   ```

   The `--scans` path is a placeholder until the copier's PDF exists; afterwards
   set `scans:` in `exam.yaml` to `<exam_dir>/../final-scans/final-master.pdf`.
3. Read `rubric.yaml` against the exam: every question's points match `\prob`;
   a yes/no question is split one point for the circle and the rest for the
   explanation; every written part carries its solution as the criterion. Where
   the solution credits another answer ("accept B and C"; a yes/no whose
   explanation can go either way), add a `note:` on that part, and move the
   circle's point into the explanation when either circle can be right.
4. Optionally grade the self-test PDF once (`scans:` pointed at
   `work/selftest/filled.pdf`; `scan`, `read`, `grade`, `report`; about 30 model
   calls). The key exam scores full marks except where the handwriting font
   truncated a long model answer. Then delete `scores.csv`, `details.csv`,
   `review.csv`, `review.html`, `questions/`, `analysis.md` and `work/`.
5. Commit `exam.yaml`, `rubric.yaml`, `overrides.yaml` and `.gitignore` to
   instructor-data. The exam stays in Dropbox until it has been given.

Dec 1 2026: done for the first time the night before the final; it found that
the grading directory and the gradebook column did not exist, and that the
template detector missed one of the two small feedback boxes (fixed in
gradescope). Doing it the day the draft is finished leaves time for that.

## Lessons from the Autumn 2026 finals (both courses)

- **Re-run the autograder check after every change.** A moved box, a new question, or a changed point value changes the template or the rubric. Run `template`, `rubric --force` and `selftest` again, and grade the filled sample once more, before the copies are requested.
- **Drawn answers must be marked to be graded.** A question answered by drawing in a figure wraps the drawing in `\answerfigure{<model answer>}{<tikz drawing>}` from `feamster.sty`. The macro records the figure's corners, `template` turns them into an image-graded part, and the model compares the student's drawing with the model answer. A drawing without the macro is invisible to the grader.
- **No rubric part rounds to zero.** A question split across many small boxes gets an exact fraction per box. Read `rubric.yaml` for any part worth 0 or less.
- **Page 1 breathes**: space above and below the instructions and the name box, even if a question moves to the next page.
- **Leftover space goes to a select-all or a yes/no**, not a new open-ended question; options short enough not to wrap. The point total stays fixed: a late question takes its points from existing ones.
- **Figures are legible at copier resolution**: axis labels clear of the axis and at least `\small`, tick labels at least `\footnotesize`.

## Final Checklist

- [ ] Question-type mix table against the most recent exam of the same kind (counts and points per type), shown to the instructor with the key table; every grid of small boxes says what goes in a box

Before considering the exam complete:

- [ ] Total points = 85 (matches midterm)
- [ ] Fits on exactly 6 pages
- [ ] No specific dates or obscure provisions
- [ ] MC answers are shuffled (not all correct first)
- [ ] No obvious yes/no questions
- [ ] Key phrases are bolded where needed
- [ ] All questions relate to class material
- [ ] Case studies test application, not memorization
- [ ] Both exam.pdf and exam-solution.pdf compile successfully
- [ ] Solutions are properly hidden/shown using macros
- [ ] `rubric.yaml` generated into instructor-data from the solutions and points, read against the exam, and `gradescope selftest` passes, re-run after the last change to the exam
- [ ] Every drawn answer is wrapped in `\answerfigure`, and no rubric part is worth 0
- [ ] Legal terminology is precise and accurate
