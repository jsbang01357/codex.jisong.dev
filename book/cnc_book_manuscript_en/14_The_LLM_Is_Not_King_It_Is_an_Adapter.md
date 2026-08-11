## 14. The LLM Is Not King. It Is an Adapter

At first, it is easy to think of an LLM as a writing tool.

A tool that writes emails.
A tool that organizes reports.
A tool that summarizes long texts.
A tool that drafts presentation materials.
A tool that makes a Brunch article read a little more smoothly.

That is how I used it at first, too.

“Organize this for me.”
“Polish this sentence.”
“Summarize this.”
“Make this email a little more polite.”

Of course, this is useful too.

Polishing sentences is tedious,
summarizing takes time,
and writing the opening line of an email is more tiring than it seems.

LLMs are good at these things.

But as you keep using one, a strange feeling sets in.

The sense that what an LLM does is not simply writing.

It looks as though it is writing, but in fact it is converting something into another format.

It turns thoughts into documents.
It turns conversations into outlines.
It turns research ideas into variable tables.
It turns error logs into possible causes.
It turns natural-language requests into Codex work instructions.
It turns EMR notes into candidate problem lists.

This is not simply writing.

It is the work of crossing from one format to another.

It is the work of carrying meaning across.

The LLM was not king.

The LLM was an adapter.

---

This idea came into focus while I was studying the Whisper API.

Whisper turns speech into text.

Someone speaks.
At first, those words are sound.

They are vibrations in the air,
a waveform,
an audio signal.

A person hears them and understands their meaning.

But for a computer to handle them, they need another form.

Speech becomes a transcript.
Spoken sounds become sentences.
Speech in many languages is transcribed and, when necessary, translated.

In other words, a translation occurs between the model of speech and the model of text.

At first, I thought of it as simple speech recognition.

But look more closely, and it appears a little different.

Whisper is a tool that turns sounds into letters.

More broadly, however, it is a device that puts signals from the real world onto text as an intermediate representation.

Speech in its original form is difficult to connect directly to many services.

The moment it becomes text, that changes.

It can be summarized.
It can be searched.
It can be translated.
It can become meeting minutes.
It can be turned into action items.
It can be stored in a database.
It can be passed to another AI.
It can even be turned into a command.

The moment sound becomes text, that information begins to connect with other systems.

That was when I realized it.

Ah, LLMs are similar.

LLMs do not merely turn one piece of natural language into another.

They turn a person’s ambiguous words into something closer to a form a machine can process.

Turning even a garbled request into exactly what was meant.

The phrasing is a little funny, but it is quite accurate.

People speak loosely.

“Organize this for me.”
“Look through these files and tell me what is wrong.”
“Turn this into something I can assign to Codex.”
“Pull out what I need to review in this patient’s chart today.”
“Turn this research idea into something like an IRB draft.”
“Explain what this error log means.”

Human language is blurry.

It mixes in context,
its objective is underdefined,
its output format is ambiguous,
and sometimes the speaker does not know exactly what they want either.

An LLM takes this ambiguous natural language and turns it into a form that is a little more workable.

It turns it into an outline,
a table,
a JSON-like structure,
a candidate Python script,
a candidate CLI command,
work instructions for Codex,
sections of a research protocol,
or candidate variables to extract from an EMR.

At that point, the LLM is not writing.

It is translating between human language and machine language.

---

Much of the modern world is connected through text.

At first, that may sound a little abstract.

![](../output/cncbook_images/CNC_gpt_image_14_1_5744de6cd0.jpg)

_The moment when the central concern of The LLM Is Not King. It Is an Adapter first begins to take shape._

But look at the work I actually do, and it is true.

Markdown is text.
CSV is text.
JSON is text.
Logs are text.
Error tracebacks are text.
Code is text.
A README is text.
API requests and responses are mostly represented as text.
CLI commands are text.
Git diffs are text.
Papers are text.
EMR notes are text.
Prescription records and lab tables are ultimately represented as text or tables in one form or another.

Machine-readable text and human-readable text look different.

A person says this:

“Why did this error happen?”

A machine says this:

`TypeError: cannot read property of undefined`

A person says this:

“Organize the variables we need to extract for this study.”

The machine or the documents scatter them like this:

