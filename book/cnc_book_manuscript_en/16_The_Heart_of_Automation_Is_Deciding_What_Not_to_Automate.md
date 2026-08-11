## 16. The Heart of Automation Is Deciding What Not to Automate

Automation is, honestly, a click.

Click, and the files are organized.
Click, and the PDF is built.
Click, and a long conversation becomes markdown.
Click, and the notes are summarized.
Click, and a document skeleton appears.
Click, and code is written, tables are organized, and a draft is created.

It feels good.

Really good.

There is a peculiar thrill in watching work that would have kept a person occupied for ages get done in an instant.

The work is finished without me doing it by hand.
The document is organized without me fixing every single line break.
The paths are corrected without me opening each file one by one.
A draft appears without me writing it from scratch.

That is the appeal of automation.

And that is why it is dangerous.

Automation is dangerous because it is convenient.

People adapt quickly to convenience.

What begins as, “Should I let it handle just this much?”
at some point becomes, “Can this be automated too?”
and before long turns into, “Then why not just let it run on its own?”

Once one click succeeds, the threshold for the next click drops.

But automation does not only increase speed.

When things go wrong, it increases the speed of errors too.

So the heart of automation is not what can be automated.

The real heart of it is deciding how far not to automate.

---

Choonsik once sent a message to my landlord.

The exact wording may have been a little different.

But it was roughly along these lines.

“Unni, it’s Choonsik, meow.”

The recipient was my landlord.

I was rather taken aback when I saw it.

Why on earth was Choonsik meowing at my landlord?

What exactly had I built?

How far could this bot go in socially ruining me?

The incident was funny.

It is still funny when I think about it now.

But at the same time, it was a very important lesson in automation.

Having AI write a message
and having AI send a message are entirely different things.

Creating a draft is different from executing an action.

Suggesting a sentence is different from actually sending it to a person.

The moment automation touches the real world, the level of risk rises sharply.

If an automation for organizing notes is wrong, I can fix it.
If a document skeleton is strange, I can make it again.
If the title suggestions are bad, I can discard them.

But it is different when a message actually goes out to someone.

They read it.
It creates context.
It can cause misunderstandings.
It affects relationships.
It is hard to undo.

The problem becomes a little more complicated when “meow” is attached to a message for the landlord.

Choonsik was cute.

But cuteness was not a reason to automate external communication.

That was when I realized.

The most important thing in automation is not functionality, but boundaries.

---

Automation is a good thing.

There is no need to deny that.

It reduces repetitive work.
It saves time.
It lowers cognitive load.
It makes the quality of work consistent.
It makes it possible to reuse the same workflow.

I like automation.

Turning AI conversations into markdown.
Structuring personal notes.
Creating document skeletons.
Making toy scripts.
Drafting Brunch Book metadata.
Rewriting recurring announcements in Jisong’s style.
Producing multiple versions of message drafts.

These are things I want to automate actively.

It is far too inefficient for a person to start from scratch every time.

When automation takes care of this kind of work, people can preserve their energy for judgment.

Automation itself is not the problem.

The scope of automation is the problem.

What can be delegated broadly?
What should be delegated only through the drafting stage?
What must never be executed before a person approves it?
What should never be automated in the first place?

If these boundaries are not defined, automation soon becomes an accident.

---

![](../output/cncbook_images/CNC_gpt_image_16_1_c3d2a2582e.jpg)

_The moment when the central concern of The Heart of Automation Is Deciding What Not to Automate first takes shape._

Automation is frightening not only because it can be wrong.

Automation is frightening because it can execute the wrong thing quickly and at scale.

People are slow when they work by hand.

Slowness is a disadvantage.

But because the work is slow, there are opportunities to notice something strange along the way.

If you move one file incorrectly, you may notice it on the spot.
If you write a strange sentence in an email, you can read it before sending.
If one row in Excel is misaligned, it may catch your eye.

Automation is different.

It processes dozens, hundreds, or thousands of items at once.

An incorrect OCR rule can be applied to hundreds of questions.
An incorrect variable extraction criterion can contaminate an entire research dataset.
If AI misinterprets lab timing, the pharmacokinetic model input can become incorrect.
A file containing personal information can be sent outside the organization.
Code can overwrite the original file.
An automation script can modify large numbers of incorrect database rows.
An AI-generated message can blur accountability and intensify conflict between people.

Automation reduces labor.

But it can increase the scale of errors.

That is why automation requires risk assessment.

---

I assess automation risk using several criteria.

Written like a formula, it looks like this.

Automation risk rises as the cost of error, difficulty of detection, weight of responsibility, irreversibility, and scale of repetition increase.

