## 13. I Did OCR, Teaching Assistant Wang Classified, and the Director Judged

We often hear that jobs are disappearing.

AI has begun to write,
code,
create images,
summarize documents,
and generate reports, so people say there will soon be no work left for humans.

There is some truth to that.

Some kinds of work really are shrinking.
Tasks that once kept a person occupied for hours can now be completed in minutes.
Reading files, extracting text, converting it into tables, creating drafts, and summarizing have clearly become far cheaper than they once were.

But I find the phrase “jobs are disappearing” slightly inaccurate.

More precisely, work is not disappearing. It is being divided anew.

In the past, multiple layers were mixed together within a single job.

Gathering raw data.
Converting formats.
Reading for meaning and classifying.
Selecting what is useful.
Setting the final direction.
Taking responsibility for the result.

All of these were bundled together.

For a person to take on a job meant, more or less, shouldering all of these layers alone.

In the age of AI, that bundle is split apart.

Tools, OCR, APIs, and scripts handle repetitive extraction and transformation.
LLMs read for meaning, classify, and generate candidates.
Humans set goals, establish criteria, make final judgments, and take responsibility.

The work is not disappearing.

It is being reassigned layer by layer.

I had already experienced this firsthand long ago, while working a part-time job producing materials for a private academy.

At the time, I did not realize it was a miniature version of an AI workflow.

I thought it was just grunt work.

---

I once helped produce teaching materials at a private academy.

The job was to gather problems of a particular type from several commercially available workbooks and turn them into a new set of teaching materials.

On the surface, it sounds simple.

Select the problems.
Organize them.
Turn them into teaching materials.

But in practice, it is not simple at all.

The single phrase “producing teaching materials” contains a surprising amount of work.

Review the workbooks.
Find the problems you need.
Capture images.
Run OCR.
Extract the text.
Separate the answer choices.
Correct OCR errors.
Match the problem numbers.
Organize everything in Excel.
Group problems by type.
Assess the difficulty.
Choose representative problems.
Paste them into PowerPoint or a document.
Standardize the formatting.
Produce the final teaching materials.

All of this was contained within the phrase “producing teaching materials.”

Looking back now, however, at least three kinds of work were mixed together within it.

The first was extracting and organizing the raw material.

The second was reading the meaning of the problems and classifying them.

The third was making the final judgment about what purpose the materials should serve.

At the time, it simply looked like a division of labor.

I handled OCR, Excel, and organizing problem images.
Teaching Assistant Wang classified and selected problems by type.
The Director evaluated the materials’ goals, difficulty, and commercial viability.

Looking at it now, this was a remarkably accurate model of how work is reassigned in AI workflows.

My work was the raw extraction layer.
Teaching Assistant Wang’s work was the semantic classification layer.
The Director’s work was the judgment layer.

---

My responsibilities were primarily OCR and organization.

I imported problem images, extracted the text, organized the answer choices, entered everything into the appropriate Excel fields, and corrected errors.

OCR made mistakes frequently.

OCR on workbooks, in particular, is messy.

There are equations,
diagrams,
answer choices,
numbers,
parentheses,
strange line breaks,
small text,
and mixtures of Korean characters, numerals, and symbols.

OCR then makes mistakes in peculiar ways.

What is interesting, though, is that even those mistakes follow patterns.

Certain symbols are often converted into other symbols.
Answer-choice numbers break in predictable ways.
Line breaks go awry in similar places.
Spacing becomes distorted in recurring ways.
Certain combinations of characters are consistently mangled in similar ways.

At first, a person corrected every one of them by hand.

After a while, it made my eyes hurt.

This was not reading.
It was not thinking, either.
It was simply catching errors.

![](../output/cncbook_images/CNC_gpt_image_12_Pasted_Image_1_7515df0063.jpg)

_The moment when the central question of I Did OCR, Teaching Assistant Wang Classified, and the Director Judged first began to take shape._

Yet it still demanded constant concentration.

It was simple work, but a mistake could disrupt everything downstream.

So I turned the error patterns into rules.

I examined the parts OCR frequently got wrong,
identified recurring errors,
and converted them into an Excel macro.

Certain strings were replaced automatically,
certain spaces were cleaned up,
certain answer-choice patterns were separated according to rules,
and recurring corrections were handled by the macro rather than a person.

It was not grandiose AI.

It was just an Excel macro.

But the principle was not very different from automation today.

Observe the errors people repeatedly correct.
Find the patterns within them.
Hand the parts that can be turned into rules over to a tool.
Have a person review the remaining exceptions.

