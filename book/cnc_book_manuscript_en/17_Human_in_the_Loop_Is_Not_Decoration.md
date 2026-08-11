## 17. Human-in-the-loop Is Not Decoration

Can't a person just review it?

I hear this often when talking about using AI.

Even if AI creates the draft,
AI summarizes,
AI extracts the variables,
AI fixes the code,
AI organizes the EMR note,
and AI writes the message,

can't a person just review it at the end?

On the surface, that is true.

I say the same thing.

You should not trust AI output as is.
A person must review it.
A person must make the final judgment.
Responsibility remains with the person.

All of these statements are correct.

But the problem is what comes next.

What exactly does it mean for a person to review something?

Who reviews it?
When do they review it?
What do they review?
What criteria do they use?
Where do they check the source?
Where is the approval point before execution?
Who is responsible when an error occurs?
How is that error reflected in the next workflow?

If you cannot answer these questions, saying “a person can review it” is not a safeguard.

It is just decoration.

It is more like putting up a person-shaped sign at the end of the workflow.

That is not what Human-in-the-loop means.

Human-in-the-loop is not a procedure in which a person gives something a cursory look at the end.

It is a structure of accountability.

---

In the previous chapter, I said that the heart of automation is deciding what not to automate.

Automation is click.

Click, and the files are organized.
Click, and the PDF is built.
Click, and the document is created.
Click, and the code is fixed.
Click, and a message draft appears.

That click is convenient.

But the moment that click touches the real world, the questions change.

Is it a draft or an execution?
Is it a candidate or the final version?
Does it remain with me, or is it delivered to someone else?
Does it preserve the original, or overwrite it?
Can it be reversed if it is wrong?
Who is responsible for the result?

These questions must be answered.

And the way we answer these questions is human-in-the-loop.

Putting a person at the end of a workflow
is different from designing the workflow so that a person can intervene responsibly.

---

Think about the incident when Choonsik sent a message to the landlord.

It was cute.

It was very cute.

And it was very dangerous.

It is fine for AI to draft a message.

“Politely organize a message to send to the landlord about this situation.”
“Shorten it without making it excessively friendly.”
“Rewrite it so that responsibility is not left ambiguous.”
“Turn it into a short KakaoTalk version.”

Up to this point, it is good.

AI can be a ghostwriter.

But the story changes the moment AI actually sends it to the landlord.

The message goes out into the external world.
The other person reads it.
A relationship comes into play.
Misunderstandings can arise.
There can be repercussions.
It is difficult to undo.

The human-in-the-loop needed here is not “check it once later.”

It is approval before execution.

AI creates the draft.
A person reads it.
A person judges the context.
A person chooses the wording.
A person decides whether to send it.
A person presses the send button.

This structure must be in place.

Just because Choonsik is cute does not mean Choonsik should speak directly to the landlord.

Cuteness is not authorization.

---

The same applies to email.

It is useful for AI to draft an email to a professor.

It can refine the greeting,
put the purpose of the email first,
shorten the background,
make the request clear,
and add a note of thanks.

AI creates good drafts.

But a person sends them.

That is because email is not merely a matter of sentences.

Is it okay to send this now?
Will this wording seem too pressuring to the professor?
Is this a request I can follow through on?
Am I describing the research direction too definitively?
Have I properly marked the uncertain parts?
Do the attachment and the content match?
Would it be okay for this email to remain on record later?

AI cannot make these judgments on a person's behalf.

![](../output/cncbook_images/CNC_gpt_image_17_Pasted_Image_1_80d7d44599.jpg)

_The scene where the central concern of Human-in-the-loop Is Not Decoration first takes shape._

AI can make sentences polished.

But the context of the relationship and the responsibility remain with the person.

So human-in-the-loop in an email workflow should work like this.

AI creates the draft.
A person checks the purpose and tone.
A person verifies the facts.
A person removes sentences they cannot take responsibility for.
A person makes the final decision on whether to send it.

Human review is not a single button.

It is a bundle of criteria, evidence, approval, and responsibility.

---

The same applies to file organization and code automation.

Codex fixes the code.

It opens files,
modifies functions,
creates tests,
updates the README,
runs the build,
and reports the results.

Good.

This is genuinely good.

It reduces the work that people once had to do themselves.

But here too, there must be a point where a person reviews the work.

Which files did it touch?
Did it overwrite the originals?
Were any files deleted?
Did it touch any files containing personal information?
Did the tests pass?
Did the actual behavior change?
Is rollback possible?
Is it okay to commit this change?