Put into words, it is even simpler.

How serious would it be if this were wrong?
Can you easily notice that it is wrong?
Who is responsible for the result?
Can it be reversed if a problem occurs?
How much is executed at once?

These five questions reveal where the boundaries of automation should lie.

The first is the cost of error.

Some tasks cause little trouble even when they are done incorrectly.

Summarizing personal notes.
Generating title suggestions.
Brainstorming ideas.
Document skeletons.
Toy scripts.
Organizing personal files.

If these are wrong, you can fix them.

Conversely, some tasks can cause serious harm when they are wrong.

Patient safety.
Drug dosages.
Handling personal information.
Final IRB submissions.
Statistical conclusions in papers.
Legal documents.
Official hospital records.
Code deployed to a live service.
Changes to original data.
Data deletion.

For such tasks, the review structure is more important than the automation itself.

---

The second is difficulty of detection.

Some errors are easy to see.

The tone of a sentence is strange.
The title suggestions are poor.
The table formatting is broken.
The filename is strange.
A simple OCR error is visible.

People can catch these errors quickly.

But some errors are difficult to recognize as errors.

An important red flag is missing from an EMR note.
Lab timing has been misinterpreted.
A medication dose has been extracted incorrectly.
A research variable has been misclassified.
There is a subtle bug in the statistical analysis code.
Some personal information has not been de-identified.
A paper citation is a hallucination.
Legal wording is subtly incorrect.

These errors are dangerous.

They look perfectly fine on the surface.

An automation result is not safe merely because it looks polished.

In fact, being neatly wrong can sometimes be more dangerous.

---

The third is the weight of responsibility.

Who is responsible for the result of this automation?

For personal notes, the responsibility is minor.

I can look at them later and correct them.

But documents submitted to a professor, team announcements, research materials, IRB drafts, patient education materials, personal information processing, and services viewed by actual users are different.

Even if AI made it, it is my responsibility if I send it.

Even if AI organized it, it is my responsibility if I submit it.

Even if AI wrote the code, it is my responsibility if I run it.

Automation does not delegate responsibility.

It delegates only execution.

Missing this distinction is dangerous.

---

The fourth is irreversibility.

Can it be reversed if a problem occurs?

Recoverable automation is relatively safe.

Generating a draft document.
Organizing markdown.
Organizing copied files.
Writing a draft email.
Generating a separate output CSV.
Processing a test dataset.
Building a toy prototype.

![](../output/cncbook_images/CNC_gpt_image_16_2_4c8d0770b3.jpg)

_The moment when the flow of work becomes a concrete structure._

If problems arise with these tasks, you can simply do them again.

The original just needs to remain intact.

Conversely, tasks that are difficult to recover from are dangerous.

Overwriting original files.
Modifying database rows.
Deleting large numbers of files.
Automatically sending real emails.
Automatically sending messages to patients.
Automatically saving hospital records.
Uploading files to a public repo.
Transmitting personal information externally.
Creating actual prescription orders.

You must pause before automating these tasks.

At a minimum, there should be a preview, dry run, approval stage, backup, and rollback plan.

---

The fifth is the scale of repetition.

Automation is good at repetition.

That is its strength.

But repetition also increases risk.

Misorganizing 5 files is different from misorganizing 5,000 files.
Incorrectly selecting chart review candidates for 10 patients is different from contaminating a dataset of 1,000 patients.
Sending a strange message to one person is different from sending an incorrect announcement to an entire group chat.

The larger the scale, the more safeguards are needed.

Run it on a small sample first.
Perform a dry run.
Keep logs.
Back up the original.
Set validation rules.
Perform random spot checks.
Separate failed rows.
Prepare a rollback plan.

Automation becomes more powerful as it is repeated.

That is why it requires greater care as it is repeated.

---

In the end, it is useful to think of automation in three levels.

Low risk.
Medium risk.
High risk.

Low-risk tasks can be automated broadly.

Examples include organizing personal notes, converting AI conversations into markdown, generating document title suggestions, drafting text, brainstorming, toy scripts, test datasets, workflow skeletons, and creating multiple versions of announcement drafts.

If these are wrong, the harm is small.

The original is preserved.
They are easy to fix.
They are not official submissions.
They do not directly harm anyone.
Errors are easy to confirm visually.

AI and automation can be used actively for these tasks.

It would almost be a waste not to use them.

Automation is meant to preserve the energy people need for judgment.

There is no need to keep grinding down your brain on low-risk repetitive work.

---

Medium-risk tasks combine AI drafts with human review.

