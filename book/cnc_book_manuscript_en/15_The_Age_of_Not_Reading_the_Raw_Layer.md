## 15. The Age of Not Reading the Raw Layer

An error occurred.

Red text poured into the terminal.

Traceback.
File path.
Line number.
Function name.
TypeError.
A message saying that something tried to read undefined somewhere.
A chain of calls running from top to bottom.

In the past, I would have read it from the beginning.

I would see which file it started in,
follow which function called which,
check the line where it failed,
open the code file myself,
and try to remember what I had changed recently.

Of course, I still do that when necessary.

But these days, my first response is a little different.

First, I give the traceback to AI.

“Explain what this error means, the possible causes, and which files I should check first.”

The AI turns the mass of red text into something a person can read.

Error type.
Possible direct causes.
Relevant files.
Relevant functions.
What to check first.
Possible fixes.
Additional information needed.
Items to test.

Only then do I look.

Instead of reading the raw log from beginning to end, I first look at the result that AI has raised into units of meaning.

Then I judge it.

Whether the possible cause makes sense.
Whether it matches the actual code structure.
Whether the AI pointed to the wrong file.
Whether the proposed change is dangerous.
What I need to open and inspect myself.

The difference may look small, but it is substantial.

I am no longer the person who reads every raw layer from beginning to end.

When AI extracts the first layer of meaning from the raw layer, I become the person who evaluates that meaning.

---

In the previous chapter, I called the LLM a universal adapter.

An LLM moves among human language, code, logs, documents, APIs, EMR notes, and research ideas, changing formats and carrying meaning across.

That raises the next question.

If an LLM begins to read the raw layer,
summarize it,
classify it,
and turn it into other formats,

what must people now read themselves?

This question is more important than it may seem.

It does not mean that because AI provides a summary, we no longer need to see the original.

That is dangerous.

But the opposite claim—that responsible work requires a person to read every piece of source material from beginning to end—is becoming increasingly unrealistic too.

There is simply too much information now.

Logs are long,
tracebacks are messy,
paper PDFs pile up,
EMR notes are lengthy,
CSV and JSON are hard on the eyes,
and AI-generated code grows much faster than code I type myself.

It is difficult to keep pace if a person must read every raw layer to the end.

So the center of reading shifts.

The person moves from raw reader to meaning evaluator.

---

Here, the raw layer means the unprocessed layer of information.

Information that is too long, messy, or machine-oriented for a person to judge immediately.

Examples include:

Logs.
Tracebacks.
JSON.
CSV.
API responses.
Configuration files.
Source code.
Git diffs.
Database dumps.
Paper PDFs.
Supplementary material.
EMR notes.
Lab tables.
Medication histories.
Meeting transcripts.
OCR text.
Long AI conversations.

These things matter.

I do not call them the raw layer because they are unimportant.

![](../output/cncbook_images/CNC_gpt_image_15_Pasted_Image_1_68b54631ee.jpg)

_The moment when the central concern of The Age of Not Reading the Raw Layer first begins to take shape._

Quite the opposite: they are extremely important.

The problem is that this information does not arrive in a form that works well for people.

A log contains the cause, but it is long.
A traceback offers clues, but is tiring at first glance.
A paper PDF contains evidence, but is difficult to read from beginning to end every time.
An EMR note contains the patient’s context, but is too long and unstructured.
CSV and JSON contain data, but are rough to read by eye.
A Git diff contains the changes, but without context its meaning can be hard to grasp.

In the past, people had to read this raw layer themselves and extract meaning.

Developers followed tracebacks.
Researchers extracted endpoints and variables directly from paper PDFs.
Physicians skimmed EMR notes and organized the problems to review that day.
Teaching assistants read OCR text and matched questions to answer choices again.
Writers found the key sentences in long conversations themselves.

Much of this work, however, is less a matter of advanced judgment itself than of extracting the meaning required before judgment can begin.