It is not simply, “Codex did it, so it is probably fine.”

A patch created by AI is a candidate.

A person must check whether that patch serves the intended purpose, whether it has any dangerous side effects, and whether it is safe to execute.

Good human-in-the-loop here has the following structure.

Set the goal before beginning the task.
Define the scope of permissible changes.
Specify the files that must not be touched.
Show the diff changed by AI.
Run the tests.
A person reviews the result.
After a person approves it, merge or execute it.

Without this process, saying “a person reviewed it” is hollow.

If what the person must review has not been defined, review easily becomes an empty ritual.

---

The first thing to distinguish in Human-in-the-loop is the status of the output.

Is this result a candidate, or is it final?

Is the problem list created by AI a candidate, or the final problem list?
Are the variable values extracted by AI candidates, or the final values to enter the dataset?
Is the email written by AI a draft, or a final version ready to send?
Is the code created by AI a patch candidate, or code ready to deploy immediately?
Is the paper conclusion summarized by AI a reference, or a claim to include in the manuscript?

These must be distinguished.

In low-risk tasks, there are cases where AI output can be used almost as if it were final.

Organizing personal notes.
Title candidates.
Brainstorming.
Document skeleton.
toy script.
Organizing markdown for personal use.

Even if something is wrong, the harm is small, and it can be fixed.

But things are different from medium risk onward.

Emails, announcements, research proposal drafts, IRB drafts, candidate variable tables, code prototypes, and patient education material drafts must be reviewed by a person.

High-risk tasks require even greater rigor.

In medicine, research, personal information, paper conclusions, database changes, deletion of original data, and external transmission, AI output must not be treated as final.

Distinguishing candidates from final versions.

This is the first condition of human-in-the-loop.

---

The second condition is evidence.

A value extracted by AI must be accompanied by “where this value came from.”

In technical terms, this is evidence traceability.

This is especially important in medicine and research.

AI says:

“The last injection to lab interval appears to be 3 days.”

Good.

Then we must ask:

Where did those 3 days come from?

Was it from a prescription record?
An outpatient note?
A patient questionnaire?
Was it calculated from the lab date and injection date?
Did AI infer it?
Is it a definite value, or one that needs confirmation?

AI says:

“This patient appears to have received a weekly estradiol valerate intramuscular injection.”

Good.

Then we must check:

Is that what the source text says?
The prescription says q1wk, but was it actually administered q1wk?
Was there a dose change in the interim?
Can the last administration date be confirmed?
Can it be connected to the lab timing?

If a value extracted by AI is to enter a research dataset, the value alone is not enough.

Its source must be available.

![](../output/cncbook_images/CNC_gpt_image_17_Pasted_Image_2_0eaabdeeff.jpg)

_The moment the flow of work changes into a concrete structure._

Location in the source.
evidence text.
confidence.
Whether confirmation is needed.

These details must be attached so that a person can review it.

AI output without evidence is difficult to review.

Output that cannot be reviewed cannot be taken responsibility for.

---

The third condition is a point for checking the source.

The need to read every source from beginning to end can be reduced.

But for important values, we must return to the source.

Numbers.
Dates.
dose.
lab value.
medication name.
route.
frequency.
IRB wording.
Numerical results from papers.
Legal language.
A specific sentence in a patient record.

For these, an AI summary alone must not be trusted.

No matter how smoothly AI organizes them, values used in final decisions must be checked against the source.

Consider the EstroFrame-HRT study, for example.

AI can extract candidate variables from GAHT records.

formulation.
route.
dose.
interval.
last dose date.
lab date.
estradiol value.
time since last dose.
antiandrogen use.

This process is extremely useful.

It converts unstructured information in the EMR into candidate structured variables.

But these values must not immediately become the final dataset.

In particular, values such as estradiol value, lab date, last injection date, dose, route, and interval must be checked against the source.

Values extracted by AI are candidate values for a chart reviewer to verify.

The values entered into the final dataset must be confirmed by a person.

This is human-in-the-loop in research.

---

The fourth condition is approval before execution.

Before AI executes something, there must be a point where a person stops and checks it.

Before sending an email.
Before batch-renaming files.
Before saving over the original file.
Before a database update.
Before uploading to a public repo.
Before sending a message to a patient.
Before final IRB submission.
Before deploying code.

Without this point, human-in-the-loop does not work.

Even if a person reviews it at the end, it is too late if the action has already been completed.

A sent email is difficult to recall.
A deleted file may be impossible to recover.
A mistakenly uploaded public repo may already have exposed the information.
Incorrect information delivered to a patient can create anxiety.
An incorrect database update can contaminate the entire workflow.