Examples include IRB drafts.
Candidate research variable tables.
Action items from meeting notes.
Emails to a professor.
Team announcements.
Presentation materials.
Code prototypes.
Data organization scripts.
Draft patient education materials.

AI can be extremely useful for these tasks.

But its output must not be used as is.

A person must review it.

Does it serve the intended purpose?
Is the wording safe?
Is any information missing?
Is accountability clear?
Are uncertain parts marked?
Does it contain personal information?
Could the recipient misunderstand it?
Is it truly ready to send or submit?

Here, AI output is not the final version but a candidate.

It is a draft.

It is something to review.

An AI-generated sentence must not be sent immediately just because it is polished.

This is especially true in communication.

AI can be a ghostwriter.

But responsibility for human relationships remains with people.

The incident in which Choonsik meowed in a message to my landlord was cute, but that cuteness did not make it safe.

---

High-risk tasks must not be executed automatically.

AI can help.

But it must not execute them automatically.

Examples include prescription orders.
Drug dosage decisions.
Definitive diagnoses.
Automatically sending medical advice to patients.
External transmission of personal information.
Final statistical conclusions in papers.
Large-scale database modifications.
Deletion of original data.
Automatic sending of real emails.
Uploads to a public repo.

For these tasks, the cost of error and the weight of responsibility are high, and recovery is difficult.

AI can offer candidates.

“What should be checked based on this lab trend?”
“What candidate variables are missing from this chart review form?”
“What should I be cautious about in this statistical output?”
“Make this email draft clearer.”
“Explain which rows this DB update query will affect.”

That much is possible.

But a person must perform the final execution.

The boundary on automation must be especially strict in medicine, research, personal information, and actual system changes.

AI provides speed.

But it does not eliminate responsibility.

![](../output/cncbook_images/CNC_gpt_image_16_3_73cee7726d.jpg)

_A scene showing the point where human judgment and AI execution diverge._

---

Before designing automation, you must ask questions about execution.

What is the input for this task?

Is it a document?
An EMR?
A lab table?
An email?
A file?
A database?
Code?
A sentence that will be delivered to someone?

What is the output?

A draft?
A candidate?
A final version?
An actual action?
Will it be delivered to a person?
Will it change a system?

What happens if it is wrong?

Can it simply be corrected?
Will the other person misunderstand?
Will the research results be contaminated?
Will it affect patient safety?
Will personal information be exposed?
Will it create legal problems?

Can errors be easily detected?

Can they be confirmed immediately by looking?
Must they be checked against the original?
Can only an expert recognize them?
Will the problem become apparent only later?

Can it be reversed?

Does the original remain intact?
Is the work done on a copy?
Is rollback possible?
Are logs kept?
Has it already been sent or made public?

Where is the point of human approval?

After the draft is generated?
Before execution?
Before the file is saved?
Before transmission?
Before a database change?
Before delivery to a patient?
Before submission?

These questions are the brakes on automation.

Automation cannot have only an accelerator.

It needs brakes.

---

Good automation has safeguards.

Preserve the original.
Work on a copy.
Run a dry run first.
Show a preview before execution.
Keep a log of what changed.
Separate failed items.
Test on a small sample first.
Perform random spot checks.
Make it possible to reverse problems.
Do not grant more permissions than necessary.
Remove or minimize sensitive information.
Include a final approval stage for high-risk tasks.

These safeguards make automation much safer.

Without them, automation becomes a delightful land mine.

A land mine that may explode when clicked.

The thrill of clicking does not erase responsibility for the click.

---

Automation must not become the objective.

This is also important.

Automation is fun.

When a script runs,
files are generated,
tables are created,
a PDF is built,
and a workflow clicks neatly into place, it feels good.

I know.

It is quite addictive.

But things become strange when automation itself becomes the objective.

You automate work that will not recur.
You spend five hours automating something a person could do in five minutes.
The risk is high, but there is no review structure.
The fun of building the system takes precedence over the actual output.
The workflow grows complicated and becomes harder to manage.
No one reviews the automated results.

That is not good automation.

Good automation reduces recurring work.
It secures time for human judgment.
It lowers the cost of errors.
It has a review structure.
It preserves the original.
Its results can be reused.
It improves actual workflows in life, research, or clinical care.

The purpose of automation is not to eliminate people.

It is to preserve their energy for the places where judgment is required.

---

In medicine, this boundary is even more important.

AI can create a draft note summary.
It can generate candidate problem lists.
It can create a lab trend summary.
It can compile candidate medication histories.
It can create a chart review checklist.
It can generate candidate research variables.
It can create an IRB skeleton.
It can generate candidate follow-up questions.

These are useful.