I was not talking about the age of AI back then, but I was already removing repetitive work from human hands.

---

There was PowerPoint work, too.

Moving, pasting, aligning, and organizing problems.

To be honest, it was not work a person should have been doing.

At the very least, it was not work a person should have had to keep doing.

Pasting problems into PowerPoint does not look like creative work.
But it is not work that can be done carelessly, either.

Misalignment looks bad.
Problem numbers must be correct.
Images must not be cropped.
Answer choices must not be omitted.
If the order gets scrambled, the problems become difficult to find later.

That makes it uniquely dreadful.

There is little meaningful judgment involved,
yet mistakes are troublesome,
the work is repetitive,
and it constantly drains human attention.

This is not the kind of work that becomes valuable because a person does it well.

It is the kind of work that wears people down when they keep doing it.

Today, I would naturally assign this kind of work to a script or tool.

I would have it crop images according to rules,
assign filenames,
place them automatically in PowerPoint or a document,
manage problem numbers and sources as metadata,
and leave only the missing items for a person to check.

It would not even have to be perfect.

Eighty percent accuracy would be enough.

This matters.

Not every automation has to be 100% accurate from the start.

At the raw extraction layer, even 80% accuracy provides enormous value.

Rather than having a person do everything from beginning to end,
it is far better for a tool to push through the first 80%,
and have a person correct the remaining 20%.

Of course, the standard changes for high-risk work.

In medicine, research data, personal information, and legal documents, 80% is not enough.
In those fields, the standards for checking and verifying against the source must be far stricter.

But moving problem images, making first-pass corrections to OCR errors, and standardizing answer-choice formats are different.

They do not require perfect intelligence.

What we needed was a hand that would reduce repetition.

That hand did not need to be human.

---

Teaching Assistant Wang’s work was different.

Teaching Assistant Wang was not simply someone who corrected OCR.

Teaching Assistant Wang extracted every problem of a specific type from ten commercially available workbooks.

That is more complicated than it sounds.

“Extracting problems of this type” is not a simple copy-and-paste job.

First, you have to know what type of problem it is.
Problems that look similar on the surface may actually test different concepts.
Even within the same unit, a problem might be computational, a conceptual check, data interpretation, or a trick question.
Some are representative problems, while others are too obscure.
Some are essential for students to solve, while others need not be included.

This is not raw extraction.

It is reading for meaning.

Looking at a problem,
determining what it asks,
grouping similar problems,
assigning a type,
and selecting the problems you need.

This is the semantic classification layer.

![](../output/cncbook_images/CNC_gpt_image_12_Pasted_Image_2_2c08d889fd.jpg)

_The moment when the flow of work became a concrete structure._

Today, an LLM could assist with a substantial portion of this work.

It could read the problem text,
suggest possible units,
classify problem types,
group similar problems,
estimate possible difficulty levels,
and propose candidates for representative problems.

Of course, an LLM cannot take responsibility for the final teaching materials.

An LLM can generate classification candidates.

But someone must decide which classification criteria to use.
Someone must determine whether the criteria are based on the national curriculum, the academy’s own curriculum, student level, or test preparation.
Then samples must be reviewed to verify that the classifications are correct.
If the criteria drift, they must be recalibrated.

An LLM is closer to a repetitive worker that reads for meaning.

Rather than replacing everything Teaching Assistant Wang did, it can rapidly expand the pool of candidates that Teaching Assistant Wang used to assemble.

In the past, a person flipped through ten commercially available workbooks and extracted the problems.

Today, an LLM could first cast a wide net and a person could narrow the results.

That difference is significant.

---

The Director’s work was different again.

The Director was not the person correcting OCR.
Nor was the Director the person tagging each individual problem by type.

The Director looked at the overall picture.

Who are these teaching materials for?
What is the students’ level?
Are they too difficult or too easy?
Should more problems of this type be included?
Is this problem representative?
Is it suitable for classroom use?
Is the quality high enough to sell as teaching materials?
Is the overall progression of difficulty appropriate?
Does it have commercial value?

This is not simple classification.

It is a matter of goals, criteria, and responsibility.

Context enters into it.

The intuition of someone who knows the students.
The direction of the academy’s classes.
Test-preparation strategy.
The level parents expect.
The quality of the finished teaching materials.
The judgment of whether they can actually be used in class.

AI can offer candidates.

“This problem appears to be upper-intermediate in difficulty.”
“This is a graph-interpretation problem.”
“Problems of this type appear frequently in this unit.”
“This is the leading candidate for a representative problem.”