A person should not be someone who makes excuses after execution, but someone who approves before execution.

---

The fifth condition is ownership and rollback.

Who is responsible when an error occurs?

This question must exist within the workflow.

AI summarized something incorrectly.
Codex modified the wrong file.
An automation script processed a row incorrectly.
An LLM missed an important red flag in an EMR note.
The variable extraction criteria were wrong, contaminating the dataset.
Ambiguous wording in an announcement caused a team member to misunderstand.

In these situations, saying “AI did it” is not a structure of accountability.

Who reviewed it?
What criteria were used to approve it?
Where should the source have been checked?
What validation rule should be added next time?
How should the workflow be revised?

These questions are necessary.

Human-in-the-loop is not a structure for blaming people.

It is a structure that enables the workflow to learn when an error occurs.

When a failure occurs, rather than blaming the person, fix the review point, change the prompt, add a checklist, reduce the automation's permissions, and establish criteria for checking the source.

That is the loop.

It does not end after a person reviews something once; the error must update the workflow.

---

This structure becomes even more important in medical AI.

There are many things AI can do in medical AI.

It can summarize a long note.
It can create a candidate problem list.
It can organize lab trends.
It can turn a medication history into a timeline.
It can create a draft of patient education materials.
It can create a chart review checklist.
It can extract candidate research variables.
It can create an IRB skeleton.

All of this work has value.

The medical setting contains a great deal of unstructured information, and physicians are already reading far too many raw layers.

AI can serve as a cognitive preprocessing layer here.

There is Raw EMR data.
AI reads and structures it first.
It creates a structured summary or candidate list.
A physician reviews it.
A physician makes the final judgment.
A physician provides accountable care.

This structure is safe.

But going just one step further becomes dangerous.

Having AI create a candidate problem list is different from confirming a diagnosis.
Having AI summarize a lab trend is different from deciding the direction of treatment.
Having AI organize a medication history is different from issuing a prescription order.
Having AI draft a patient explanation is different from automatically sending medical advice to a patient.

![](../output/cncbook_images/CNC_gpt_image_17_Pasted_Image_3_c261beebbb.jpg)

_The scene showing the point where human judgment and AI execution diverge._

In medicine, human-in-the-loop does not mean “a physician can review it at the end.”

It must be stated which output is a candidate.
It must be defined which values require checking against the source.
AI must be prevented from making certain judgments.
The person with final responsibility must be clear.
The workflow must be revised when an error is found.
Evidence for AI output must be retained.

In medical AI, the person is not decoration.

They are the last line of defense for patient safety.

---

The same applies to research.

AI can extract candidate variables during chart review.

This is extremely powerful.

Chart review is a major bottleneck in retrospective research.

EMR notes, lab tables, medication histories, procedure records, patient messages, and discharge summaries are scattered, and researchers must find the variables they need within them.

AI can first produce candidates.

What does this patient's estrogen formulation appear to be?
What is the route?
What is the dose?
What is the dosing interval?
Can the last dose date be confirmed?
When is the lab date?
What is the estradiol value?
Is there antiandrogen use?
Which values are uncertain?

Up to this point, AI can help.

But the final coding must be done by a person.

A person must confirm that the values extracted by AI match the actual source.
Uncertain values must be treated as missing or requiring confirmation.
Values that do not fit the variable definition must be excluded.
If the extraction criteria drift, the entire dataset can be contaminated.

The same applies to IRB.

AI can create an IRB draft.

Research purpose.
Participants.
Variables collected.
Protection of personal information.
Rationale for waiver of consent.
Data retention method.

But a person is responsible for the final wording submitted.

Even if a sentence written by AI sounds plausible, a person must check whether it matches the actual scope of the research, whether personal information is sufficiently protected, whether the rationale for waiver of consent is valid, and whether its contents are something the professor and institution can take responsibility for.

AI makes research faster.

But people must protect the reliability and accountability of research.

---

Then what should good human-in-the-loop include?

First, the intervention points must be explicit.

You must define when a person reviews the work.

Is it after draft generation,
after source extraction,
before execution,
before transmission,
before finalizing the dataset,
or before submission?

Second, the status of AI output must be defined.

It must be distinguished as a candidate, a draft, or a final version.

Third, high-risk values must be checked against the source.

Numbers, dates, dose, lab value, medication, personal information, IRB wording, and numerical results from papers must be traced back to the source.

Fourth, evidence must be retained.

A value extracted by AI must be accompanied by “where this value came from.”