Paper PDF.
EMR note.
Lab table.
Prescription record.
Date.
Dose.
Formulation.
Time of measurement.

A person says this:

“Turn this into a Brunch Book chapter.”

The work system operates like this:

Markdown file.
Chapter metadata.
Image prompt.
Caption.
Privacy checklist.
Publish status.

On the surface, these look like different worlds.

But text sits between them.

Human speech can become text,
machine output is text,
documents are text,
data can be represented as text,
code is text,
and errors remain as text.

Text is becoming the universal bus that connects humans and machines, documents and services, reality and systems.

And the LLM is the adapter that swaps meanings in and out on that bus.

---

An adapter connects things that do not naturally fit together.

A USB-C port and an HDMI cable do not connect directly.

So you need an adapter.

Different voltages require a transformer.
Different file formats require a converter.
A complex service API requires a wrapper.

An LLM plays this role at the level of meaning.

The natural language I speak loosely and
the structured format a machine requires do not fit directly.

The research idea I describe and
the sections of an IRB document do not fit directly.

My experience of a relationship and
the communication protocol I will use next time do not fit directly.

A long EMR note and
the candidate problem list I need to review in today’s appointment do not fit directly.

An error log and
the list of files I actually need to inspect do not fit directly.

The LLM connects the two.

That is the heart of calling it a universal adapter.

An LLM is not simply a tool for making pretty sentences.

It structures unstructured information,
converts structured information into other formats,
and carries human intent into something closer to a form a machine can process.

---

For example, I may talk with ChatGPT for a long time.

At first, my words are a mess.

“Isn’t there something here?”
“AI does the work, but it doesn’t feel as if I disappear.”
“Choonsik is cute, but I’m still the one who presses the button.”
“It feels less like a prompt and more like a work order.”
“AI gravitates toward the average; I think I have to provide the coordinate system.”

This is not yet a book.

It is just a conversation.

But the LLM transforms that conversation.

It turns it into a chapter title.
It turns it into a key sentence.
It turns it into an outline.
It turns it into a manuscript structure.
It turns it into work instructions for Codex.
It turns it into an image-generation prompt.
It turns it into metadata.

In this process, the LLM is a writing tool, but more importantly, it is a format converter.

It turns raw thought into Markdown.
It turns Markdown into chapter cards.
It turns chapter cards into a plan for Codex.
It turns a manuscript into illustration prompts.
It turns the concept for a Brunch Book into units of repository work.

What I said was natural language, but the LLM turned it into forms that other workers could process.

That is an adapter.

---

I feel this especially strongly when creating work instructions for Codex.

I do not speak directly to Codex from the outset.

![](../output/cncbook_images/CNC_gpt_image_14_2_1db8ff6735.jpg)

_The moment when the flow of the work becomes a concrete structure._

First, I talk with ChatGPT.

“I want to do this kind of work in this repo.”
“This file must not be touched.”
“I want to create separate Markdown for Brunch publication.”
“I also need image placeholders.”
“We need to check for privacy risks.”
“Ultimately, what should Codex do?”

What I say is mostly natural language.

Emotion is mixed in here and there.
The context is long.
Often, I discover what matters as I speak.

Then ChatGPT turns it into work instructions for Codex.

Objective.
Background.
Files to read.
Files that may be modified.
Files that must not be modified.
Output location.
Work sequence.
Verification method.
Precautions.
Success criteria.

This is not a simple summary.

It transforms a person’s intent into a structure another AI worker can execute.

My natural language is ambiguous.

Codex is the construction crew operating inside the repository.

ChatGPT enters between us as an adapter.

An intermediate layer appears, translating human language into the language of work.

---

The Whisper API looks the same in this context.

A person speaks.

Those words are audio.

Whisper turns them into text.

Then an LLM can turn that text into still other formats.

Spoken meeting
-> transcript
-> meeting minutes
-> action items
-> candidate calendar events
-> tasks by assignee
-> email draft

Seen this way, speech recognition and LLMs are not separate activities.

Both turn real-world signals into forms other systems can handle.

Whisper puts speech onto text.
The LLM rearranges that text into units of meaning.
Tools and APIs carry the result into actual work.

Text becomes the bus.

Speech must first become text before it can flow into other systems.