Finding key sentences in long texts.
Recognizing repeated patterns.
Aligning differently formatted information in a common structure.
Removing irrelevant parts.
Turning information into tables.
Summarizing.
Listing possible causes.
Extracting candidate variables.
Organizing what to check next.

This work overlaps with what LLMs do well.

---

AI turns the raw layer into a semantic layer.

The raw layer is rough information.

The semantic layer consists of units of meaning a person can judge.

If a traceback is the raw layer, the semantic layer looks like this:

The file where the error occurred.
The function where the error occurred.
Possible direct causes.
Relevant input values.
What to check first.
Possible fixes.
How to reproduce it.
Items to test.

If a paper PDF is the raw layer, the semantic layer looks like this:

Research question.
Participant criteria.
Primary endpoint.
Secondary endpoint.
Key variables.
Statistical methods.
Limitations.
Points relevant to my study.
Figures that need verification in the original.

If code is the raw layer, the semantic layer looks like this:

The code’s purpose.
Inputs and outputs.
Files it reads.
Files it writes.
Whether it calls external APIs.
Side effects.
Failure modes.
How to test it.
Whether it can be rolled back.

If an EMR note is the raw layer, the semantic layer looks like this:

Candidate active problems.
Recent lab changes.
History of medication changes.
Problems requiring follow-up.
Missing tests.
Information that needs to be explained to the patient.
Items that can be extracted as research variables.

AI’s job is not to turn raw data directly into a final decision.

The good work AI should do is raise the raw layer into a semantic layer that a person can judge.

The judgment that follows belongs to the person.

---

This change is especially clear in code.

As AI begins to write code, one question comes up often.

Do I need to understand every line of code AI writes?

In the past, this was easy to answer.

Of course you do.

It is my code.
It is my project.
I am responsible for it.

That remains true.

It is particularly true for important code.

Code related to patient safety.
Code that handles personal information.
Code connected to hospital systems.
Final statistical-analysis code for research.
Code that modifies a database.
Code deployed to a production service.
Code that deletes or overwrites files.

Such code demands close inspection.

But in the age of AI, the standard that a person must understand every line of every program from beginning to end before using it is becoming increasingly unrealistic.

AI creates a small script.
It organizes filenames.
It extracts Markdown metadata.
It checks image paths.
It transforms CSV.
It creates test data.
It standardizes repetitive formatting.

If I must completely dissect even these low-risk, repetitive tasks as though I had written every line myself, much of the value of using AI disappears.

Line-by-line understanding is not the only thing that matters.

Understanding units of behavior becomes important.

What is this code trying to do?
What is its input?
What is its output?
Which files does it read?
Which files does it write?
Does it overwrite the originals?
Does it call an external API?
Does it handle personal or sensitive information?
What happens if it fails?
What happens when it receives invalid input?
Can it be tested on a small sample first?
Can it be rolled back if something goes wrong?

These are what we need to examine.

![](../output/cncbook_images/CNC_gpt_image_15_Pasted_Image_2_02ab95045c.jpg)

_The moment when the flow of the work becomes a concrete structure._

Understanding the code’s behavior and risks becomes more important than mechanically reading every line.

---

That does not mean we can trust AI-generated code.

Quite the opposite.

AI-generated code must be verified.

What changes is the method of verification.

The bad approach looks like this.

AI wrote it, so you simply run it.
If it produces no error, you assume it is correct.
You glance at the output file and move on.
You apply it directly to important data.
You let it overwrite the original files.
You do not check its side effects.

This is dangerous.

The good approach is different.

Run it on a small sample first.
Check whether inputs and outputs match expectations.
Prevent it from overwriting the original files.
Run a dry run first.
Make it keep logs.
Make it save failed rows separately.
Ensure rollback is possible through Git or a backup.
Spot-check important results.
Execute dangerous operations only after human approval.

Understanding code in the age of AI is not about whether “I wrote every line by hand.”

It is closer to whether “I understood and verified this code’s behavior and risks.”

This is not giving up on reading.

It is changing the focus of reading.

---

The same is true of papers.

In the past, when I opened a paper PDF, I read from the beginning.

