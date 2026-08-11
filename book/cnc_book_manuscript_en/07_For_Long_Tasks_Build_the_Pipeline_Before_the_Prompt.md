## 7. For Long Tasks, Build the Pipeline Before the Prompt

I once made a book.

It was an A5 book of about 88 pages.
The creative work itself did not take long.
Three days were enough to write the core content.

The real problem came afterward.

Revision.
Revision.
More revision.

I opened the Word file and divided it into pages.
Changing one paragraph slightly pushed all the later pages back.
Moving one table disrupted the layout of the next chapter.
Fixing one line break made another look strange.
I turned on formatting marks, checked the margins, printed again, and reviewed again.

I spent more time fighting the form of a book than writing one.

Back then, everything was a single mass.

Writing.
Revision.
Typesetting.
Illustration.
File management.
Printing.
Review.

Everything was tangled in one person’s hands.

Fixing one thing broke another.
Changing one sentence shifted the pages.
Replacing one image broke the layout.
I reviewed, revised, and printed it all again.

I was less a person making a book than someone holding it together so it would not collapse.

This time, I wanted to do things differently.

---

When making CNC—that is, this Brunch Book—I did not try to make everything at once from the beginning.

“Make me a book.”

I did not give that instruction.

It would have been a disaster.

AI can perform long tasks.
But it cannot reliably finish a long task in one shot.

Work with long contexts and many conditions—books, long documents, app development, and research proposals—is especially prone to instability when you say, “Complete it all at once.”

It forgets conditions set earlier.
The tone at the beginning differs from the tone at the end.
Important examples disappear.
Sentences become repetitive.
As the output grows, it loses focus midway through.
It follows my intent at first, then at some point returns to average writing.

In my experience, AI begins to lose its grip at around 20 KB.

Of course, the exact limit differs by model and situation.
But in practice, reliability falls when I insert a long manuscript all at once and try to produce a long result all at once.

There are limits on input tokens and output tokens.

More important is the limit on attention.

AI also struggles to hold every condition throughout a long context.
It may treat early conditions vaguely later on, become overly drawn to new information in the middle, or produce inconsistent tones between beginning and end.

So for long tasks, the pipeline comes before the prompt.

Before searching for an impressive one-line prompt, ask this first:

Into what units should this work be divided?

---

That is how I made this Brunch Book.

First, I talked with ChatGPT for several hours.

I poured out the thoughts in my head.

What using AI felt like.
The story of naming Codex Choonsik.
The scene where I lay in bed, made a click, and assigned it work.
The idea that assigning work to AI means becoming a good boss.
The idea that a prompt is not an order but a specification.
The metaphor of AI as an average worker.
The difference between the roles of ChatGPT and Codex.
The conclusion that responsibility ultimately remains with humans.

It was not organized writing from the start.

I threw it out as if speaking.
I said whatever came to mind.
There was plenty of repetition.
The expressions were rough.
I could not even distinguish writing material from mere chatter.

ChatGPT received it and organized the central ideas.

![](../output/cncbook_images/CNC_gpt_image_06_1_ae5fc5bc7a.jpg)

_The scene where the central concern of For Long Tasks, Build the Pipeline Before the Prompt first takes shape._

Then, based on those conversations, I produced Markdown documents of about 20 KB each.
There were roughly fifteen of them.

The important thing at this stage was not producing finished writing.

It was producing raw material.

The first stage of a long task is not the finished product, but raw material.

---

Next, I moved to another chat.

The important point is that I separated the chats.

I did not do everything in one conversation.

The first chat was a place to pour out thoughts.
The next was a place to turn them into a book.

In the new chat, I said:

“I’m going to make a Brunch Book from this material. Create its name, subject, prologue, epilogue, table of contents, and chapter structure.”

ChatGPT began turning scattered thoughts into the form of a book.

Title.
Subtitle.
The book’s central sentence.
Part structure.
Chapter order.
Brunch publication order.
Ebook order.
Writing priority.
The role of each chapter.

I still was not writing the book at this stage.

First, I made its map.

Trying to write a book immediately ends badly.
That is especially true when writing with AI.

If you begin a long drive without a map, you forget where you are going along the way.

Books are the same.

What must the prologue open?
What problem does Part 1 address?
Which pieces explain concepts, and which recount experiences?
In which chapter should responsibility be discussed?
Which pieces can be written later?