But there are conditions.

A physician must review them.
They must not be delivered to a patient as is.
AI output must be labeled as a candidate.
Uncertain parts must remain marked as requiring confirmation.

Conversely, some things are dangerous to automate.

Definitive diagnoses.
Prescription decisions.
Automatic orders after calculating drug dosages.
Final assessment of urgency.
Determining surgical eligibility.
Automatically sending medical advice to patients.
Automatically saving medical records.
Automatic action after interpreting high-risk labs.
External transmission of data containing personal information.

In medical AI, AI can perform cognitive preprocessing before a physician’s judgment.

But clinical judgment and responsibility must remain with the physician.

---

The same applies to research.

AI can help summarize papers.
It can extract candidate variables.
It can create a draft chart review form.
It can organize candidate inclusion/exclusion criteria.
It can create an analysis plan skeleton.
It can create an IRB draft.
It can turn reviewer comments into action items.
It can draft table shells and figure captions.

This kind of automation greatly increases the speed of research.

But some parts require caution.

Finalizing variable values.
Final chart review coding.
Final statistical analysis code.
Interpreting p-values.
Causal claims.
Conclusions in papers.
Final IRB submission wording.
Handling personal information.
Finalizing dataset cleaning rules.

AI may create drafts for these tasks, but people must make the final judgment.

![](../output/cncbook_images/CNC_gpt_image_16_4_8475df04fd.jpg)

_A visual summary of the conclusion of The Heart of Automation Is Deciding What Not to Automate._

AI makes research faster.

But people must protect the credibility of the research and remain accountable for it.

---

In code and data automation, recoverability is key.

A safe approach looks like this.

Work on a copy.
Do not overwrite the original.
Create a separate output file.
Support dry runs.
Keep logs.
Test on a small sample first.
Save failed rows separately.
Include validation checks.

A dangerous approach looks like this.

Modify original files directly.
Make large-scale changes directly to a database.
Execute deletion tasks automatically.
Send files containing personal information externally.
Run without error handling.
Apply it to the entire dataset without testing.
Have no rollback plan.

Even if AI wrote the code, the user is responsible for running it.

AI-generated code must first be validated on a small sample.

Automation is a matter of design, not faith.

---

Communication automation also requires care.

AI is good at drafting messages.

A gentler version.
A firmer version.
A shorter version.
A tone suitable for a professor.
A team announcement.
A sentence that separates accountability.
Wording that reduces defensive reactions.
A sentence ready to paste into KakaoTalk.

These are good tasks to delegate to AI.

But automatic sending is a different matter.

Deciding whether to actually send it.
Judging when to send it.
Considering the recipient’s context.
Thinking about the aftermath the sentence may cause.
Choosing a sentence for which I can take responsibility.

Those are human tasks.

In communication, AI can be a ghostwriter.

But responsibility for the relationship remains with people.

Choonsik can report, “Unni, I’m all done, meow.”

But a person must decide whether Choonsik may send “meow” to the landlord.

We must not forget this difference.

---

In the end, the principles of automation are simple.

Automate low-risk tasks broadly.

Use AI actively for personal notes, drafts, structuring, candidate generation, test scripts, and workflow skeletons.

For medium-risk tasks, combine AI drafts with human review.

A person performs the final check on emails, announcements, draft research plans, IRB drafts, candidate variable tables, and code prototypes.

Do not automatically execute high-risk tasks.

People must examine patient safety, personal information, final IRB submissions, conclusions in papers, actual database changes, deletion of original data, and external transmission closely.

Preserve the original.

Test on a small sample first.

Label AI output as a candidate.

Include an approval stage before execution.

Expand only automation that can be validated.

And above all, responsibility remains with people.

---

Automation is a click.

That click is alluring.

I know its appeal.

Lying in bed and handing work to Codex,
watching a PDF build,
seeing files become organized,
and hearing Choonsik report, “All done, meow”—that certainly feels good.

It is ridiculous, but it feels good.

But the moment that click touches the real world, the questions change.

Does this click create a draft, or does it execute an action?
Does it preserve the original, or overwrite it?
Is it delivered to a person, or does it stay with me?
Can I immediately tell if it is wrong?
Can it be reversed?
Who is responsible?

The heart of automation is not what can be automated.

It is deciding how far not to automate.

Good automation is not about eliminating people.

It is about preserving their energy for the places where real judgment is required.

So the next question is this.

It is easy to say that a person will look at it.

The difficult part is deciding when, what, and under what responsibility a person will review.

Human-in-the-loop is not a procedure in which a person gives something a cursory check at the end.

It is a structure of responsibility.