It can say things like these.

But deciding the ultimate direction of the teaching materials, whether to include or exclude a problem, and whether this configuration is suitable to give to students remains human work.

That is because responsibility is attached to the judgment.

If the teaching materials are poor, AI is not the one criticized.
If a class goes off course, AI does not take responsibility.
If the difficulty is inappropriate for the students, AI does not have to explain why.
If the quality is too low to sell as a product, AI does not absorb the loss.

Final judgment remains with the human.

This level is the judgment layer.

---

Now, when we look at the same workflow again in the language of the AI era, the structure becomes clear.

The OCR, Excel macros, answer-choice organization, image organization, and PowerPoint layout I handled can be assigned to Python libraries, OCR, parsers, scripts, and macros.

The problem-type classification, grouping, difficulty candidates, and selection of representative-problem candidates that Teaching Assistant Wang handled can be assigned to an LLM.

The goal setting, direction of difficulty, commercial viability, suitability for classroom use, and final quality judgment that the Director handled must remain with a human.

In other words:

The assistant becomes a Python library.
Teaching Assistant Wang becomes an LLM.
The human remains human.

The sentence is a little funny, but its core is quite accurate.

The human does not disappear.

Some of the work humans used to do moves down to lower layers.

Manual transfer work moves down to tools.
Repetitive reading and classification by meaning moves to LLMs.
But goals, criteria, and responsibility remain with humans.

This is the AI work reallocation model.

---

This model does not apply only to producing teaching materials.

My Brunch Book project was similar.

It began with conversations.
Within those long conversations, scenes, emotions, metaphors, concepts, and fragments of manuscript were mixed together.

At the raw extraction layer, I pulled out those conversations and notes, turned them into markdown files, and divided the material by chapter.

At the semantic classification layer, AI extracted the core concepts.

![](../output/cncbook_images/CNC_gpt_image_12_Pasted_Image_3_8741f4808e.jpg)

_The moment that shows where human judgment and AI execution diverge._

AI conversations are an Inbox.
AI conversations are a Distiller.
A prompt is not an order but a work specification.
AI is an average worker.
We need Active Packages and Cold Storage.

Concepts were given names in this way.

At the judgment layer, I made the decisions.

Is this my writing?
Does this sentence accurately convey my experience?
Does it sound too much like a productivity tip?
Does the Choonsik joke obscure the message?
Which chapters should remain active?
Which pieces should be sent to cold storage?
Ultimately, is this ready to publish on Brunch?

AI helped with many things.

But the task of ultimately deciding what this book is remained with me.

---

A research proposal is similar.

Consider, for example, a research idea like EstroFrame.

It begins with a hazy idea.

What if we used a pharmacokinetic model to predict estradiol concentrations in patients receiving GAHT?
Would comparing observed values with predicted values yield meaningful findings?
Could formulation, dosage, dosing interval, and lab timing affect prediction error?

At the raw extraction layer, we gather materials.

Review prescription records in the EMR.
Retrieve estradiol lab values.
Extract variables such as formulation, dosage, interval, and timing of the test.
Read papers and guidelines and organize the necessary background information.

At the semantic classification layer, we transform this into a research structure.

Study population.
Exposure.
Outcome.
Primary endpoint.
Required variables.
Prediction error.
Feasibility issue.
Analysis plan.

AI can help with this structuring.

But the judgment layer remains with humans.

Is this research question meaningful?
Is the primary endpoint sufficiently strong?
Can it be validated with real-world data?
What aspects could pose problems for the IRB?
Is this the right time to propose it to my professor?
Can I lead this research?

AI cannot make these judgments for us.

AI can create a research draft.
But humans bear responsibility for the direction of the research.

---

Medical workflows are no different.

The EMR contains a great deal of information.

There are notes,
labs,
medication records,
diagnoses,
surgical records,
radiology reports,
and discharge summaries.

The problem is not a lack of information.

It is a lack of structure.

At the raw extraction layer, this information must be retrieved.

Pull the notes,
organize lab tables,
create medication timelines,
align the dates,
and mark missing values.

At the semantic classification layer, we read for meaning.

Candidates for active problems.
Problems that have recently worsened.
Items requiring follow-up.
Medication change history.
Information relevant to the periods before and after surgery.
Candidates for research variables.

AI can perform cognitive preprocessing here.

But the judgment layer remains with humans.

What is the most important issue for this patient today?
Is this change in lab values clinically meaningful?
Is further testing necessary?
How should it be explained to the patient?
Are there any red flags the AI missed?
Can I take responsibility for this judgment?