Once meeting audio becomes a transcript,
an LLM can turn it into minutes,
a calendar API can create events,
a task manager can create to-dos,
and an email tool can create follow-up messages.

The LLM does not do everything itself.

But it enables multiple systems to understand one another.

That is why an LLM is more like a Swiss Army knife than an omnipotent king.

It has a blade,
scissors,
a screwdriver,
and a bottle opener.

You cannot build an entire house with that one tool.

But it contains small tools that let you “connect and handle things for now” in many situations.

LLMs are the same.

They cannot replace everything perfectly.

But they can insert themselves between a startling number of formats.

---

In medicine and EMRs, this perspective becomes even more important.

EMRs contain a great deal of information.

Physician notes.
Nursing records.
Lab results.
Medication lists.
Imaging reports.
Procedure notes.
Diagnoses.
Referral letters.
Discharge summaries.
Patient messages.

The problem is not a lack of information.

There is too much information, and it is not structured for immediate use.

Long notes remain sentences a person must read,
labs are scattered across tables,
medication histories are not organized chronologically,
perioperative information is divided across multiple records,
and variables needed for research are hidden inside the EMR.

Here, the LLM is not a writing tool.

It is an adapter.

It turns EMR notes into candidate problem lists.
It turns lab tables into trend summaries.
It turns medication histories into candidate timelines.
It turns GAHT prescription records into candidate route, dose, interval, and timing variables.
It organizes estradiol lab values as observed data.
It turns research ideas into the structure of an IRB draft.

This does not mean it replaces diagnosis.

Quite the opposite.

The LLM performs cognitive preprocessing.

It turns scattered information into a form that supports human judgment.

But the final judgment remains with the physician.

What matters for this patient today,
which lab changes are clinically meaningful,
what needs to be explained,
what constitutes a red flag,
and how to apply this information to actual care must all be decided by a person.

![](../output/cncbook_images/CNC_gpt_image_14_3_8b24dab795.jpg)

_The moment that shows where human judgment and AI execution divide._

An LLM can become an adapter between the EMR and the physician.

But it cannot replace the physician’s responsibility.

---

The same is true in research.

A research idea begins in natural language.

“To what extent can a pharmacokinetic model predict estradiol lab values in transfeminine patients receiving GAHT?”

This sentence is not yet a research protocol.

The LLM turns it into other formats.

Research question.
Background.
Objective.
Inclusion criteria.
Exclusion criteria.
Variable table.
Primary endpoint.
Secondary endpoint.
Analysis plan.
IRB language.
A summary email to a professor.

In other words, it carries a researcher’s intuition into the format of research documents.

Conversely, it can read paper PDFs or EMR data and extract candidate variables needed for a study.

It can turn a paper’s methods into a variable table,
a professor’s feedback into a revision plan,
an IRB draft into a checklist,
and an analysis plan into units of coding work.

All of these are transformations between texts.

But correct form does not guarantee correct content.

A plausible variable table does not make a study viable.
Something that looks like an IRB document does not eliminate ethical problems.
A polished analysis plan may not be feasible with the actual data.

An LLM can be an adapter in the research workflow.

But it is not the judge of the research.

---

When an LLM is connected to tools, this power grows.

On its own, an LLM can only talk about doing many things.

But connected to APIs, a CLI, a filesystem, a database, and document tools, it becomes a work system.

The flow looks roughly like this.

A person makes a request in natural language.

“Read the Markdown files in this folder and create metadata for Brunch publication.”

The LLM interprets the intent.

It finds the necessary files.
It determines what information to read.
It creates a metadata schema.
It flags missing values.
If necessary, it suggests a script or CLI commands.
It reports the results in a form a person can read.

Here, the LLM is not an entity that does everything itself.

It is closer to a coordinator.

It interprets what must be done,
selects the necessary tools,
creates inputs for those tools,
interprets their results,
and generates candidates for the next action.

Tools are the hands.

They read files,
execute commands,
transform data,
create PDFs,
and call APIs.

The LLM connects meaning.

The person sets the direction and reviews the result.

Together, the three become a workflow.

Person.
LLM.
Tool.

This structure makes it even clearer why the LLM is an adapter.

It aligns meaning between the person and the tool.