These things must be established first.

---

Then I created yet another chat.

This time, I produced a more detailed specification.

Based on the book concept and existing manuscripts, I organized each chapter’s components, reference documents, and central idea.

I attached the following information to every chapter.

Writing order.
Publication order.
Type.
Core message.
Linked documents.
Outline.
Cautions.

It was almost an architectural specification.

It was not “Write something good.”

Why is this chapter necessary?
How does it connect to the pieces before and after it?
Which documents should be consulted?
Which message should be central?
Which direction must it avoid?

I organized all of this.

Then the writing became far more stable.

What matters when assigning long work to AI is not an impassioned request.

It is actionable units and standards.

---

Codex entered next.

I had it fork the Medical Engineering Society repository and create CNC—that is, the CNCbook repository.

![](../output/cncbook_images/CNC_gpt_image_06_2_1e220fbacf.jpg)

_The moment when the flow of work turns into a concrete structure._

Even then, I did not simply say, “Make me a repo.”

Through ChatGPT, I created a 300-line prompt for Codex.

Then I fed it to Codex.

That prompt contained not a simple request, but a work environment.

What this project was.
The book’s title and subtitle.
That this book was not a collection of AI usage tips, but the story of building a personal AI operating system.
What to bring over from the existing repository.
Which files and folders to create.
Where to save posts for Brunch publication.
Which columns the metadata CSV should contain.
How to preserve the image checklist and privacy review.
Which work not to perform.
Which chapters should not be newly written, but only marked as gaps.
What counted as final success.

It was closer to a construction contract than a prompt.

Codex is the construction crew.

A construction crew needs blueprints and a scope of work.
It needs to know what may be torn out, what must not be touched, and whether today’s goal is completion or groundwork.

With that in place, Codex could turn the repository into a publication-ready state.

It created files, organized the structure, marked missing pieces, and prepared a package that could be uploaded to Brunch.

---

From then on, I created one chapter at a time.

I reviewed the specification and talked with ChatGPT again.

For each chapter, I did not immediately ask for a draft.

First, I told ChatGPT:

“Tell me what you need to ask me.”

ChatGPT then gave me interview questions.

What is the opening scene of this piece?
What is the most important example?
What point do I not want readers to misunderstand?
What should readers feel at the end?
Which expressions should be avoided?

I answered them.

I poured out the missing ideas again.
I described scenes I had actually experienced.
I offered phrases with a living voice.
I chose the right metaphors.
I judged which sentences were too tame and which felt alive.

Only then did the draft emerge.

This approach looks slow, but it is actually fast.

Because it does not try to produce the finished work from the beginning.

Idea collection.
Interview.
Structuring.
Drafting.
Supplementing.
Rewriting.
Review.

Dividing the work this way makes it clear what to examine at each stage.

If you try to examine everything at once, you end up examining nothing properly.

---

I made a separate pipeline for illustrations too.

I placed each completed chapter manuscript into a chat dedicated to ChatGPT image prompts.

Then I asked:

“Generate illustration prompts suited to this piece.”

That chat’s role was not to write prose.
Its role was to make image prompts.

It read the central scenes in the text,
decided whether to make a diagram or a comic-style scene,
matched the tone of the illustrations,
organized the necessary text elements,
and turned them into prompts.

Then I created four or five chats for image generation.

I ran them like multiple cores.

I did not try to create every image in one chat.
Image generation often fails, requires many revisions, and does not always produce the desired style in one attempt.

![](../output/cncbook_images/CNC_gpt_image_06_3_b79c965cf0.jpg)

_The scene that shows where human judgment and AI execution diverge._

So I tried in several chats in parallel.

One chat handled comic-style scenes,
another handled diagram-style images,
another tried cover-like compositions,
and another matched the style of existing illustrations.

This too is a pipeline.

I did not mix writing and image generation in one place.
I did not mix idea organization and image generation.
I separated prompt generation from actual image generation.

When the nature of the work differs, the spaces should be separated too.

---

Once all the chapters are reasonably complete, I return to the repository.

I put the Markdown manuscripts and image files into the CNCbook repository.

Then I assign the work to Codex.

Organize it as a book.
Prepare files for the Brunch Book.
Make it convertible to Word.
Build the PDF.
Check the image paths.
Update the metadata.
Mark missing chapters and image requirements.
Check privacy risks.