There is much AI can do in medicine.

But the physician is the final decision-maker.

It is dangerous when this boundary becomes blurred.

---

That is why the important question in the AI work reallocation model is not, “Can AI do this?”

We need to change the question.

What is the raw input for this work?
Can that raw input be extracted automatically?
What repetitive format conversions are involved?
Where is semantic classification required?
Who sets the classification criteria?
Who reviews the candidates generated by the LLM?
Who makes the final judgment?
Who takes responsibility when an error occurs?
Can this workflow be reused?

When we ask these questions, the work looks different.

It appears not as one enormous job, but as a combination of multiple layers.

Then we stop handing the entire job over to AI at once.

“Make the teaching materials for me.”
“Write a research proposal for me.”
“Organize the EMR for me.”
“Make a book for me.”

Instead of assigning work this way, we divide it.

How will the raw material be obtained?
In what format will it be organized?
According to what criteria will it be classified?
What candidates will be generated?
At what point will a person review the results?
Who will make the final decision?

![](../output/cncbook_images/CNC_gpt_image_12_Pasted_Image_1660819536.jpg)

_A visual summary of the conclusion of I Did OCR, Teaching Assistant Wang Classified, and the Director Judged._

This is what it means to design a workflow.

---

Of course, this model has risks as well.

The first risk is handing even the judgment layer over to AI.

When AI speaks too convincingly, people become tempted to hand over the judgment itself.

“Is this a representative problem?”
“Is this research endpoint appropriate?”
“What is the most important issue for this patient?”
“Is it all right to send this sentence?”

AI can provide answers.

But those answers are not final judgments.

They are candidates.

They are material for review.

The second risk is that errors in raw extraction propagate downstream.

If the OCR is wrong, the subsequent classification will be wrong as well.
If a lab value is entered incorrectly, the analysis will also be wrong.
If dates are misaligned, the timeline will be wrong.
If filenames become scrambled, the entire workflow becomes scrambled.

Errors in lower layers contaminate judgments in higher layers.

That is why quality checks are necessary even when the raw layer is assigned to tools.

The third risk is drift in the classification criteria.

If you simply tell an LLM to “classify this,” it will classify according to average conventions.

But the average classification may not be the classification I want.

For teaching materials, the criteria are the curriculum and instructional goals.
For research, the criteria are the primary endpoint and variable definitions.
For medicine, the criteria are clinical significance and patient safety.
For team operations, the criteria are accountability and the likelihood of the other party’s response.

If you hand the work to an LLM without criteria, the result will be plausible but vague.

The fourth risk is making automation itself the goal.

Automation is exciting.

Scripts run,
files are generated,
tables are created,
and PDFs are built—it feels good.

But when automation becomes the goal, strange pipelines emerge.

Automation with no clear purpose.
Automation with no review points.
Automation that rapidly spreads errors.
Automation that obscures human judgment.

The purpose of automation should not merely be to reduce work, but to clarify the points that require human attention.

---

Seen this way, humans move into a peculiar position in the age of AI.

In the past, a capable person seemed to be someone who did everything by hand.

Someone who found the materials themselves,
moved the problems themselves,
organized the documents themselves,
wrote the code themselves,
made the tables themselves,
and completed everything from beginning to end.

That ability is still important.

Only someone who has done the work personally can design a good workflow.
If you hand AI a task you have never done yourself, it is difficult to know whether the result is right or wrong.

But in the future, a capable person will not be someone who personally carries every raw task through to the end.

A capable person will be someone who knows how to divide work into layers.

They assign some tasks to tools.
They ask an LLM to generate candidates for some tasks.
They ensure that a person reviews certain tasks.
They choose not to automate some tasks.
They add more review points to some tasks.
For some tasks, they preserve the workflow rather than merely the output.

Humans step back a little from the manual work.

But they must not step back from judgment.

---

I used to do OCR.

I found incorrect characters,
observed recurring errors,
built Excel macros,
organized answer choices,
moved problem images,
and worked on PowerPoint files.

Teaching Assistant Wang classified and selected problems by type.

The Director judged the goals, difficulty, and commercial viability.

Back then, it was simply the production of teaching materials for a private academy.

Looking back now, it contained the structure of work in the age of AI.

The assistant can become a Python library.
Teaching Assistant Wang can become an LLM.
But humans remain human.

In the age of AI, work does not disappear. It is reassigned.

Repetitive manual work moves down to tools,
repetitive semantic classification moves to LLMs,
and goals, judgment, and responsibility remain with humans.