Fifth, there must be an approval step before execution.

Before file changes, email transmission, database modifications, external uploads, delivery to patients, or official submissions, a person must stop and check.

Sixth, there must be review criteria.

Rather than simply saying “please review this,” there must be a checklist of what to verify.

Seventh, the workflow must be revised when an error occurs.

Fix the prompt,
add review points,
reduce permissions,
add criteria for checking the source,
and record the failed case in lessons.md.

This is the loop.

Rather than having a person sign once, the workflow must keep learning.

---

There are also moments when Human-in-the-loop becomes decoration.

A person is given only a final confirmation button.
But they are not told what they need to check.

There is no evidence for the AI output.
But the person bears responsibility.

The person finds out only after the email has already been sent.

The person checks only after the file has already been overwritten.

Only after the dataset has already been created do they discover that the extraction criteria were wrong.

Only after something has already been uploaded to a public repo do they see the personal information.

This is not human-in-the-loop.

It is human-after-the-accident.

A person is not an excuse mechanism that appears after an accident.

They must actually be able to stop the workflow.

When a person intervenes, they must be able to change the result.

![](../output/cncbook_images/CNC_gpt_image_17_Pasted_Image_f25cd77ae4.jpg)

_A scene that summarizes the conclusion of Human-in-the-loop Is Not Decoration as an image._

If the intervention point comes too late, the person becomes an entity with responsibility but no authority.

That is not a good structure.

---

The AI workflow I want is not a structure that keeps a person tied to every task at every moment.

That would defeat the purpose of using AI.

Delegate to AI the work AI can do.

Summarization.
Classification.
Drafting.
Format conversion.
Candidate generation.
Repetitive organization.
File processing.
log interpretation.
Document skeleton.
Candidate variable extraction.

Actively delegate these tasks.

But clearly preserve the points where a person must review the work.

Before it goes outside.
Before the original is changed.
Before a high-risk value is finalized.
Before it connects to patient safety.
Before personal information is moved.
Before a research conclusion is written.
Before a message that affects a relationship is sent.

People are moving away from being the ones who personally read every line.

But people are not disappearing.

People must be present at more important points.

Points that require judgment.
Points where responsibility attaches.
Points where exceptions must be detected.
Points where one must return to the source.
Points where one must stop.

Human-in-the-loop is not a phrase for inserting a person into a workflow.

It is the work of designing points where a person can stop it responsibly.

---

This is especially important for medical AI builders.

A medical AI builder is not a model worshiper.

They are not someone who believes that attaching a good model will automatically improve medicine.

A medical AI builder is a workflow designer.

They see what information exists in the raw layer.
They see what information must be brought up to the semantic layer.
They see which output must remain a candidate.
They see which values need to be checked against the source.
They see which judgments must remain with physicians.
They see where to place approval steps.
They see how to protect personal information and patient safety.

From this perspective, ideas like EstroFrame and CleanEMR are not merely apps.

They bring the medical raw layer up to the semantic layer,
put it into a form that helps physicians and researchers make judgments,
and preserve a person at dangerous decision points.

You can keep the big dream.

But you have to win with small workflows first.

Turn a GAHT record into candidate structured variables.
Turn a lab table into a trend summary.
Turn a note into a candidate problem list.
Turn chart review into a candidate variable table.

And have a person review those candidates.

This structure must be preserved.

AI does not replace physicians; it organizes the information they need before they make judgments.

AI does not replace researchers; it creates candidates for them to review.

AI does not take on responsibility; it creates a structure in which people can be responsible.

That is the work of a medical AI builder.

---

In the end, human-in-the-loop may look like a technical term, but it is really a very practical question.

Where will I stop?

Where will I return to the source?

Where will I approve?

Where will I mark something as “still a candidate”?

Where will I say, “I cannot take responsibility for this”?

Where will I fix the workflow?

If these questions cannot be answered, an AI workflow may become faster, but it will not become safer.

Putting a person at the end of a workflow is different from designing the workflow so that a person can intervene responsibly.

Human review is not a single button.

It is a bundle of criteria, evidence, approval, and responsibility.

A good workflow knows where a person should stop, where they should return to the source, and where they should approve.

And good human-in-the-loop requires not only criteria, but also intuition.

The intuition that something is strange.

The intuition that something is too polished, yet strange.

The intuition that an answer is typical but does not fit my situation.

AI is good at producing the average.

But some people detect signals outside the average more quickly.

In the next chapter, I want to talk about that intuition—in other words, how neurodivergent thinking can become a kind of antenna in the age of AI.
