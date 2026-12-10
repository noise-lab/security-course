## Course Format

The course will have several components:

1.  **Lectures:** The class meets once per week, covering the
    topics covered on the [course schedule](index.html), approximately two
    topics per meeting. Attendance is expected in lecture.
2.  **Debates:** We will reserve some of the class meeting time for
    policy debates around the topics covered on the schedule. The
    frequency of these will depend on course enrollment levels but will
    occur no more frequently than weekly.

Class meeting time is structured according to the appropriate agenda template:

- [Fall term (3-hour on-campus meetings)](agenda-template.md)
- [Summer term (2-hour Zoom meetings)](agenda-template-summer.md)

## Recommended Background

**Prerequisites:**

There are no official pre-requisites for the course, and you are welcome to
take the course with the permission of the instructor. Some basic knowledge of
computer science, computer systems, and programming will be very helpful, as a
couple of the assignments involve programming in lauguages like Python and
Javascript. (Knowledge of Javascript is not assumed for the course!)

The courses below are not required but may be helpful background.

- CMSC 15400
- CAPP 30121: Computer Science with Applications I
- CAPP 30122: Computer Science with Applications II

## Grading

| Component | Weight |
|-----------|--------|
| Midterm and Final Exam | 40% |
| Debate | 35% |
| Lab Assignments | 20% |
| Participation and In-Class Quizzes | 5% |

- **Lab Assignments (20%).** The course will have a sequence of lab
  assignments, as outlined on the [schedule](index.html). **All assignment
  release dates and due dates are published on the schedule at the start of
  the term, and we adhere to that schedule**, so you can plan your work from
  day one. Each assignment includes an **up-front grading rubric** so you know
  exactly how it will be evaluated. Instructions for turning in assignments
  will be posted on Canvas.
  **Important:** Lab assignments will be graded primarily for completion.
  While we encourage the use of AI tools to assist with assignment completion
  (with proper acknowledgment and explanation of your prompting approach),
  the key learning objective is understanding the underlying concepts. We
  reserve the right to test your understanding of assignment topics through
  various means including pop quizzes in class, oral examinations, midterm/
  final exams, or other assessment methods to ensure you have grasped the
  fundamental concepts.