The person says, “I want to do something roughly like this.”

The tool demands precise input.

The LLM translates between them.

---

But an adapter can also be dangerous.

Problems arise when the connection is wrong.

The first risk is that the format is correct but the content is wrong.

An LLM can create a plausible table.
It can create plausible JSON.
It can create a plausible research-protocol structure.
It can create a plausible EMR summary.

But plausibility is not accuracy.

The table may look right while its variable definitions are wrong.
The JSON may be valid while its values are wrong.
It may look like a research protocol while its endpoint is weak.
The EMR summary may be neat while missing an important red flag.

The second risk is that responsibility for review becomes blurred.

When an LLM transforms things so naturally in the middle, people can easily be misled.

“The AI organized it, so it must be right.”

![](../output/cncbook_images/CNC_gpt_image_14_4_278870844c.jpg)

_An image summarizing the conclusion of The LLM Is Not King. It Is an Adapter._

But no.

The LLM is an adapter.

An adapter making a connection does not automatically make the content it carries true.

The third risk appears when tool calls affect the real world.

An incorrect CLI command.
An incorrect API call.
An incorrect file deletion.
An incorrect database update.
The processing of data containing personal information.

In such work, commands generated by an LLM must not be executed blindly.

There must be points for human approval and review.

This is especially true in medicine, research ethics, privacy, paper statistics, and production code.

The LLM is a powerful adapter.

Because it is powerful, it requires a verification structure.

---

So viewing the LLM as a universal adapter is not an argument for worshipping it.

Quite the opposite.

It is dangerous to view an LLM as a king.

A king commands and decides.
A king makes the final judgment.
A king sets the direction.

An LLM must not be given that position.

An LLM is an adapter.

It connects.
It translates.
It structures.
It changes formats.
It creates candidates.
It bridges people and tools.

But it does not set goals.
It bears no responsibility.
It does not live with real-world consequences.
It does not explain things to patients.
It does not persuade a professor about the direction of a study.
It does not publish a Brunch article under my name.

That is the person’s job.

A builder in the age of AI is not someone who enthrones an LLM as king.

A builder in the age of AI puts real-world problems onto the text bus and turns them into workflows that LLMs and tools can process.

They look at a complex real-world problem.
They identify what information comes in.
They determine whether that information can be turned into text.
They find the parts where an LLM can transform meaning.
They separate the parts that tools or APIs will actually process.
They preserve the points where a person must review and decide.

That is the builder’s job.

---

This is also why this perspective matters to me.

The things I work with look different on the surface.

Brunch Books.
Codex.
The Whisper API.
Markdown.
EMRs.
GAHT.
PK models.
IRBs.
Research protocols.
Emails to professors.
Relationship protocols.
Team operations announcements.
A personal AI operating system.

They all seem like different domains.

But from the universal-adapter perspective, they are similar.

There is always some raw material.

Audio.
Conversation.
Documents.
Notes.
Lab tables.
Prescription records.
Error logs.
Code.
Emotion.
Ideas.

And it has to be transformed into another form.

Audio becomes a transcript.
Conversation becomes Markdown.
A research idea becomes an IRB draft.
GAHT prescription records become structured variables.
Estradiol lab values become observed data.
A PK model produces predicted data.
The difference between observed and predicted becomes a research endpoint.
A professor’s feedback becomes a revision plan.
A relationship experience becomes a communication protocol.
A conversation with AI becomes `lessons.md`.

The LLM stands in the middle of all these processes.

Rather than an entity that provides answers,
it is an entity that helps us cross between formats.

---

An LLM is not a writing tool.

Of course, it writes too.

But that is the surface.

Its deeper role is semantic transformation.

It structures unstructured information,
moves structured information into other formats,
turns human words into units of work a machine can process,
and turns machine output into language a person can understand.

Text is becoming the universal bus that connects humans and machines, documents and services, reality and systems.

The LLM is the universal adapter operating on that bus.

That raises the next question.

If LLMs begin to read the raw layer for us,
summarize it,
classify it,
and turn it into other formats,

what must people now read themselves?

What we do not need to read and what we do not need to verify are two different things.

The next chapter must turn to this question.

We are entering an age in which we no longer read the raw layer from beginning to end.