The human does not disappear here either.

ChatGPT handled idea discussions, chapter cards, outlines, drafts, and instructions for Codex.
Codex handled repository organization, creation and revision of Markdown files, image placeholders, metadata, and builds.
I, the human, handled direction, decisions about what could be public, style review, and final approval.

This structure matters.

Assigning a long task to AI does not remove the human.
It clarifies where the human needs to look.

---

The process becomes clearer when divided into layers of work.

In the past, everything was mixed inside the single job called making a book.

Writing the manuscript.
Organizing materials.
Polishing the prose.
Creating illustrations.
Checking image paths.
Organizing filenames.
Building the PDF.
Final review.

With AI and tools, this work is separated into layers.

Creating raw material.
Classifying meaning and imposing structure.
Organizing and converting actual files.
Making final judgments.

Tools, scripts, and Codex can handle repetitive, standardized extraction and conversion.
An LLM such as ChatGPT can read, classify, and summarize meaning.
But humans must set goals and standards, determine what can be public, judge exceptions, make final choices, and bear responsibility.

The work does not disappear.

It is redistributed across layers.

---

The same is true of automation.

Building a pipeline does not mean making everything run automatically.

It is closer to the opposite.

It means deciding where to automate and where a human should stop and look.

Automation provides speed.
But it does not eliminate responsibility.

Bad automation spreads errors quickly too.

An incorrect image path can be inserted into every file.
Sensitive content can move into publication files without privacy review.
Original files can be overwritten.
Incorrect metadata can be repeated across multiple outputs.
Average sentences created by AI can erase my voice.

So a pipeline needs review points.

A draft is marked as a draft.
A human checks the images.
A human decides what may be public.
Privacy risks are reviewed separately.
A human presses the final publication button.

Human-in-the-loop does not mean that a person gives everything a casual once-over at the end.

It means the workflow explicitly defines where a person intervenes and what responsibility they bear there.

A pipeline is not a structure for removing humans, but one for clarifying where they need to look.

![](../output/cncbook_images/CNC_gpt_image_06_4_6ca1c66b2e.jpg)

_The scene that captures the conclusion of For Long Tasks, Build the Pipeline Before the Prompt._

---

A good pipeline is reusable.

While making CNC, I reused the Medical Engineering Society repository.

This matters.

A workflow made once becomes the skeleton of the next task.

File structure.
Build scripts.
Markdown rules.
Rules for image locations.
Metadata format.
Privacy checklist.
Instructions for Codex.
Chapter specifications.
The method for generating illustration prompts.

These are not disposable outputs.

They can be adapted to the next book, project, research proposal, or presentation.

In the age of AI, the pipeline becomes more important than any single final output.

A finished PDF matters too.

But the greater asset is the structure that can produce that PDF again.

It can create another book in the same way,
a Brunch Book on another topic,
a research proposal,
a presentation,
or app documentation.

An output is used once.

A pipeline is repeated.

---

So when I assign long work to AI now, I think this way.

I do not try to finish it in one shot.

First, create raw material.
Then create the structure.
Then create the specification.
Then conduct an interview for each chapter.
Then write the draft.
Then create the illustrations separately.
Then put everything in the repository.
Then ask Codex to handle files and builds.
Then have a human review it.

It looks complicated, but it is actually less complicated.

Because what needs to happen at each stage is clear.

When AI tries to process a long task all at once, both AI and the human get lost.

Divide the work, and AI knows its role while the human knows where to look.

---

The key to using AI is not an impressive one-line prompt.

It is one good workflow.

A prompt is one component in that flow.
It is an important component, but it is not everything.

What truly matters is this:

Into what units should the input be divided?
In what units should the output be received?
Where should I think with ChatGPT?
Where should I entrust files to Codex?
Where should images be created?
Where should a human stop and look?
Which result should become the input to the next task?

Design this, and long tasks begin to move.

An entire book begins to move.
App development begins to move.
A research proposal begins to move.
A long document begins to move.

If you want to assign a long task to AI, ask this first:

“What is a good prompt?”

Before that, ask:

“Into what stages should this work be divided?”

One good workflow matters more than one good line of prompting.

A long task is not something to finish all at once, but something to divide into units a human can judge.