- **Midterm and Final Exam (40%).** The class will have a midterm exam
  and a final exam. See the **[Exams](#exams)** section below for the
  permitted-materials policy and practice materials.
- **Debate (35%).** You will participate in one debate during the term,
  on a topic related to security, privacy, and consumer protection. You
  will be graded according to the [debate rubric](debates/format.md#grading)
  covering preparation and research, argument quality, rebuttal and
  responsiveness, use of evidence, and engagement — **not** on which side
  "wins" (you may be assigned the harder position).
- **Participation and In-Class Quizzes (5%).** Ask good questions, get
  to know the instructor and TAs, show up to office hours, and generally
  interact with the class as much as possible! There may be periodic
  in-class quizzes to check attention and participation.
  - **Optional Reading Responses.** Students may optionally submit
    reading responses on any of the assigned readings. These responses
    help me identify topics that would benefit from additional coverage
    or attention in class. Submitting thoughtful reading responses can
    count toward your participation grade.

## Exams

There is an in-class midterm and a final.

**Permitted materials:** one 8.5x11-inch double-sided handwritten note sheet. No books, printouts, or other notes, and no electronic devices of any kind (including phones, laptops, tablets, smartwatches, and calculators).

This policy is **identical for the midterm and the final**, is **printed on the exam
itself**, and is **set in advance** — it will not be changed or announced differently
at exam time. This section is the authoritative statement of what is permitted; if you
are ever unsure, this is the rule.

**Practice materials.** Past midterms and finals are linked from the
[course homepage](index.md#exams) so the same study materials are available to everyone
— you should not have to dig through the repository to find them.

### Exam scheduling

Exams are given on the date and at the time announced on the course's dates
sheet and in class; the registrar's exam slot is not used unless the course says
so. The rules:

- **Taking an exam early is fine.** If you have a conflict, ask at least a week
  ahead and we will arrange an earlier sitting, in person or by video conference.
- **Taking an exam late is not. Do not ask to take an exam after the class has
  taken it.** Once an exam has been given, its questions are known to the class.
  A late sitting is then either a different exam, which cannot be graded on the
  same scale as everyone else's, or the same exam under conditions that are not
  fair to the students who took it on time. The whole class is also graded at
  once, so that one rubric and any class-wide adjustments apply to everyone; a
  late exam falls outside that process.
- **Being out of town is not a reason to move an exam.** We can administer the
  exam remotely by video conference at the scheduled time.
- Whether a reason justifies an early sitting is at the instructor's discretion.
  Illness or a family emergency at the time of the exam is handled case by case;
  tell the instructor as soon as you can, before the exam if at all possible.

## Late Policy

We understand that sometimes life events occur and that it's not always
possible to meet every deadline. As such, we are willing to accept late
assignments according to the following policy:

- You start the term with a grace period "balance" of 96 hours.
- Each assignment will be due at 11:59 p.m. (Chicago Local Time) on the
  due date.
- For each assignment, every hour late (or fraction thereof) that you
  turn in the assignment will subtract one hour from your grace-period
  balance. For example, if you turn in your assignment at 1:02 a.m. the
  morning after the due date, we will count this as two hours against your
  grace period.
- As long as your grace period balance is positive, you can turn in any
  assignment late without penalty.
- Once your grace period balance reaches zero, you will receive half
  credit for any assignment that you turn in, as long as you turn it in
  within one week of the due date. If your grace period balance is zero
  and you turn in an assignment more than one week late, you will
  receive no credit for the assignment. **Important:** You must still
  turn in all assignments to pass the course, even if you receive zero
  points on an assignment. Turning in all assignments is a necessary
  condition for passing.

Excuses with medical documentation are a legitimate exception and will
not count against your late period. Any other reasons for
lateness—including but not limited to interviews, conferences, etc.—are
*not* legitimate excuses and any resulting lateness will count against
your grace period.

### How lateness is measured

Your submission is whatever is in your course repository on GitHub when we
pull it; we do not accept submissions by email or Slack. Submission times are
read from git history, by one rule:

- **The submission time is the timestamp of the earliest commit in which the
  submitted file had exactly the content we grade** (its content on your
  default branch when we pull). Moving or renaming a file, committing it again
  unchanged, or reverting a commit and then restoring it does not change the
  submission time, because the graded content already existed earlier.
- **A substantive change after the deadline moves the submission time to
  that change,** because the version we grade did not exist until then. A
  minimal touch-up (fixing a typo, a link, or an image path) keeps the earlier
  time. To decide what counts as minimal, we use a threshold: if at least 98%
  of the file's lines are unchanged, the earlier time stands. The threshold is
  arbitrary; it is set to capture the common case of a small fix, and anything
  larger is a new submission.
- If an assignment consists of several files, the newest of them sets the
  submission time.
- Project work that lives in a group repository is dated by the earliest
  repository in which it appears (your own repository or the group repository
  your pointer file names), so the group's commit counts for every member.
- Revising work after you receive feedback (project work, or any assignment
  we say may be revised) does not change its submission time: the first
  version turned in counts.
- **Do not rebase, squash, amend, or force-push work you have turned in.**
  Rewriting git history stamps every rewritten commit with the time of the
  rewrite, so work that was on time looks late. Sync with the course template
  with a plain `git pull` (a merge), not `git pull --rebase`. If you have
  already rewritten history, say so on your Gradebook issue and name the
  original commit; we will check it, but the burden is on you to show it.
- Times are the commit timestamps recorded in git, compared against the due
  time in Chicago local time. The "Gradebook" issue in your repository shows
  the submission time and late hours we computed for each assignment. If it
  looks wrong, reply on that issue naming the commit you believe should count;
  we re-check from git history.

## Communication and Response Times

Slack is our primary channel for questions about the course and assignments.

- **Post in the public course channel — it is your best bet for a fast answer.**
  If you are wondering about something, someone else usually is too. We expect
  students to help answer one another's questions: peer answers spread the load
  and resolve common questions quickly, and the course staff monitors the public
  channels and will step in as needed.
- **We aim to respond to questions in the public channel within one business
  day** (within 24 hours, not counting weekends and holidays). We will try to be
  responsive but make no firm guarantee on turnaround.
- **Direct messages carry no response-time expectation.** Reserve DMs for
  personal matters (grades, accommodations, anything sensitive). If you want a
  quick answer to a course or assignment question, post in the public channel
  instead of sending a DM.
- For anything urgent or sensitive, email the instructor directly.

## Reading and Videos

All readings will be posted on the schedule page of this webpage.
Readings may comprise popular press articles, readings from the
textbooks listed above, notes, and published research papers.

## Academic Honesty and Integrity

You are taking this class to learn. My goal is to teach you new concepts---any
attempts to circumvent that deprive you of the process of learning.  To that
end, you are responsible for doing your own work in this class. 

You may talk to the course staff and to other students (past and present)
about any assignments in this class. You can work together in discussing
**how** you approached a particular problem, as long as you acknowledge who
you worked with. 

"Modern" coding indeed involves a lot of copy/paste/adaptation of existing
code blocks, and such adaptation is permissible, within reason. If you find
approaches and solutions on the Internet to various problems in this class,
you are welcome to borrow ideas and approaches (and even copy code snippets,
with acknowledgment and links). **Please acknowledge all collaborators and
sources.** 

The primary activity that is not permitted it copying a solution
verbatim; if you find yourself running code that has been copy/pasted from
anywhere, pause and think. Ask the staff if you have questions about this
policy.

The University of Chicago has formal policies related to academic honesty and
plagiarism. We abide by these standards in this course. Depending on the
severity of the offense, you risk being dismissed altogether from the course.

No collaboration is permitted on quizzes or exams. All work submitted for the
project must properly cite ideas and work that are not those of the students
in the group.

## Use of AI Tools and Large Language Models

I acknowledge and even expect that you will use large language models (LLMs)
and other AI tools for assistance in completing assignments. This is perfectly
acceptable and encouraged. However, you are expected to understand the output
these tools generate.

AI-assisted coding improves efficiency, but only if you understand its outputs.
Just as I would not be able to evaluate an LLM-produced essay in philosophy if
I didn't understand the subject matter, these tools do you no good if you cannot
understand, evaluate, improve, debug, and iterate on their output.

Therefore, you are allowed to use AI tools to help automate anything you are
confident that you understand well enough to implement manually yourself. This
approach best simulates the real world, where you will inevitably need to know
how to use these tools well and to your advantage, but you will ultimately be
responsible for understanding the software and code that you produce.

When using AI tools, please acknowledge their use in your submissions and be
prepared to explain and defend any code or solutions you submit.

## Kindness, Respect, and Free Expression

Topics in this course, particularly those that touch on ethics, policy, the
law, and society,  may touch on topics that challenge your existing thinking,
and certain discussions may make you feel uncomfortable or challenged. 

To this end, we seek to make this class an inclusive environment, one of
mutual respect for others. The University of Chicago is committed to the
principles of free expression, and part of my duty as your instructor is to
help foster that environment. 

To achieve the vibrant intellectual atmosphere we aim for, an environment of
respect for each other is of utmost importance. Every person should conduct
themselves with integrity, compassion, and thoughtfulness so everyone feels
comfortable participating and benefits from a collective learning experience.

Think not only of what you say but *how* you say it.  

Participation and speaking up is critical to the vibrant intellectual
environment we all want to create among ourselves. I may not always be clear
in my own presentation (and I also make plenty of mistakes), but I will not
know that unless you speak up. If you have a question, there's a good chance
half of the class is probably thinking the same thing. Be bold.  

Finally, think about when to step back, so that everyone can have a chance to
speak.  To that end, I typically make a concerted effort to step back from
discussions myself---viewing my role as more of a facilitator---so that you
can feel free to speak. If I announce (or allude to) my opinion on a matter in
front of the class, that may make some of you less eager to share your own
viewpoints, which is also a fail.