Abstract.
Introduction.
Methods.
Results.
Discussion.

Of course, important papers still need to be read this way.

But we cannot read every paper like that.

Especially when exploring a research idea, we need the structure first.

What is the paper’s research question?
Who are the participants?
What is the primary endpoint?
What variables were measured?
What analysis methods were used?
Which parts connect to my study?
What are its limitations?
Which figures and sentences must be checked in the original?

AI can first extract this semantic layer from a paper PDF.

Then, before reading every sentence from the beginning, the person sees the paper’s structure.

Is this paper relevant to my question?
Is it worth reading more deeply?
Do I need to check the methods?
Do I need to inspect the result figures in the original?
Is this a claim I can cite?
What caveat might the AI have missed?

Reading papers this way changes the process.

It does not mean failing to read the original.

It means narrowing the path into the original.

AI is not an entity that believes the paper for you.

It is closer to an entity that first tells you where to read.

---

This perspective also matters in EMRs.

An EMR is a representative raw layer.

Outpatient notes.
Inpatient notes.
Operative records.
Nursing records.
Lab results.
Imaging reports.
Medication orders.
Diagnosis codes.
Consultation notes.
Discharge summaries.
Patient messages.

This information is necessary to understand a patient.

But reading all of it from beginning to end every time is difficult.

AI can help turn an EMR into a semantic layer.

Candidate active problems to review in today’s appointment.
Recently worsening labs.
History of medication changes.
Problems requiring follow-up.
Missing tests.
Symptoms the patient has reported repeatedly.
Questions to review before the appointment.
Key points to explain to the patient.
Candidate research variables.

That is the idea.

![](../output/cncbook_images/CNC_gpt_image_15_Pasted_Image_3_80f0aad68f.jpg)

_The moment that shows where human judgment and AI execution divide._

But the boundary is important here.

An EMR summary is not a clinical judgment.

Candidate active problems extracted by AI are not confirmed diagnoses.
An AI-organized lab trend does not automatically determine its clinical significance.
An AI-organized history of medication changes cannot replace prescribing judgment.

The physician must be able to return to the original.

In particular, medication doses, lab values, dates, perioperative management, assessments of urgency, and anything related to patient safety must be verified.

AI can reduce the burden of reading an EMR.

But it cannot assume responsibility for patient safety.

Reading less of the raw layer in medicine does not mean discarding the original.

It means choosing more strategically what to see first and what must be verified.

---

Research is exactly the same.

Research contains many raw layers.

Paper PDFs.
Supplementary material.
Chart-review notes.
Lab tables.
Prescription histories.
Variable dictionaries.
IRB documents.
Protocol drafts.
Statistical output.
Reviewer comments.
Meeting memos.

In the past, researchers had to read and organize these themselves.

Now AI can help with much of it.

It extracts a research question from a paper.
It organizes the structure of the methods.
It separates endpoints and variables.
It turns inclusion and exclusion criteria into a table.
It marks the parts that connect to my study.
It drafts a variable table.
It drafts an analysis plan.
It turns reviewer comments into action items.
It extracts candidate structured variables from chart-review notes.
It explains statistical output in human-readable language.

But in research too, final judgment belongs to the person.

Variables extracted by AI must be checked to see whether they can actually be obtained from the EMR.
AI summaries of papers must be checked against the original.
Endpoints proposed by AI must be reviewed for alignment with the research question and clinical meaning.
Conclusions written by AI must be checked against what the data actually support.

AI does not replace the researcher’s eyes.

It narrows where the researcher needs to look.

---

So when must a person read the raw layer directly?

The first case is when the cost of error is high.

Patient safety.
Medication doses.
Assessments of urgency.
Perioperative management.
Handling personal information.
Final IRB submissions.
Final statistical results in a paper.
Legal documents.
Official hospital records.

In these cases, no decision should be based on an AI summary alone.

The second case is when the original itself is the evidence.

Figures from papers.
Lab values.
Medication doses.
Dates.
Quotations.
IRB language.
Specific wording in a patient record.
Legal language.

For these, the original must be checked, not the sentence summarized by AI.

The third case is work that affects a real system.

Deleting files.
Changing a database.
Calling an external API.
Deploying.
Processing data that contains personal information.
Overwriting original files.

Code that does these things must not be run on the strength of an AI explanation alone.

The fourth case is when the AI summary feels strange.

If it seems too confident,
the conclusion is suspiciously neat,
it conflicts with context I know,
an important piece seems to be missing,
or the numbers and dates look wrong, I need to return to the original.

An AI summary is an exploration tool.

It is not final evidence.

---

So the phrase “the age of not reading the raw layer” must be used carefully.

It does not mean that people no longer need to see the original.

More precisely, it means this:

It is no longer the default for a person to read every raw layer directly from beginning to end.

The default workflow changes.

![](../output/cncbook_images/CNC_gpt_image_15_Pasted_Image_31ec776670.jpg)

_An image summarizing the conclusion of The Age of Not Reading the Raw Layer._

First, AI reads the raw layer.
AI extracts the key meaning, structure, and possible risks.
The person reviews the semantic layer AI extracted.
They return to the original to verify important parts.
The person makes the final judgment and bears responsibility for it.

In other words, the person does not abandon the raw layer entirely.

The person chooses more strategically when and how far to enter it directly.

In the past, we had to walk through the entire forest from the beginning.

Now AI draws the map first.

But the map is not the terrain.

You cannot cross a cliff by looking at the map alone.

---

This change also alters the meaning of literacy.

In the past, literacy was the ability to read and understand long texts directly.

That ability remains important.

People who cannot read long texts remain at risk in the age of AI.
Someone unable to return to the original cannot verify an AI summary.
Someone without foundational knowledge will struggle to detect what AI has missed.

But literacy can no longer mean only the ability to read at length.

Literacy in the age of AI includes these abilities:

The ability to decide what raw data to give AI.
The ability to evaluate whether the meaning AI extracted is correct.
The ability to detect what a summary leaves out.
The ability to choose which parts require checking against the original.
The ability to distinguish high-risk from low-risk.
The ability to turn an AI-created structure into a workflow.
The ability to adopt only conclusions for which one can bear final responsibility.

The center of reading moves from raw reading to mediated reading.

People still read.

But the way they read changes.

As important as the ability to read every line from beginning to end
is the ability to know what to read directly.

Literacy in the age of AI is not the ability to read every line, but the ability to know where the original must be checked.

---

This perspective also connects with the way I use AI.

I handle a great deal of unstructured information.

Long conversations with AI.
Brunch Book manuscripts.
Markdown documents.
Research ideas.
Papers.
IRB drafts.
Feedback from professors.
EMR and GAHT information.
PK models.
Code.
Error logs.
Messages in relationships.
Team-operations context.

Trying to process all of this directly at the raw layer takes too much energy.

Using AI changes the flow.

Long conversations are compressed into key concepts.
Papers are broken down into endpoint and method structures.
A professor’s feedback becomes a revision plan.
Relationship experiences become communication protocols.
Code and errors are organized around behavior and failure modes.
Scattered thoughts become Markdown documents.

AI raises my raw cognitive input into a semantic layer.

My job is to evaluate whether that meaning is correct.

Whether this sentence distorts what I think.
Whether this research structure is feasible with the actual data.
Whether this code performs dangerous actions.
Whether the summary has omitted an exception.
Whether this message can actually be sent.
Whether I can take responsibility for this judgment under my own name.

That is the person’s job.

---

Ultimately, reading does not disappear in the age of AI.

The object and order of reading change.

AI reads the raw layer first.
The person evaluates the semantic layer.
Where necessary, the person returns to the raw layer.
And the person makes the final judgment.

What we do not need to read and what we do not need to verify are two different things.

AI reading the raw layer does not mean that everything should be automated.

Instead, the next questions become even more important.

How much will we delegate?
Where will we stop?
What must a person review?
What work should not be automated at all?

The next problem is deciding what not to automate.
