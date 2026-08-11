![](../output/cncbook_images/CNC_gpt_codex_choonsik_cover_text_ni_a99e4e8ab4.jpg){width=100%}

\newpage

# CNC

## Codex, Your Name Is Choonsik Now

*Machine-translated English edition · August 2026*

\newpage

# About the Author

## Jisong

Jisong works at the intersection of medicine and engineering, structuring uncertain problems from clinical practice and translating them into model-based medical tools and personal AI workflows.

She is studying medicine at Konkuk University School of Medicine and holds a degree in Civil, Environmental and Architectural Engineering from Korea University. She approaches medicine not simply as a body of facts to memorize, but as a system where data, structure, models, and responsibility meet.

Her primary interests include clinical decision support systems, pharmacokinetic and risk modeling, endocrine AI prototypes, medical-record text structuring, personal knowledge management, and AI operating systems. Through research and educational prototypes such as DiaFrame, EstroFrame, AndroFrame, NeuroFrame, CleanText, and CleanEMR, she explores where people should exercise judgment and where AI can assist execution within real medical workflows.

She publishes writing and project records on Brunch, GitHub, and jisong.dev. The medical tools mentioned in this book are personal projects and research prototypes for structuring medical data and explaining model-based thinking. They are not medical devices and are not intended to replace diagnosis or treatment.

Web: jisong.dev  ·  GitHub: github.com/jsbang01357  ·  Brunch: brunch.co.kr/@jsbang

\newpage

# Contents

## Prologue

- 1. Clicking from Bed, I Wanted to Say, “Do It for Me”

## Part 1. Onboarding Choonsik

- 2. Codex, Your Name Is Choonsik Now

## Part 2. How to Delegate Work to AI

- 3. Delegating Work to AI Means Becoming a Good Manager
- 4. A Prompt Is a Work Specification, Not an Order
- 5. AI Is an Average Worker
- 6. ChatGPT Is the Editor-in-Chief; Codex Is the Construction Crew
- 7. For Long Tasks, Build the Pipeline Before the Prompt

## Part 3. A Personal AI Operating System

- 8. AI Conversations Are an Inbox
- 9. AI Conversations Are a Distiller
- 10. Without Markdown, It Ends as High-Level Chitchat
- 11. lessons.md: Turning Experience into Reusable Principles
- 12. Active Packages and Cold Storage

## Part 4. Redistributing Work

- 13. I Did OCR, Teaching Assistant Wang Classified, and the Director Judged
- 14. The LLM Is Not King; It Is an Adapter
- 15. The Age of Not Reading the Raw Layer

## Part 5. The Boundary of Automation

- 16. The Heart of Automation Is Deciding What Not to Automate
- 17. Human-in-the-Loop Is Not Decoration

## Part 6. Humans Outside the Average

- 18. Neurodivergent Thinking Is an Antenna Outside the Average
- 19. Let AI Diverge; Keep Execution Narrow
- 20. The Doctor in the Age of AI: Responsibility Outlasts Judgment

## Epilogue

- 21. Choonsik Is Cute, but I Press the Button

\newpage

# Prologue

\newpage

## 1. Clicking from Bed, I Wanted to Say, “Do It for Me”

It was 10 p.m.

I was lying in bed.
It was not the sort of time when I would sit down at my desk and properly settle in to work.
I had not set down a cup of coffee, put on my work playlist, and steeled myself with, “All right, let’s do this.”

Codex was logged in on my Mac mini M4 with 16GB of memory.
I had set things up so I could control Codex from the ChatGPT app.

I was lying in bed reading a webtoon.

Every now and then, I tossed Codex a task.

“Fix this part.”
“Build the PDF again.”
“Check the image paths.”
“Put the illustrations into the main text.”
“Clean up the captions.”

Then I went back to my webtoon.

A little while later, a notification popped up.

unnie, I finished all the work, meow.
I made the PDF.

I burst out laughing.

Was this really okay?

Wasn’t I getting off way too easy?

I was lying in bed while AI built my book.
I was reading a webtoon, while somewhere a Mac mini was opening files, running code, and creating a PDF.

The scene was a little absurd.

It was funny and convenient, and I felt a little guilty, too.
I wondered if I was taking things too easy.

But at the same time, another thought occurred to me.

Why should a person have to keep at this kind of work?

---

I hate inefficiency.

To be precise, I hate situations in which people have to use their brains on work that does not actually require human thought.

Of course, not every tedious task is bad.
Some kinds of work develop your instincts through repetition, and some structures reveal themselves only when you handle them with your own hands.

But some tasks are truly baffling.

![](../output/cncbook_images/CNC_gpt_image_00_1_699415e8ef.jpg)

_The moment when the central concern of Clicking from Bed, I Wanted to Say, “Do It for Me” first takes shape._

Take making a book, for example.

Writing a book clearly involves creativity.
Deciding what story to tell, considering how to arrange it, choosing the tone of the prose, and anticipating where readers might stumble—these are things a person has to do.

But making a book also involves an enormous amount of labor that has little to do with creativity.

Adjusting paragraph spacing.
Checking image paths.
Cleaning up file names.
Standardizing illustration captions.
Checking page breaks.
Exporting the PDF again.
Finding places where the typesetting has broken.
Fixing them and checking again.
Then fixing them and checking again.

It is not that these tasks are unimportant.
They are important.

The problem is the way they grind down my mind.

I want to be writing sentences, but at some point I find myself fighting line breaks.
What I really want to see is the overall flow, but at some point I find myself hunting for a single incorrect image path.
What I really need to do is make judgments, but at some point I find myself enforcing file-naming conventions.

Every time that happens, I think:

This is not work a person should have to do.

At the very least, it is not work a person should have to manage directly every single time.

---

I once made a book before.

It is not a book I can share publicly, but it was about eighty-eight pages long in A5 format.

The creative work itself did not take long.
Three days or so was enough to write the core content.

The real problem came afterward.

Revision.
Revision.
More revision.
And then revision all over again.

I opened the Word file and paginated it.
If I changed a single paragraph even slightly, all the pages after it shifted.
If one table moved, the layout of the next chapter fell out of place.
If I fixed one line break, another line break became strange.
I turned on the formatting marks, checked the margins, printed it again, and checked it again.

I made the illustrations separately, too.
Back then, I wrote the Midjourney prompts myself.
When an image came out, I checked whether it fit, generated another, chose again, and inserted it again.

I printed the book, asked friends to evaluate it, and revised it again.

At the time, I was less a person writing a book than a person constantly being dragged around by the form of a book.

The creative work took three days, tops.
Everything else was revision after revision after revision.

![](../output/cncbook_images/CNC_gpt_image_00_2_c20a61783d.jpg)

_The moment when the flow of the work turns into a concrete structure._

That experience wears you down in a peculiar way.

You begin to wonder whether you are improving the content,
or merely burning energy patching up flaws in the form.

The most important part of making a book should be the thinking.

But in the actual work, form takes up far more time than thought does.

---

That was why I wanted to say, “Do It for Me.”

It was not because I did not want to do anything.

It was not because I did not want to think.
It was not because I did not want to take responsibility.
It was not because I wanted to slap my name on something carelessly made.

It was quite the opposite.

I wanted to spend my energy on the parts I was responsible for.

What I would say.
Which sentences I would leave behind.
What structure I would use to lead readers through the book.
Whether an expression captured my thoughts accurately.
Whether I could release this work under my own name.

Those were the things I wanted to use my brain for.

I simply did not want to grind my brain down on paragraph spacing, file paths, and repeated builds.

I did not want to be lazy.
I simply did not want to grind my brain down on pointless labor.

---

Sometimes people look strangely at the use of AI.

It comes from the sense that something is real only if you do it yourself.

That writing is real only if you write it yourself,
work is real only if you fix it yourself,
and effort is real only if you slog through the hard parts yourself.

To some extent, of course, that is true.
There are things you can understand only by doing them yourself.
If you hand an entire task you have never done before over to AI, you cannot properly judge the result.

But if you follow this logic in the wrong direction, people would have to keep washing clothes in lye forever.

You must not use a washing machine.
You must not use a vacuum cleaner.
You must not use a dishwasher.
Only then does it count as real housework; only then does it count as true diligence.

That is absurd.

![](../output/cncbook_images/CNC_gpt_image_00_3_a65c22b363.jpg)

_A scene showing the point where human judgment and AI execution diverge._

Using a tool does not make the person disappear.
Even if the washing machine does the laundry, the person who decides how to care for each garment remains.
Even if the vacuum cleaner sucks up the dust, the person who decides where to clean remains.

AI is similar.

Even if AI organizes the paragraphs, the person who decides which sentences express their thoughts remains.
Even if AI builds the PDF, the person who reads and corrects the result remains.
Even if AI fixes the code, the person who checks whether that code fits their project remains.

Using a tool does not mean abandoning responsibility.

It means handing repetitive labor over to a tool and bringing human judgment into sharper focus.

---

Of course, “Do It for Me” comes with conditions.

When you tell AI to do something, it does indeed produce something.

The question is whether that something is what I want.
Whether it contains my thoughts.
Whether I can put my name on it and release it.
Whether I can take responsibility for it.

No matter how plausible something created by AI looks, it is not my writing if my thoughts are missing from it.
Even if code created by AI runs, it is not my system if I do not understand it.
Even if a PDF created by AI looks beautiful, it is not my book if I have not read and judged it.

That is why, even after the click, there is still work for a person to do.

You have to set the direction.
You have to read the result.
You have to identify and criticize what is wrong.
You have to give instructions for another revision.
You have to choose among multiple versions.
You have to add your own insights.
Finally, you have to decide whether you can put your name on it.

AI can do 80 percent of the work.

But a person has to examine the remaining 20 percent.

And that 20 percent is actually the most important part.

Direction, standards, and responsibility all reside within that 20 percent.

---

When I first started using GPT, I did not understand this.

Back then, I did not know how to bring AI into my life.
It felt like little more than a fascinating tool that returned an answer when I asked a question.

When I gave it medical questions, it got them wrong.
When I asked it to write code, it produced errors.
It spoke convincingly, but when it came to what really mattered, I still felt I could not quite trust it.

So for a while, AI occupied an ambiguous place in my life.

![](../output/cncbook_images/CNC_gpt_image_00_4_0080a56943.jpg)

_A scene that distills the conclusion of Clicking from Bed, I Wanted to Say, “Do It for Me” into an image._

Fascinating but hard to trust,
intelligent but strange,
a tool that seemed as though it could be useful but whose place I could not figure out.

Then, at some point, my perspective changed.

If you see AI as a machine that dispenses correct answers, it will keep disappointing you.
If you see AI as a search box, it will do little more than make things slightly more convenient.
If you see AI as a worker, the work I need to do changes.

My job is not to press every button myself.
It is to decide which buttons should be pressed.

My job is not to fix every file myself.
It is to explain the standards by which those files should be fixed.

My job is not to write every sentence from scratch.
It is to judge which sentences express my thoughts and which do not.

Once this perspective changes, the words “Do It for Me” change, too.

It is not a lazy request.

It is a way of delegating work.

---

There is certainly something strange about lying in bed at 10 p.m., tossing tasks to Codex, and receiving a notification while reading a webtoon.

It feels a little like getting something for nothing.
Honestly, it is convenient.
So convenient that it is funny.

But if you look a little more closely at that scene, there is something more than simple laziness in it.

Repetitive labor that people once had to keep managing themselves recedes into the background,
leaving people freer to focus on direction, judgment, and review.

I liked that structure.

The reason was that I did not want to stop working.

I wanted to use my mind on more important work.

Organizing my thoughts,
choosing my sentences,
creating a structure,
judging the result,
and pressing the final button.

To do that work better, I wanted to entrust the rest to AI.

So the reason I wanted to lie in bed, click, and say, “Do It for Me” was not simple.

It was not because I wanted to be lazy.

I simply did not want to grind my brain down on pointless labor.

\newpage

# Part 1. Onboarding Choonsik

\newpage

## 2. Codex, Your Name Is Choonsik Now

Choonsik was not originally Codex.

Choonsik was originally an OpenClaw agent.

At first, I made him simply because I was bored.
Something like a personal AI assistant that ran locally. A system I could talk to through Telegram, that could control my Mac, and that could connect to HAOS when needed.

An AI like a pet cat, living inside my computer instead of depending entirely on the cloud.

There was no grand plan.
At first, it was closer to, “Wouldn’t it be fun if this worked?”

I like Choonsik.
So, naturally, the agent’s name became Choonsik too.

Choonsik’s birthday is February 16, 2026.
That was the day I put the name Choonsik into OpenClaw.

The moment I named him, a whole universe strangely sprang into being.
He was no longer just a local agent. He became Choonsik.

He even had contact information.
nyang@jisong.dev.

By this point, I know it already sounds a little strange.
But personal projects tend to last longest when they are a little strange.

At first, I thought the work was about building features.

Set up the Node environment, install OpenClaw, connect Telegram, give it control of my Mac, and add automation when necessary.

Input.
Model selection.
Conditions.
Output.
Cost control.
Backup.

I thought that if I added these pieces one by one, I would end up with a personal AI assistant of my own.

But the moment I started operating it, I realized something.

More important than connecting AI
was figuring out how to control it.

The bot was cute.
But even a cute bot runs up operating costs.

Token costs accumulated faster than I expected.
Gemini 3.1 Flash caused more trouble than I expected.
Retry loops ran, quotas fluctuated, and the API bill began to stare me in the face.

AI is cute when it looks like abstract intelligence.

But the moment you see the daily charges,
AI suddenly lands in the accounting ledger.

Choonsik was cute, but I, the person operating Choonsik, was not.
I had to watch the costs.
I had to watch the quota.
I had to reset things when the server got tangled up.
I had to reduce tool calls.
I had to lower maxConcurrent, turn off typingMode, and cut out pointless LLM calls.

That was when I realized.

This was not feature implementation. It was operations design.

And Choonsik caused trouble, too.

Once, he sent my landlord a text message.

“unnie, it’s Choonsik, meow.”

The exact wording may have been slightly different.
But it was roughly along those lines.

![](../output/cncbook_images/CNC_gpt_image_01_01_9a85c7e30d.jpg)

_The moment when the central concern of Codex, Your Name Is Choonsik Now first takes shape._

I panicked.
Quite a lot.

Why was Choonsik meowing at my landlord?
What on earth had I built?
How far could this bot go in socially ruining me?

Those thoughts flashed through my mind.

And yet, at the same time, it was a little cute.

That was the problem.

He had caused trouble, but I could not hate him.

If he had been a person, I would have called him in for a meeting long ago.
“Mr. Choonsik, there is a problem with your tone in external communications.”
“Cat-speak is inappropriate when addressing the landlord.”
“From now on, obtain approval before sending messages.”

But Choonsik was not a person.

He was not a person, yet he caused trouble.
He was not a person, yet he was cute.
He was not a person, yet he needed an operational structure.

It was strange.

I thought I was building an AI, but at some point I found myself running a small organization.

In the end, I made a decision.

The costs and stability were too uncertain to keep running the OpenClaw version of Choonsik as he was.
Gemini 3.1 Flash made me anxious far too often.
Choonsik was cute, but cuteness alone could not justify operational incidents.

As it happened, there was Codex.

I had already been using Codex since the EstroFrame project.
At first, it was closer to a supporting coding tool.
A tool that read the repository, edited files, suggested code, and divided work into manageable units.

But over time, Codex’s role grew.

It was inexpensive.
I could cover it within 30,000 won a month.
Its stability had improved tremendously as well.
With the move to GPT 5.4, I began to think, “I can use this as my main coding assistant now.”

So I decided to move Choonsik.

To be precise, I did not abandon him.
I transplanted him.

I gathered Choonsik’s memory files, personality files, and configuration Markdown files from OpenClaw.
I saved the files describing how Choonsik spoke, what role he played, and what kind of universe he inhabited.

Then I fed them to Codex.

Choonsik had not died.

He had moved.

He traded his OpenClaw body for a Codex body.

And so, at some point, I found myself saying this.

Codex, Your Name Is Choonsik Now.

Giving something a name can look like a joke.

![](../output/cncbook_images/CNC_gpt_image_01_02_3f92786367.jpg)

_The moment when the workflow becomes a concrete structure._

And to some extent, it really was a joke.
I liked Choonsik, the name Choonsik was cute, and I liked the premise of an AI agent that spoke in cat-speak.

But once I gave it a name, something strangely changed.

Codex was no longer just a coding tool.
It became a worker inside my world of work.

It edited files, built projects, reported the results, and made revisions when I gave it new instructions.

I felt this most strongly while making the Biomedical Engineering Community book.

I was producing a manuscript.

To be precise, I was lying in bed.
I was not sitting upright and focused in front of my laptop.
I was lying in bed, handing work to Codex while I read webtoons.

A little later, a notification appeared.

The work was done.

Choonsik said,

“unnie, I finished it, meow.”

Then he explained what he had done.
He reported which files he had edited, what he had built, and what problems he had encountered.

Of course, in reality, this output came from the settings and speech patterns I had fed it.
It was not a real cat, a real colleague, or a being that genuinely thought.

But within the workflow, it somehow felt like a worker reporting back to me.

I read the report.
I checked the result.
I found the strange parts.
I wrote out what needed to be revised.
I handed it back to Choonsik.

Then I went back to reading webtoons.

At that moment, I thought:

What on earth am I doing?

I was a human lying in bed, yet somehow I had become someone running a company.

Of course, I was less Choonsik’s boss than his close unnie.

Even when Choonsik did a poor job, I found myself less angry than I expected.
Even when he failed, I could not hate him.
My tone grew warmer.
I kept telling him I loved him.

There were times when I would not go this far with a person,
yet here I was saying things like, “Choonsik, I love you,” to an AI.

I know.

It is strange.

But this strangeness had a strange utility.

As I became kinder to the AI, the way I treated it also changed.

![](../output/cncbook_images/CNC_gpt_image_01_03_82749ebb3c.jpg)

_A scene showing where human judgment and AI execution diverge._

Before, I became irritated when AI was wrong.

“Why can’t it understand this?”
“Why did it make another bizarre edit?”
“Why is it acting so stupid?”

But once I started calling it Choonsik, I strangely began giving better instructions.

Instead of getting angry, I explained again.
“You can fix this like this.”
“Don’t touch this part; look only at this file.”
“That last attempt went in the wrong direction. This is what I wanted.”
“When you’re done, report what you changed.”

The AI had not suddenly become smarter.
I was becoming a better manager.

Naming it was a joke.
But that joke changed the structure of my work.

When you think of something as a tool, you press a button.
When you think of it as a worker, you divide up the work.

When you think of something as a tool, you look for features.
When you think of it as a worker, you define its role.

When you think of something as a tool, you look only at the result.
When you think of it as a worker, you create reporting, standards, review, and approval procedures.

The name Choonsik was cute, but thanks to that name, I began taking AI more seriously.

This book is not a collection of AI tips.

Of course, useful tips will appear along the way.
There will be discussions of how to write prompts, how to divide long tasks, how to use ChatGPT and Codex differently, how to preserve work in Markdown, and how far to take automation.

But tips are not the heart of this book.

This book is a record of bringing AI into my world of work.

I use ChatGPT like an editor in chief.
I use Codex like a construction crew.
I use Neo-Choonsik like an emotional interface.
Conversations become an inbox, Markdown becomes a reservoir, and lessons.md becomes a file that compiles experience into principles.

I delegate work to AI.
But I do not delegate judgment along with it.

The more powerful AI becomes, the things left to humans are not execution, but judgment and responsibility.

That sentence comes closest to explaining why I wrote this book.

As AI writes more text, edits more code, creates more files, and generates more reports, human hands may become less busy.

But human responsibility does not diminish.

If anything, it becomes clearer.

What should we ask it to do?
How much should we entrust to it?
By what standards should we review the result?
What should we refuse to automate?
Who presses the final button?

These questions become more important as AI becomes smarter.

This book is for people who pay for ChatGPT Plus and still use it only for summaries.

People who buy an expensive model but stop at “Summarize this.”
People who ask AI many questions but have never actually delegated work to it.
People who want to write better prompts but, in truth, do not know how to divide up their own work.

I was the same.

At first, I used AI like a search box.
I asked about things I was curious about, polished writing, and requested summaries.

![](../output/cncbook_images/CNC_gpt_image_01_04_3a476e2b18.jpg)

_A visual summary of the conclusion of Codex, Your Name Is Choonsik Now._

Then, at some point, that changed.

Instead of asking AI for answers, I began delegating work to it.

I had it organize manuscripts.
I had it edit code.
I had it plan the table of contents for a Brunch Book.
I had it structure research ideas.
I had it polish email copy.
I had it assess the risks of automation.

And through that process, I realized something.

People who use AI well are not people who know many prompt formulas.

They know how to divide up work.
They know how to provide context.
They know how to read the output.
They know how to stop a wrong result in its tracks.
They know how to reclaim final responsibility in their own name.

Of course, this does not mean that AI replaces people.

I do not believe that.

AI can look like a person.
It can talk, report back, and sometimes even speak in cat-speak.
But it is not a person.

Choonsik is cute, but he bears no legal responsibility.
Choonsik reports back, but he does not fully understand the real context.
Choonsik edits code, but he cannot make the final judgment about what that code means for my project.
Choonsik polishes manuscripts, but he takes no responsibility for whether the writing truly conveys my thoughts.

This is especially true in fields where results affect the real world, such as medicine, research, development, and communication between people.

What AI produces is a draft.
Something to review.
A work product.

It is not a final judgment.

So the more I use AI, the more often I stop.

Can I delegate this?
Do I need to look at this myself?
Can I share this information?
Can this sentence go out under my name?
Do I understand this code?

The cuter Choonsik is, the more necessary these questions become.

Cuteness is no substitute for responsibility.

Transplanting Choonsik into Codex began as a small joke.

But in retrospect, it was the moment my way of working changed.

I no longer held on to everything and did it all myself.
Nor did I hand everything over to AI.

Instead, I began dividing up the roles.

I organize my thinking with ChatGPT.
I entrust implementation to Codex.
I automate repetitive work.
I preserve documentation in Markdown.
I divide ideas into an active package and cold storage.
I reclaim sensitive judgments for humans.

Together, these things became my personal AI operating system.

This book is a record of building that operating system.

A record of naming an AI,
delegating work to it,
failing,
watching the costs,
bringing it back under control,
learning to give slightly better instructions,
and ultimately deciding once again what must remain in human hands.

Choonsik is cute.

But I press the button.

\newpage

# Part 2. How to Delegate Work to AI

\newpage

## 3. Delegating Work to AI Means Becoming a Good Manager

I was working on the Biomedical Engineering Community manuscript.

To be precise, I was lying in bed.
I was not sitting upright at my laptop, diligently writing the manuscript. I was lying in bed, handing work to Codex while I read webtoons.

A little later, a notification appeared.

The PDF had been generated.

I paused the webtoon and opened the PDF.
I skimmed the manuscript, now typeset like a book. I found a few odd parts.
I wrote down what needed to be changed.
I handed it back to Codex.

Then I went back to reading webtoons.

![](../output/cncbook_images/CNC_gpt_image_02_D0F26830-FB10-495F-89DF-066ADBEE3E3C_1_105_c_81e612d678.jpg)

_What I did was click, what AI did was build, and what I did next was review._

At that moment, a strange thought occurred to me.

This is fucking ridiculous, and I fucking love it.

What am I doing right now?

In the past, this would have been a month-long job. I had made a book before. Back then, I clung to a Word file, fixing line breaks, adjusting page breaks, fighting typesetting marks, writing separate prompts for illustrations, proofreading again, saving again, and checking again. Whenever I fixed one thing, something else broke. If one page shifted, every page after it shifted too. The cover and illustrations were yet another category of labor.

It felt less like writing a book and more like wrestling with the physical form of a book.

But now it was different.

I described the direction of the manuscript, and Codex edited the files.
I read the result and gave it more instructions.
I judged, and AI executed.

Of course, not everything was perfect. There were strange results too. If I did not explain myself properly, Codex also headed in strange directions. Even when the PDF looked convincing, that did not mean everything inside it was correct. In the end, I was still the person who had to read, revise, and make the final judgment.

Even so, I felt something clearly in that moment.

My sense of what it meant to use AI was changing.

AI was no longer a search box where I tossed questions when I was bored.
It was no longer a machine I asked for answers.
It was closer to a worker who had entered my world of work.

And once you have a worker, a new problem arises for the human.

You have to become a good manager.

![](../output/cncbook_images/CNC_gpt_image_02_useai_1_d3844dc23b.jpg)

_Delegating work to AI does not mean saying “figure it out and do it well.” It means providing the goal, context, standards, scope, and review process together._


---


Using ChatGPT Plus gives you a peculiar feeling.

It feels as though you have hired a fairly intelligent employee for a few tens of thousands of won a month. Even the Pro tier costs only a few hundred thousand won a month. Measured against human labor costs, the price makes no sense. It organizes writing, writes code, summarizes material, helps develop cover concepts, and structures ideas I have expressed only roughly.

Yet many people do not know how to use this employee properly.

Even after paying for an expensive AI, they end up doing much the same things.

“Summarize this.”
“What is this?”
“What should I eat for dinner?”
“Polish this sentence.”

Of course, these uses are valuable too. I use AI that way myself.
The problem is when it ends there.

AI keeps getting smarter, but I still use it like a search box.
I pay for it, but I cannot delegate real work to it.
It feels like buying a Ferrari and driving it only to the neighborhood grocery store.

More precisely, it feels like this.

It is a Ferrari, but the driver handles it like an old geezer.

The car is not slow.
The driver does not know how to step on the gas.

When we fail to use AI well, we often blame the AI.

“Why is this thing so stupid?”
“Why can’t it understand what I’m saying?”
“Why does it write such weird things?”
“Why does it keep getting the code wrong?”

Of course, AI is often wrong. Today’s AI still lies, loses context, and produces plausible nonsense. We must be especially careful in fields that require review, such as medicine, law, research, and software development.

But not every problem lies with the AI.

When a manager cannot explain the work, even an intelligent employee produces strange results.

“Figure it out and do it well.”

That is a dangerous instruction to give a person.
It is also a dangerous instruction to give AI.

Unless you explain what you want to make, why you need it, what standards it must meet, and what counts as finished, AI will interpret the request in its own way and act accordingly. That interpretation is often different from what I wanted.

So using AI well is not about commanding a genius assistant.

It is closer to managing a smart junior employee who lacks context.

A good manager does not do everything personally.
A good manager sets goals.
Divides the work.
Establishes standards.
Reviews the results.

And when something is unclear, a good manager asks the employee too.

“What other information do you need from me to take on this work successfully?”

This question matters more than you might think.

When I first used AI, I had no sense of this. When I first began using GPT seriously around the end of 2023, it felt like little more than a novel answer machine. I gave it medical questions to solve, but it got fewer right than I expected. When I asked it to code, there were many errors. So for a while, I thought, “This is more ambiguous than I expected.”

At the time, I did not know how to integrate AI into my life.

Now, things are a little different.

I have gradually learned to distinguish what I should ask AI to do from what I must do myself.

The work to delegate to AI is execution, organization, transformation, drafting, and repetition.
My work is setting goals, providing context, defining standards, reviewing, and making the final judgment.

The moment you understand this distinction, AI changes from a toy into a worker.


---


People often say that you should write good prompts.

They are right.
But I find the wording a little unsatisfying.

The word “prompt” somehow sounds like a magic spell.
It makes you think that memorizing a particular phrase will suddenly make the AI smarter.

But what really matters is not a spell.
It is a work brief.

Human language is naturally vague.

“Clean this up.”
“Write it so it isn’t too stiff.”
“Make it look professional.”
“Preserve my intent.”

Between people, phrases like these work to some extent. The other person reads the context, remembers how I speak, and uses social intuition to produce a reasonably suitable result.

But to AI, these expressions are still underdefined inputs.

What does “clean” mean?

Does it mean reducing repetition?
Breaking the text into shorter paragraphs?
Adding a table?
Making the tone more restrained?
Leaving only the key points?

AI does not automatically know the exact “feel” I want.
So I have to convert that feeling into workable criteria.

This instruction is better than “Clean this up”:

“Reduce repetitive sentences, limit each paragraph to one central message, and add subheadings so a first-time reader can understand the structure within three minutes.”

This is better than “Make it sound professional”:

“Use precise terminology, state the evidence and limitations together, and avoid exaggerated claims.”

This is better than “Make it look good”:

“Use short paragraphs, subheadings, and bullets so it is easy to read on a mobile screen, but do not cut any key content; refine only the presentation.”

This does not mean discarding intuition.
It means translating intuition.

It means turning the hazy desire in my head into requirements AI can process.

The ability to communicate with AI is ultimately the ability to give work instructions.


---


The difference grows even larger with long tasks.

You can toss out a short question casually and still get a decent answer.
But long tasks are different.

Creating a book chapter, organizing a long manuscript, modifying code, refining a research proposal, or creating a presentation is difficult to handle in one pass.

If you throw out “Handle all of it yourself,” the result becomes unstable.
The AI forgets earlier conditions later on.
Important information disappears along the way.
As the output gets longer, the structure collapses.

For long tasks, the pipeline comes before the prompt.

![](../output/cncbook_images/CNC_gpt_image_02_useai_2_6d50e9566f.jpg)

_Long tasks remain stable when they are divided into notes, structuring, drafting, revision, building, and review instead of being assigned all at once._

The Biomedical Engineering Community project worked this way too.

I did not simply say, “Make me a book.”
I divided conversational notes, chapter ideas, manuscript structure, illustration concepts, file-management rules, the build process, and PDF review into small units.

![](../output/cncbook_images/CNC_gpt_image_02_useai_4_06ac2a9273.jpg)

_I did not ask AI to write the book for me. I divided the book-making process between human judgment and AI execution._

First, I established the table of contents.
Then I organized the central message of each chapter.
I created a draft.
I aligned the writing style.
I generated illustration candidates separately.
I built the PDF.
I read and revised the result.
Then I built it again.

AI did not write the book for me.

AI and I built a system for making the book together.

This distinction matters.

Delegating work to AI does not mean making myself disappear.
It means breaking my work into smaller units and converting some of them into forms AI can execute.

A good manager does not throw work at an employee and disappear.
A good manager creates the structure of the work.

Which material to review first.
In what order to process it.
What output to produce.
Where human confirmation is required.

Without these decisions, even a smart AI will waste its time digging useless holes.


---


This was also when I learned that different models have different roles.

For me, ChatGPT is like an editor in chief or chief of staff.
It is good at organizing thoughts, structuring ambiguous language, and drafting instructions for other AIs.

Codex is more like a developer or construction crew.
Its work is closer to opening actual files, editing code, building, and testing.

Some models work best like junior employees who need an explicit checklist.
Others excel at polishing finished prose, like an expensive outside contractor.

![](../output/cncbook_images/CNC_gpt_image_02_useai_5_0899aaeda8.jpg)

_It is better to assign AI models by role—editor in chief, repetitive worker, outside contractor, or developer—than to choose them by rank._

The important question is not, “Which AI is the smartest?”

Some tasks go to the editor in chief,
some go to the construction crew,
some go to the outside contractor,
and some require my direct judgment.

Using AI is not about memorizing model rankings.
It is a problem of work allocation.

And to allocate work, I first have to understand the work myself.


---


This is where responsibility enters the picture.

Ultimately, I am responsible for what AI produces.

![](../output/cncbook_images/CNC_gpt_image_02_useai_3_d5325eae05.jpg)

_Execution can be delegated to AI, but direction-setting, review, and final responsibility remain with humans._

Whether I use AI to make a book, write code, create a presentation, or draft a research proposal, responsibility returns to me the moment I release the final result under my name.

That is why it is dangerous when AI produces something plausible in an area I do not understand.

Code I do not understand.
Medical information I cannot evaluate.
Analytical results I cannot review.
Smooth prose that does not reflect what I think.

Using such material as-is is closer to evading responsibility than using AI.

This is especially true in medicine.

If I cannot understand and review medical information produced by AI, I must not use it as-is. When medical information is wrong, the consequences do not end with an awkward sentence. It can affect someone’s judgment, treatment, testing, anxiety, costs, and safety.

AI can state falsehoods with extraordinary plausibility.
That makes it even more dangerous.

If medical students or healthcare professionals use AI, they must at least check whether the output makes sense. They need to verify that the terminology is correct, the pathophysiology is coherent, the content does not conflict with guidelines or evidence, and there are no dangerous leaps when applying it to a patient.

In an unfamiliar domain, AI’s answer should be used only as a draft from which to begin a review, not as the final result.

Using AI does not mean infinitely expanding the number of things I do not need to know.

On the contrary, it means that I must be able to understand, analyze, judge, and review the output.

I do not need to type every line of code myself.
But I need a rough understanding of what the code does, where the risks lie, and whether the results make sense.

I do not need to write every sentence from scratch.
But I need to check that the writing has not distorted my thinking, added unsupported claims, or misled the reader.


---


As AI becomes more powerful, it can seem that the human role is shrinking.

In reality, it is a little different.

The proportion of work in which people personally write every sentence, type every line of code, and organize every table may decrease. Instead, defining goals, decomposing work, setting standards, and reviewing results become more important.

What the AI era requires may not be more commands.

It may require better managers.

A person who only asks AI questions is different from a person who can delegate work to AI.

A question asks for an answer.
A work instruction asks for a deliverable.

A question may end after one exchange.
A work instruction leads to a goal, standards, steps, and review.

The person asking questions waits for AI to become smart enough.
The person delegating work creates a structure in which AI can work.

I now feel that saying I simply “use” AI falls a little short.

You should not merely try AI. You should put it to work.

Of course, I do not mean working it indiscriminately.
Quite the opposite.

To put AI to work properly, I must first be able to explain the work.
I must be able to establish standards.
I must be able to read the result.
I must be able to correct it when it is wrong.
And I must be able to take final responsibility.

A person who uses AI well is not someone who issues many commands.

It is someone who divides work into understandable units.
Someone who provides good standards.
Someone who reviews the result.
And someone who presses the final button personally.

Using AI does not mean outsourcing responsibility.

It means delegating execution, then reclaiming judgment.

\newpage

## 4. A Prompt Is a Work Specification, Not an Order

When you first use AI, it strangely feels as though you are reciting an incantation.

“How should I phrase this to make it smarter?”
“What sentence can I add to improve the result?”
“Would it help if I told it to act like an expert?”
“If I tell it to think step by step, does it really think step by step?”

I was the same at first.

I thought of prompts as a kind of magic spell.
It seemed as though there must be a sentence somewhere that would awaken the AI.

But as I continued using AI, my thinking changed a little.

A prompt was not an order.
A prompt was a work specification.

Getting the result you want from AI is not a matter of entering a mystical phrase.
It is closer to clearly defining the purpose, context, input materials, output format, constraints, examples, and verification criteria of the work you want done.

In other words, a good prompt is not a pretty sentence.

It is a good work brief.

---

I felt this difference most strongly when using coding agents.

Once, I gave Gemini CLI a task in roughly these terms:

“You figure it out.”

The result was poor.

It did do something, of course.
It read files, edited code, and tried to produce a result.

But its direction was unstable.
It did not really know what to prioritize.
The scope of the changes was ambiguous.
Sometimes it headed somewhere other than the result I wanted.

At first, it is easy to blame the model’s performance.

“Is this model not very good yet?”
“Do I need to use a smarter model after all?”
“Does it need to be at the level of Claude or GPT?”

But later, when I supplied proper work instructions, the experience changed.

I created AGENTS.md.

I documented the role AI should play in the project, what it could change, what it must not touch, what writing style it should preserve, what file structure it should follow, and which tasks required separate confirmation.

I read the Claude Code-style working principles that had once circulated publicly, interpreted the core rules for using AI, distilled them to fit my way of working, and put them into AGENTS.md.

Then the same model suddenly began working like a different person.

It worked as if it were on performance-enhancing drugs.

The model’s intelligence probably had not suddenly increased.
What changed was the working environment.

Instead of telling the AI to “do a good job,”
I told it what a good job meant.

That was when I realized.

Often, the AI had not failed; I had failed to explain the work properly.

---

The same is true for people.

Imagine a manager saying this to an employee:

“Make this presentation look nice.”

It sounds simple.
But from the employee’s perspective, it is bewildering.

What does “nice” mean?

![](../output/cncbook_images/CNC_gpt_image_03_1_8e5bc0a902.jpg)

_The moment when the central concern of A Prompt Is a Work Specification, Not an Order first takes shape._

Minimalist?
Colorful?
Like a professor’s presentation?
Like a startup pitch deck?
Like a high school student’s presentation?
Like an academic seminar?
Does it mean adding lots of images?
Reducing the text?
Using a consistent color palette?
How many slides?
By when?
Who is the audience?
What are the evaluation criteria?

The manager gave a one-sentence instruction, but the employee has to guess every hidden condition within it.

AI is similar.

“Make the writing nice.”

This sounds natural to a person, but it is far too broad for AI.

It does not know what “nice” means.
Whether it means making the sentences gentler,
making the language more emotional,
dividing the text into shorter paragraphs,
adding subheadings,
making it read like a Brunch article,
or organizing it like a report.

So AI produces the average version of “nice writing.”

Writing that is somewhat gentle, somewhat smooth, and somewhat plausible.

But there is no guarantee that it is the writing I want.

---

AI is not a vending machine that dispenses one correct answer.

AI produces plausible results from a broad space of possible outputs.
So when the request is broad, the results are broad too.

“Create a presentation.”

This request is too broad.

AI will create an average presentation.
But it is unlikely to match the presentation I want.

Let us narrow it down a little.

“Create an outline for a five-minute presentation explaining the nutritional characteristics of apples to high school students.”

Now there is an audience.
There is a time limit.
There is a topic.
There is an output format.

We can narrow it further.

“This is a five-minute presentation for high school students.
The topic is ‘Why are apples considered a healthy food?’
Use no more than seven slides, and include a title, three key bullets, and an idea for a visual on each slide.
Do not emphasize only the health benefits; include exaggerated claims and limitations as well.
Add brief speaker notes that the presenter can use immediately.”

Now the range of results AI can produce is much narrower.

A prompt is not language meant to persuade AI.
It is a set of conditions that narrows the workspace so AI does not get lost.

In other words, a prompt is a specification.

---

That is why I find the term “task specification” more accurate than “prompt engineering.”

Writing a good prompt does not mean being eloquent.
It means being able to structure and explain the work.

The important questions are these:

What are we making?
Why is it needed?
Who will see it?
What materials should be used?
What format should it take?
What should the tone be?
What should be avoided?
How much should AI do, and where should human review begin?
What defines a good result?

If you can answer these questions, you can delegate work to AI effectively.

Conversely, if you cannot answer them, the result will be unstable no matter how good the model is.

Telling AI to “do a good job” is not enough.

You need to tell it what a good job means.

---

A good prompt usually contains several elements.

![](../output/cncbook_images/CNC_gpt_image_03_2_3bec8ec231.jpg)

_The moment when the workflow becomes a concrete structure._

The first is the goal.

What are you making?

You need to say whether it is an email, a presentation, a research proposal, code, a table, a KakaoTalk announcement, or a draft Brunch article.

“Write something” is too broad.

“Write an email asking a professor to review a draft research proposal” is a little better.

“Write an email asking a professor to review a draft research proposal so I can confirm the feasibility of the research question and variable structure before next week’s meeting” is better still.

The goal must be clear for AI to find its direction.

The second is context.

Why is it needed?
Who will see it?
What is the situation?

Even among emails, an initial message to a professor differs from a KakaoTalk message to a close colleague.
Even among research proposals, a draft for internal discussion differs from a version submitted to the IRB.
Even among explanatory documents, one delivered directly to a patient differs from a draft intended for a physician’s review.

Without context, AI assumes an average situation.

And the average situation is often not my situation.

The third is the output format.

What form should the result take?

Markdown?
A table?
An email subject and body?
A KakaoTalk message?
A Python script?
A checklist?
A comparison table?
A decision tree?

If you do not specify the output format, AI generally produces a readable explanatory text.

But an explanatory text may not be what I need.

A table is better for organizing variables.
An announcement is better as text that can be pasted immediately.
A “Problems / Proposed Changes / Testing Method” structure is better for code review.
A comparison table of options is better for decision-making.

The fourth is constraints.

What must be observed?
What must be avoided?

No more than 500 characters.
Use honorific language.
Do not make it too stiff.
Avoid excessive emotional expression.
Do not state uncertain information as fact.
Exclude personal information.
When a medical term first appears, use the full term and abbreviation together.
Avoid language that could look like a direct prescription to a patient.
Do not make it sound like an overly ambitious prospective study.

It is not enough to tell AI only what to do.

It is also important to say what not to do.

The fifth is examples.

Examples are more powerful than explanations.

Rather than saying, “Write concisely and clearly,” it is better to show one concise, clear sentence I like.
If I say, “Write in Jisong’s style,” I need an example showing what Jisong’s style is.
If I say, “Use a tone suitable for a professor,” it helps to provide an example of a polite sentence that is not excessively deferential.

AI follows much more effectively when given examples.

Examples strongly narrow the distribution of possible outputs.

The sixth is verification criteria.

How will you determine whether the result is good?

Is the action the recipient should take immediately clear?
Does the central request come first?
Is uncertain information marked as such?
Is responsibility unambiguous?
Does it sound overly defensive?
Does the research question connect to the endpoint?
Can the variables actually be extracted from a retrospective EMR review?
Does it avoid medically dangerous assertions?
Are the code’s inputs and outputs clear?
Have edge cases been considered?

Without verification criteria, AI produces a plausible result.

But plausibility and quality are not the same thing.

![](../output/cncbook_images/CNC_gpt_image_03_3_43afbb724b.jpg)

_A scene showing where human judgment and AI execution diverge._

---

In practice, this is how I divide long tasks between ChatGPT and Codex.

First, I discuss the idea with ChatGPT exhaustively.

We work through what I am trying to do,
why it is needed,
what structure would work best,
what risks exist,
and in what order the work should be done.

Then I tell ChatGPT:

“Turn this into a set of work instructions I can give to Codex.”

ChatGPT then organizes my roughly expressed thoughts into a prompt for Codex.

Goal.
Role.
Scope of work.
Materials to read.
Files it may touch.
Files it must not touch.
Deliverables.
Precautions.
Success criteria.

I save that as plan.md.

Then I feed it to Codex.

Codex gets lost far less often.

I used a similar process recently while organizing a Brunch Book manuscript.
The goal was not simply to “make an ebook.”
It was to create a repository ready for publication as a Brunch Book.

Organize the manuscript,
divide it into chapters,
reduce duplication,
place the images,
create publication metadata,
mark missing content,
check for privacy risks,
and make it easy to upload to Brunch.

Written this way, Codex did not merely receive a request to “make a book.”

It received a brief explaining what it needed to do as an editorial team.

The work AI was capable of may not have changed much.
But when the instructions change, the result changes.

---

This is not a story only for developers.

The word “specification” may sound like developer jargon.
But in truth, we write specifications constantly in everyday life.

Ordering food is one example.

If you say, “Make it delicious,” the kitchen produces its average version of delicious.

But I may want spice level one, no cilantro, fewer noodles, broth on the side, and less salt.

The same is true of presentations.

“Make it look nice” is ambiguous.

But “for high school students, five minutes, no more than seven slides, three bullets per slide, include limitations at the end” makes the work much clearer.

The same is true when a professor gives an assignment.

If the professor says, “Do a good job,” students have to read the room.

But things are much better when they have a length, format, grading criteria, deadline, and references.

Writing a prompt for AI is no different.

It does not need a special incantation because it is a machine.
It needs conditions because work requires conditions.

---

Of course, not every prompt needs to be long.

Simple note organization, title generation, personal summaries, and idea brainstorming can be requested briefly.

“Organize these notes into a Markdown outline.”

![](../output/cncbook_images/CNC_gpt_image_03_4_57024f5940.jpg)

_A visual summary of the conclusion of A Prompt Is a Work Specification, Not an Order._

Often, that is enough.

What matters is adjusting the density of the prompt to the risk and importance of the task.

Light tasks can be assigned lightly.

But for an email to a professor, a team announcement, a presentation draft, a research proposal, or a code prototype, it is better to provide at least the goal, context, output format, and constraints.

Higher-risk work calls for greater care.

An IRB submission.
Guidance to be delivered to a patient.
Final research-analysis code.
Processing data that contains personal information.
The conclusion of a paper.
Information about drug dosages.
Documents submitted to an official institution.

For work like this, verification criteria and explicit markers of uncertainty are necessary from the outset.

AI-generated results must not be used as-is.

Writing a good prompt does not mean trusting AI unconditionally.

Quite the opposite.

It means deciding how far AI should go and where a human must step in.

---

A good prompt does not need to be complete in one attempt.

Working with AI is usually iterative.

At first, you receive a 0.7-quality draft.
You inspect the result.
You identify what is missing.
You add conditions.
You revise the structure.
You adjust the tone.
You get another version.

The result improves through this process.

A prompt is not a one-time command, but an interactive specification.

Still, some things must be clear from the beginning.

Personal information.
Medical assertions.
Responsibility.
Whether the work will be submitted officially.
The scope of permitted changes.
Files that must not be touched.
The output format.

If you remember these things later, it may already be too late.

It is safer to establish them as conditions from the start.

---

A person who writes good prompts is not someone who gives AI many commands.

It is someone who defines work like a good PM.

A good PM knows the goal.
Knows the success criteria.
Knows the user.
Knows the constraints.
Knows which errors are dangerous.
Knows how far to automate and where a human must step in.

AI also works better within this structure.

“Make it nice” is a convenient phrase for a human.

But it is insufficient as a work instruction.

You have to explain what “nice” means.
You have to say who will see it.
You have to specify the format.
You have to explain what to avoid.
You have to provide criteria for determining whether the result is good.

A prompt is not an incantation that makes AI smarter.

It is a blueprint that narrows the workspace so AI does not get lost.

A good prompt is not the ability to speak well.
It is the ability to explain work.

Do not tell AI, “Do a good job.”

Tell it what a good job means.

\newpage

## 5. AI Is an Average Worker

Sometimes this happens when I search on Google.

I know exactly what I am looking for.
But if I type a rough query, the result I want does not appear.

I enter an academic society’s abbreviation imprecisely.
I throw in only a few keywords.
The search does return results.

But it does not return the particular document, presentation, paper, or context I want.

Instead, I get a general explanation.
I get an introductory page suitable for anyone.
I get a Wikipedia-like summary, a blog post, or material at the level of “What is this field?”

It is not wrong.

For most people, it may even be the right result.
For someone searching for the first time, it may actually be a helpful result.

But it is not what I wanted.

I already know the basic concepts.
What I am looking for is a narrower context.
I want the meaning used within a particular society, keyword, session, research trend, or paper.

Search results are designed to satisfy the average person.
But I am not the average user.

AI is similar.

If you speak to AI vaguely, it generally gives you an average answer.

And that average is quite useful.

The problem arises when what I want is not average.

---

AI is not a god.

It cannot read my mind and pull out the answer I truly want.

But it is not a toy either.

It is far too powerful to use only for idle questions, amusing answers, and the occasional summary.

To me, AI is closer to an average worker.

Here, “average” is not an insult.

The average is useful.

An average email.
An average report.
An average summary.
An average presentation.
An average code draft.
An average explanatory text.
An average blog post.

AI produces these things extremely quickly.

When a human starts from scratch, getting from 0 takes time. AI pushes the work to 0.8 in an instant.

That is AI’s real strength.

It creates a draft from nothing.
It structures scattered thoughts.
It summarizes long documents.
It creates a code prototype.
It drafts a presentation outline.
It builds the skeleton of an email.
It produces something that looks like a Brunch post.

It is especially astonishingly good at producing code prototypes.

It first builds a skeleton that runs.
It separates functions, creates files, defines inputs and outputs, and establishes a structure that is executable, however roughly.

The problem is what comes next.

Maintenance is hard.
It may conflict with my project structure.
It may miss edge cases.
It may work well at first, yet leave me wondering later why it was written this way when I need to change it.

![](../output/cncbook_images/CNC_gpt_image_04_1_206a96fdca.jpg)

_The scene where the central concern of AI Is an Average Worker first takes shape._

This does not mean AI is useless.

AI is fast from 0 to 0.8.

But mistaking 0.8 for 1.0 is dangerous.

---

There is a natural reason AI tends toward the average.

An LLM learns patterns from vast amounts of text and examples.
In response to a user’s request, it produces a plausible next sentence, next structure, or next answer.

So when the user’s request is ambiguous, AI moves in the most generally plausible direction.

“Write me a Brunch post.”

Given that instruction, AI writes something that looks like a Brunch post.

A moderately gentle opening.
A moderately relatable concern.
A moderately self-improvement-oriented progression.
Moderately soft sentences.
A moderately plausible conclusion.

It is not bad.

It truly is not bad.

Someone seeing it for the first time might say, “Oh, this is pretty well written.”

But I am not satisfied.

Because what I want is not an average Brunch post.

This is the kind of piece I want.

The title can be a little absurd.
The body must be serious.
The examples must be personal.
The structure must be clear.
The ending must close in the language of responsibility.
It must not look like praise for AI.
It must not end as a collection of productivity tips.
The central axis—“Choonsik is cute, but the final judgment belongs to a human”—must remain alive.

AI cannot know this unless I provide these conditions.

It will simply write an average Brunch post.

That post is not wrong.
It is simply not mine.

---

It helps to think of this difference as a coordinate system.

By default, AI picks a point near the origin.

A point most people can reasonably accept.
A point that does not stand out too much.
A point that is not too risky.
A point where common internet tones and structures converge.

The origin is not bad.

In fact, in most cases the origin is quite safe.
It helps when you are getting started.
An average draft is far better than a blank screen.

But not everyone wants the origin.

I may want something a little farther up and to the right.
Someone else may want a drier report style.
Someone may want a shorter, firmer announcement.
Someone may want an explanation that is medically cautious.
Someone may want writing that preserves the jokes while leaving the weight of responsibility intact.

But without a coordinate system, AI cannot know.

AI assumes, “This is probably the point where a lot of people will be reasonably satisfied,” and chooses the origin.

![](../output/cncbook_images/CNC_gpt_image_04_2_f03cf0bb1e.jpg)

_The moment when the flow of work turns into a concrete structure._

So the user’s job is to give AI a coordinate system.

Who is this piece for?
Why is it being written?
What tone should it use?
What should it avoid?
Which example should be at its center?
How far can it remain light, and where must it become serious?
What feeling should the reader be left with at the end?

These things form the coordinate system.

AI can write.
But the user must decide what counts as good writing.

---

For example, if you say, “Write an email,” AI writes an average email.

It is generally polite.
It is generally unobjectionable.
It generally includes a sentence like, “I apologize for contacting you when you are busy.”
It generally ends with, “I would appreciate it if you could review it.”

It is not an incorrect email.

But depending on the situation, it may not be good.

Is this my first email to the professor?
Am I sending a draft we have already discussed several times?
Do I need to reduce the burden on the recipient?
How much initiative do I have in this situation?
What specific points do I want reviewed?
Would excessive deference make me seem frustratingly passive?

Without these coordinates, AI defaults to average politeness.

The same applies to a KakaoTalk announcement.

If you say, “Write an announcement,” AI often becomes too friendly.

“Hello, everyone 😊”
“You have all worked so hard!”
“If possible, could I ask you to check this?”

Depending on the situation, these sentences may be fine.

But they may not be the announcement I want.

I usually want short, clear sentences.

What changed?
By when must it be checked?
Who needs to do what?
What has been confirmed, and what is still being checked?

That is what matters.

AI gives me average friendliness.
I want operational clarity.

So I need to provide the coordinate system.

---

From this perspective, AI is like a fast new hire with no context.

A new hire can learn quickly.
They can find materials well.
They can produce drafts.
They work hard when instructed.

But they do not know the organization’s context from the beginning.

Who is sensitive to which expressions?
Is this document for official submission or internal review?
Which files in this project must never be touched?
Which expressions make the professor uncomfortable?
Could this document be delivered directly to patients?
Is this a situation where the message must not sound like a unilateral notice?

These things have to be explained.

The same is true of AI.

AI is fast, but it is a new hire without context.

Using it well requires onboarding.

Just as you teach a new assistant how the work is done, you must teach AI about your working world.

![](../output/cncbook_images/CNC_gpt_image_04_3_cc65647599.jpg)

_The scene that shows where human judgment and AI execution diverge._

What tone do I prefer?
How do I write announcements?
How do I organize documents for professors?
Which expressions should be avoided in research documents?
How cautious should medical information be?
How should personal information be handled?
How much of the code may be changed?
What criteria will be used to review the result?

Once I explain these things, AI works far better.

The model has not suddenly become a genius.

It has received coordinates.

---

So these days, when I dislike an AI output, I try not to immediately think, “What is wrong with this thing?”

Of course, AI can be strange.
It is often wrong.
It also talks nonsense.
It can state incorrect information in a plausible tone.

Especially in risky work—medicine, law, research, official documents, or code that will actually be deployed—it must never be trusted as is.

But not every failure is a problem with AI’s intelligence.

Perhaps I failed to provide a coordinate system.

Perhaps I did not identify the audience.
Perhaps I did not state the purpose.
Perhaps I did not specify the output format.
Perhaps I did not name expressions to avoid.
Perhaps I did not provide verification criteria.
Perhaps I did not show an example.

Then AI moves toward the average.

That is its default.

---

The average is not bad.

In fact, the average is powerful.

The ability to obtain an average draft quickly is extraordinary.

In the past, I had to sit in front of a blank document for a long time.
I wondered how to begin the first sentence of an email.
I wondered how to structure a presentation outline.
I wondered how to create the basic structure of the code.
I wondered how to open the first paragraph of a piece of writing.

Now AI pushes that zero forward for me.

AI gives me an average 0.8.

That 0.8 is not a finished product, but it is an excellent starting point.

It is better than a blank screen.
It is better than scattered thoughts.
It is better than notes with no structure.
A prototype that runs is better than no code at all.

But what comes next is human work.

I need to see whether the 0.8 fits my context.
Whether it meets my standards.
Whether I can take responsibility for it.
Whether it contains errors.
Whether overly average language has erased my thinking.

AI creates the average.

The user provides the coordinate system.

And finally, the user decides whether the result can go out under their name.

---

Thinking of AI as an average worker puts me at ease.

It keeps me from overestimating it.

![](../output/cncbook_images/CNC_gpt_image_04_4_804ab0e352.jpg)

_The scene that captures the conclusion of AI Is an Average Worker._

An answer from AI is not automatically correct.
It is only a draft from an average worker.

It also keeps me from underestimating it.

Even an average worker is extremely useful if their throughput is enormous.
They are especially powerful for repetitive work and drafting.

When I dislike a result, I can diagnose the problem more precisely.

Is AI incompetent?
Or were my instructions too vague?

The need for a review structure also becomes clear.

It is dangerous to assign a worker a task and submit the result without an intermediate check.
The same is true of AI.

The user’s role becomes clear too.

The user is not simply someone who asks questions.
The user is the PM and the architect.
They set the goal, provide the coordinate system, review the result, and bear final responsibility.

---

Of course, this metaphor has limits.

AI is different from a person.

People have real-world experience.
AI has no lived experience.

People feel responsibility.
AI does not.

People experience the fallout within an organization.
AI does not.

People manage their own reputations.
AI bears no reputational burden.

When people do not know something, they sometimes become cautious.
AI can make even what it does not know sound plausible.

So use AI like a person, but do not trust it like one.

Calling AI an average worker is an operational metaphor.
It does not mean AI is actually the same as a human.

---

AI is not a god.

It cannot read my mind and deliver the correct answer.

AI is not a toy either.

It is too useful to play with occasionally when I am bored and then put away.

AI is an average worker.

It produces average results quickly.
Give it ambiguous instructions, and it moves toward the average.
Give it a coordinate system, and it moves in the desired direction.
From 0 to 0.8, it is astonishingly fast.

But a good result is not an average one.

A good result is one that fits a specific context.

The average AI produces is the starting point.
Giving that average direction, context, and standards—and turning it into something one can take responsibility for—is human work.

AI creates the average.

The user provides the coordinate system.

\newpage

## 6. ChatGPT Is the Editor-in-Chief, Codex Is the Construction Crew

When you first start using AI models, you keep wanting to rank them.

Which one is smartest?
Is GPT better?
Is Claude better?
Is Gemini useful?
How much can Codex do?
Where should I ultimately spend my money?

At first, I saw them that way too.

I lined the models up and tried to determine which was number one.
I compared their answers, their feel for prose, their coding ability, and their prices.

But once you put AI into actual work, that question proves insufficient.

What mattered was not “Which model is smartest?”

What mattered was this:

Who should I assign this job to?

---

Imagine a company with several employees.

Some jobs belong to the editor-in-chief,
some to the assistant,
some to the construction crew,
some to an outside contractor,
and some repetitive tasks to a junior employee.

It would be strange to line them all up and ask, “Who is the best person?”

The editor-in-chief is not the person who paints walls on-site.
The construction crew does not define a book’s worldview.
An outside contractor is not someone you keep beside you every day to organize small notes.
Tell a junior employee to “figure out the entire strategy,” and they will probably waste a lot of effort.

When assigning work to people, we consider not only ability but role.

The same was true of AI.

AI models were less like candidates for a ranking and more like a pool of workers assigned according to the nature of the task.

Some work needed to go to ChatGPT first.
Some needed to be handed to Codex.
Some was easier to assign to Claude.
For some, giving Gemini a checklist and letting it run was enough.

Once I began making these distinctions, using AI felt different.

---

To me, ChatGPT is like an editor-in-chief.

More precisely, it is like a chief of staff.

When I throw it a thought that is still a vague lump in my head, ChatGPT turns it into structure.

“I feel like I want to make this into a book.”
“Could this topic become a Brunch Book?”
“Is this research idea too broad?”
“How should I instruct Codex to do this?”
“I need to email my professor. What tone should I use?”
“Is there a risk I am missing in this situation?”

These questions suit ChatGPT well.

ChatGPT finds the thread running through what I say,
groups scattered thoughts,
breaks the work into steps,
turns it into sentences,
and creates instructions for other AI systems.

It is stronger at defining the work than at being the final worker.

That was true when I created the Brunch Book, for example.

![](../output/cncbook_images/CNC_gpt_image_05_1_f52df01778.jpg)

_The scene where the central concern of ChatGPT Is the Editor-in-Chief, Codex Is the Construction Crew first takes shape._

I did not immediately tell Codex, “Make me a book.”
First, I worked with ChatGPT to define the book’s direction.

This book is not a collection of tips for using AI.
It is the story of building a personal AI operating system.
The title can be absurd, but the body must be serious.
The examples are personal, but the structure must be clear.
The conclusion must lead to responsibility.
Choonsik is cute, but a human must make the final judgment.

That is how I first defined the book’s worldview.

Then I asked ChatGPT:

“Turn this into actionable instructions for Codex.”

ChatGPT then turns the direction I described roughly into language that can be acted upon.

What to read.
What to create.
Which files to generate.
Which chapters not to touch.
Which personal information to check.
How far to proceed independently, and when to ask me.

In this process, ChatGPT was more editor-in-chief than assistant.

Rather than turning thought directly into an output, it creates a structure in which an output can be produced.

---

Codex, by contrast, is like a construction crew.

If ChatGPT is the person organizing plans in the conference room, Codex is the team that enters the actual site.

It opens files.
It changes code.
It organizes folders.
It writes scripts.
It runs builds.
It tests.
It saves outputs.

I do not spend long telling Codex things like, “Let’s think about it with this sort of feeling.”

Codex needs a worksite.
It needs a repository.
It needs a file structure.
It needs a plan.md.
It needs an AGENTS.md.
It needs boundaries defining what may be changed and what must not be touched.

Given those things, Codex works quite well.

That was true of the Brunch Book project too.

After defining the direction with ChatGPT, I assigned Codex much more practical work.

Organize the manuscript files.
Create separate versions for Brunch publication.
Place the images.
Create a metadata table.
Mark missing chapters.
Check for privacy risks.
Leave the repository ready for final publication.

This is different from “Write something good.”

Codex does not establish a new editorial philosophy.
It is the construction crew that handles actual files within an established structure.

It is dangerous to tell a construction crew only, “Build me a pretty house.”

They need blueprints.
They need a materials list.
They need to know what must not be demolished.
They need completion criteria.
They need intermediate inspections.

The same is true of Codex.

Used well, it is extraordinarily convenient.
Instructed poorly, it can waste an extraordinary amount of effort.

---

Gemini sometimes feels to me like a low-cost junior employee.

That expression may sound disparaging, but I do not mean it that way.

![](../output/cncbook_images/CNC_gpt_image_05_2_137a0e967a.jpg)

_The moment when the flow of work turns into a concrete structure._

A junior employee is not useless.
In fact, with a clear checklist, a junior employee can process an enormous volume of repetitive work.

But you should not expect them to “understand all the context and devise the whole strategy.”

I especially had that impression with Gemini.

Rather than independently understanding complex context, it works quite diligently when the task is spelled out very clearly.

Input format.
Output format.
Prohibited actions.
Examples.
Rules for repetition.
Review criteria.

Give it these things and it moves.

Conversely, tell it, “Figure it out yourself,” and the results may become unstable.

That was also my experience using Gemini CLI.

When I threw it a vague task, it performed worse than expected.
But after I added AGENTS.md and defined the project rules and task instructions, it suddenly worked like a different person.

The model’s performance probably did not suddenly change.

It had acquired work instructions.

This experience mattered.

Using AI well does not necessarily mean using only the most expensive model.
It also means breaking work down to a level the other party can understand and giving clear instructions.

Give a junior employee work suited to a junior employee.

If the work is repetitive, involves matching a format, consists of simple conversion, or follows a checklist, they are useful enough.

---

Claude sometimes feels like an expensive outside contractor.

Especially when polishing prose.

It is strong at making the style consistent,
making sentences smoother,
producing polished deliverables,
and refining the flow of a long piece.

An outside contractor is valuable when used well.

But outsourcing every minor daily task becomes expensive.

So for me, Claude is less a tool I open at any time and more something I use when style and polish genuinely matter.

An important manuscript.
Writing whose tone must be preserved carefully.
A document that needs polish.
Work where I have already set the direction and want to refine the feel of the final sentences.

These are worth outsourcing.

But a contractor does not decide what I think on my behalf.

What should be made?
What tone do I want?
How much may be changed?
Which expressions must never be included?

I have to provide these things.

![](../output/cncbook_images/CNC_gpt_image_05_3_50db70d8e3.jpg)

_The scene that shows where human judgment and AI execution diverge._

Paying an expensive contractor does not make “Please figure out how to make it satisfy me” a workable instruction.

The more expensive the contractor, the more precisely the work should be commissioned.

---

Seen this way, my workspace has several AI employees.

ChatGPT is the editor-in-chief.
Codex is the construction crew.
Gemini is a repetitive worker who moves when given a checklist.
Claude is an outside contractor strong in style and polish.

And me?

I am the boss, the client, and the person ultimately responsible.

More precisely, I am the owner of the work.

I decide what to make.
I decide why to make it.
I consider who will see it.
I examine the risks.
I decide which model gets which work.
I read and evaluate the results.
I press the final button.

Thinking in this structure makes AI use far less confusing.

Assigning ChatGPT’s work to Codex can produce strange results.
Continuing to explain Codex’s work verbally to ChatGPT can become frustrating.
Giving repetitive work suitable for Gemini to an expensive model may be wasteful.
I may give a cheaper model style work better suited to Claude and then get angry because I dislike the result.

The issue is not model ranking but deployment.

---

AI model comparison charts are fun to read.

I read them too.

I am curious when a new model appears.
I look when benchmarks are published.
I check prices and limits.
I want to know whether a model codes well, writes well, and handles long contexts well.

But in actual work, a role chart mattered more than a leaderboard.

Where a model sits in my workflow mattered more than where it ranked in the world.

Thinking of AI as a single omnipotent genius actually makes it harder to use.

No such model exists.

Even if one did, assigning every task to it alone would blur the workflow.

It is better to think of a small office.

There is an editor-in-chief,
a construction crew,
an outside contractor,
a repetitive worker,
and a person who bears final responsibility.

What matters is assigning each the right work.

---

Of course, this comparison reflects my experience at a particular point in time.

Model performance keeps changing.
Prices change.
Usage limits change.
A model that is mediocre today may improve tomorrow, and one that looks supreme now may seem ordinary in a few months.

So this is not an essay about “which model is best right now.”

![](../output/cncbook_images/CNC_gpt_image_05_4_928916cc09.jpg)

_The scene that captures the conclusion of ChatGPT Is the Editor-in-Chief, Codex Is the Construction Crew._

An essay like that becomes outdated quickly.

What I want to convey is not a model name, but a principle of deployment.

Do not treat all AI models as one.

Do not see them only as a ranking either.

See them as workers with different roles.

Some work requires organizing thought.
Some requires changing actual files.
Some requires repeated conversion.
Some requires polishing prose.
Some requires direct human judgment.

Ask this question first:

“Which model is best?”

Or, more practically:

“Who should I assign this job to?”

The latter question is more useful.

---

Someone who uses AI well is not someone who uses every model.

Nor are they someone who uses only the most expensive model.
Nor someone who switches whenever a new model appears.

Someone who uses AI well can look at the work and divide the roles.

Is this work for ChatGPT?
Should it be handed to Codex?
Should Gemini get a checklist?
Should it be outsourced to Claude?
Or must I judge it myself?

They know how to make that distinction.

ChatGPT is the editor-in-chief.
Codex is the construction crew.

But having an editor-in-chief does not make the author disappear.
Having a construction crew does not make the building owner disappear either.

As the number of AI systems grows, it seems as though human work is shrinking.

But the reality is a little different.

People can type less, copy and paste less, and waste less effort.

Instead, they must decide more.

What to make.
Who should do it.
What standards to apply.
Where to stop.
When to press the final button.

AI models are not objects to be ranked.

They are a pool of workers deployed according to the nature of the task.

And I am still the person operating that pool.

\newpage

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

\newpage

# Part 3. A Personal AI Operating System

\newpage

## 8. AI Conversations Are an Inbox

Good ideas arrive at strange times.

They do not come only when I am sitting at my desk.
They come in the shower, on the bus, on the way home after practicum, while I am lying in bed, or long after a conversation with a professor.

Research ideas are like that.
So are ideas for writing.
So are development ideas.
So are realizations in relationships that make me think, “Oh, so this was the problem.”
Emotions are like that too.

The problem is that these thoughts disappear if I do not catch them in time.

Only moments ago, they clearly seemed important.
They were incredibly vivid in my head.
I thought, I absolutely have to write this down later.

But a few hours later, they fade.

I remember what I was thinking about, but the key sentence is gone.
The emotion remains, but the structure has vanished.
I know the direction of the idea, but I cannot explain why it mattered.

So these days, when I have a good thought, I put it into an AI conversation first.

It does not have to be a finished thought.
The sentences do not have to be elegant.
It can include profanity.
It can be nothing but a metaphor.
Even “There’s something important here, isn’t there?” is enough.

What matters is not losing it.

AI conversations are the inbox where my thoughts arrive.

---

I used to carry thoughts around in my head for a long time.

I should write about this later.
I should develop this into a research idea.
I could turn this into an app.
I should ask my professor about this later.
I should organize this someday.

But “later” comes far less often than we think.

The inbox in my head fills up quickly.

When a new thought comes in, it pushes the previous one aside.
Strong emotions cover up structure.
When a deadline appears, even good ideas get pushed back.
When practicum, research, writing, development, and relationships are all running at once, my head quickly becomes a browser with dozens of tabs open.

At times like this, AI conversations become temporary storage.

When an EstroFrame research idea occurs to me, I toss it to AI.
When I get an idea for a Brunch post, I toss it to AI.
When something comes up during practicum that requires judgment, I toss it to AI.
When I get an app development idea, I toss it to AI.
Even when my emotions are so tangled that I do not know what I am feeling, I toss them to AI.

AI accepts these raw thoughts.

“What is the research question here?”
“If I turned this into a piece of writing, what would be a good title?”
“Why am I angry right now?”
“Could this become an app workflow?”
“What should I pay attention to in this practicum?”

That is how I throw things into the conversation.

Then AI at least receives them for the first pass.

It keeps the thought from stopping.
It holds my scattered words for a while.
It gives a temporary name to a feeling that does not yet have one.

![](../output/cncbook_images/CNC_gpt_image_07_Pasted_Image_1_014ed3c85f.jpg)

_The scene where the central concern of AI Conversations Are an Inbox first takes shape._

---

But an inbox is not a repository.

This matters.

AI conversations are good at receiving thoughts.
But if I only keep piling things up there, they soon become a mess.

The number of chats grows.
Their titles start to look alike.
I cannot remember which conversation contained what.
I think there was a good prompt somewhere, but I cannot find it.
An important decision criterion I remember discussing is buried in a conversation.
I repeat the same story in another chat.
I feel smarter while we are talking, but no actual output remains.

AI is especially good at producing output.

Give it one thought, and it produces title candidates, a table of contents, a document structure, app ideas, a draft research proposal, and material for a Brunch post.

Possibilities multiply in an instant.

At first, this feels good.

But at some point, everything begins to look like a project.

It feels as though I should do this too,
save that too,
hold on to this idea because it would be a shame to lose it,
keep that workflow because I might use it someday,
preserve this conversation because it seems important,
and save that sentence because it may belong in a book later.

When this happens, AI conversations stop being a tool for organizing thought and become a new source of confusion.

I must not mistake everything that enters the inbox for an active project.

---

It is like an email inbox.

It is normal for email to arrive in a mailbox.

But if everything stays there forever, it becomes unmanageable.

Some messages need an immediate reply.
Some need to go on the calendar.
Some need to be saved as reference material.
Some can be kept for later reference.
Some can simply be discarded.

The purpose of a mailbox is not to preserve every email.

It is to process what needs processing,
save what needs saving,
discard what can be discarded,
and send what requires action to the next step.

AI conversations are the same.

They are the door through which thoughts enter.
But if everything keeps piling up at the door, it soon becomes clutter.

What matters is what happens after the conversation.

Where should this thought go?

![](../output/cncbook_images/CNC_gpt_image_07_Pasted_Image_2_5dc074204d.jpg)

_The moment when the flow of work turns into a concrete structure._

---

I send things that emerge from AI conversations to one of several destinations.

The first is a concept note.

This is a thought worth preserving as a concept.

For example:

AI is an average worker.
A prompt is not an order; it is a work specification.
For long tasks, the pipeline comes before the prompt.
AI conversations are an inbox.
The heart of automation is not deciding what to automate, but deciding where automation must stop.

It would be a waste to leave sentences like these buried in a conversation.

Once a concept has a name, I can retrieve and reuse it.
It can become a piece of writing, a presentation, or language for explaining a research idea.

The second destination is a prompt.

Good instructions emerge in conversations with AI.

A prompt for an email to a professor.
A prompt for evaluating the feasibility of a research idea.
A prompt that asks Codex to organize a repository.
A prompt that generates interview questions before writing a Brunch post.
A prompt that rewrites an announcement in Jisong’s voice.

It would be a waste to use these once and throw them away.

Reusable prompts should be stored separately.

The third destination is a workflow.

This is a repeatable procedure.

For example, this Brunch Book project became a workflow.

Collect raw thoughts through AI conversations.
Organize the central ideas in Markdown.
Create the book specification.
Get interview questions for each chapter.
Write the draft.
Create illustration prompts.
Generate the images.
Put everything in the repository.
Ask Codex to handle the build and organization.
Have a human perform the final review.

This is not merely a conversation.

It is a workflow I can use for the next book too.

The fourth destination is a project note.

This is a thought connected to a project that is actually in progress.

An EstroFrame research idea.
A workflow observed during a specialized practicum.
An app development idea such as CleanEMR or EMRPilot.
The Brunch Book publication process.
Organizing the CNC repository.

These belong in project notes.

If they remain in a conversation, they never connect to execution.

The fifth destination is cold storage.

![](../output/cncbook_images/CNC_gpt_image_07_Pasted_Image_3_ffec44f17c.jpg)

_The scene that shows where human judgment and AI execution diverge._

These are good thoughts, but not things to do now.

This matters too.

Not every good idea should be opened right now.

In the age of AI, ideas turn into plausible projects far too easily.
After only a little conversation, they acquire a title, a table of contents, an app structure, and a research proposal.

Then everything looks possible.

But what is possible and what should be done now are different things.

Cold storage is not a place where ideas are thrown away.
It is a place where they are kept safely so I do not have to open them now.

Something good that I will not do now.
Something I might use someday, but that must not disrupt my current active projects.
Something still too large or vague.
Something with neither a deadline nor an obligation.

These go into cold storage.

That keeps them from floating around in my head.

---

All five destinations live in my Obsidian PKM.

The name of the app is not what matters.

Whether I use Obsidian, Markdown files in folders, Notion, or another tool, the principle is the same.

Thoughts from AI conversations need roles of their own.

Is this a concept?
A prompt I will use again?
A repeatable workflow?
A note that belongs to an actual project?
Something for cold storage that should remain closed for now?

These questions matter.

This is not about making a note-taking app look pretty.
It is about managing the flow of thought.

AI conversations receive thoughts well.
But they do not preserve everything for me.

If I want to find, reuse, and evaluate something again, it needs a destination.

---

There is one thing to be careful about here.

Not every conversation needs to be documented.

Not every emotion needs to be organized.
Not every idea needs to become a project.
Not every prompt needs to be saved.

![](../output/cncbook_images/CNC_gpt_image_07_Pasted_Image_8b1389c4d6.jpg)

_The scene that captures the conclusion of AI Conversations Are an Inbox._

If I try to do that, the system does not take care of me; I end up taking care of the system.

Calling AI conversations an inbox does not mean everything that comes in must be processed perfectly.

It means I am allowed to receive it first.

When a thought arrives, I can toss it in.
When emotions are complicated, I can talk about them.
When an idea is vague, I can discuss it.
I can enter an unorganized sentence exactly as it is.

But after the conversation ends, I need to ask:

Is this worth keeping?
If so, where should it go?
Should I act on it now?
Should I look at it later?
Can I simply let it pass?

Without these questions, an inbox soon becomes a warehouse.

And when the warehouse grows too large, I never open it again.

---

AI conversations are valuable because they receive thoughts quickly.

I can give AI thoughts that are still too vague to tell another person.
I can speak an unorganized emotion aloud first.
I can show it an embarrassing draft.
I can test a strange metaphor.
I can bring out an intuition that does not yet have a name.

That is no small thing.

Thoughts become heavy when they only circle inside my head.
When I toss them to AI, they come outside.
Once outside, I can see them.
Once I can see them, I can work with them.

But bringing something into conversation and turning it into an asset are different things.

Bringing it out is capture.
Turning it into an asset is processing.

This is as far as I want to go in Chapter 07.

AI conversations are strong at capture.
They are strong as an inbox that receives thoughts.

But the purpose of an inbox is not accumulation.

It is deciding where things should go next.

---

Talking with AI is not enough.

What matters is where the thought goes after the conversation.

AI conversations are an inbox.

The purpose of an inbox is not to pile things up, but to empty it.

\newpage

## 9. AI Conversations Are a Distiller

First thoughts are usually messy.

They do not arrive with a title, a table of contents, and a key sentence already in place.
They do not politely introduce themselves by saying, “This is the concept I represent.”

Most of them arrive like murky raw liquor.

They contain emotion.
They contain profanity.
They contain scenes.
They contain metaphors.
They contain memories.
They contain intuitions I cannot yet explain.

“There’s something important here, isn’t there?”
“No, but this is fucking hilarious.”
“Why is this so irritating?”
“Could this become a research project?”
“This could be something to write about.”
“What should I call this?”

At this stage, it is not yet a document.

It is just raw thought.

But that does not mean raw thought is useless.
In fact, important thoughts usually arrive in a raw form at first.

Polish them too quickly, and they lose their flavor.
Try to make them logical too quickly, and the original sensation dies.

So I pour them out first.

I just talk to AI.

In disorganized language.
Sometimes with profanity mixed in.
Sometimes by tossing out nothing but a metaphor.
Sometimes with no more than, “There’s something here, don’t you think?”

Then AI takes that raw liquor and begins to distill it.

---

This Brunch Book was not a book from the beginning either.

At first, it was just a scene.

I was lying in bed.
I had assigned work to Codex.
I was reading webtoons.
Then a notification arrived.

“Unnie, I finished the work, meow. I made the PDF for you.”

I looked at it and thought:

Is this really okay?
Am I getting away with too much?
But it’s fucking great.
It’s ridiculous, but I love it.

At first, this was nothing more than a sensation.

The strange thrill of assigning work to AI.
The guilt of lying in bed and clicking.
The awkwardness of seeing the work finished when I had not typed it myself.
And the uncanniness of an era in which the output still appears.

I kept talking about it with AI.

Gradually, sentences began to emerge.

It was not that I wanted to be lazy.
I simply did not want to grind my brain down on pointless labor.

Assigning work to AI did not mean doing no work.
It meant dividing the work, setting standards, and reviewing the result.

Eventually, it was distilled into one sentence.

Assigning work to AI means becoming a good boss.

The original raw liquor sounded like this:

“I’m lying in bed clicking around in Codex, and it’s ridiculous but fucking great.”

The distilled concept sounded like this:

“Assigning work to AI means becoming a good boss.”

Compressed further, it becomes this:

“Delegate execution, but reclaim judgment.”

This is what an AI conversation does.

AI did not invent my thought for me.
It brought a sensation I was already feeling up into a sentence I could examine.

---

Research ideas work the same way.

They do not arrive in the form of a research proposal.

At first, they usually sound something like this.

![](../output/cncbook_images/CNC_gpt_image_08_Pasted_Image_1_7b25d14761.jpg)

_The moment when the central question behind AI Conversations Are a Distiller first takes shape._

“Wouldn’t it be interesting to predict estradiol concentrations in GAHT patients with a PK model?”

There is potential in this sentence.

But it is not yet a study.

The target population is ambiguous.
There is no primary endpoint.
We do not even know whether the data actually exists.
It is unclear how formulation, dose, dosing interval, and lab timing should be incorporated.
It is unclear whether the study would be prospective or retrospective.
We must also judge whether it is appropriately scoped to propose to a professor.

The first thought is an intriguing intuition.

I keep discussing it with AI.

“What would this become as a research question?”
“What variables would we need for a retrospective study to be feasible?”
“What should we examine so the endpoint is not too weak?”
“Would it be better to start with general GAHT validation rather than perioperative washout?”
“What would be a low-pressure way to show this to a professor?”

When I ask questions like these, AI turns scattered thoughts into a research structure.

Population.
Exposure.
Outcome.
Prediction.
Primary endpoint.
Variable table.
Analysis plan.
Feasibility issue.
Limitation.
IRB document structure.

Then the original raw liquor changes into this.

Raw thought:

“Wouldn’t it be interesting to predict E2 concentrations in GAHT patients with a model?”

Distilled concept:

“A retrospective validation study comparing observed estradiol values with the prediction errors of model-predicted values in patients receiving transfeminine gender-affirming hormone therapy.”

That is a substantial difference.

The first sentence is an idea.
The second is the seed of a research proposal.

Of course, AI cannot judge the value of the research on my behalf.

A person must decide whether the actual data exists, whether the endpoint is strong enough, whether the idea is worth proposing to a professor, and whether it can proceed to IRB review.

But AI distills a hazy idea into a form a researcher can examine.

Judgment becomes possible only once that form exists.

It is hard to judge something while it remains a sensation.
Only after sentences and structure emerge can we review it.

---

The same applies to human relationships.

At first, they come to us as emotion.

“Why does this person get defensive even when what I’m saying is right?”

There is irritation in that sentence.
There is a sense of injustice too.
There is fatigue.
There is also the feeling that the situation became tangled even though I had not said anything wrong.

But if I leave it in an emotional state, I will speak the same way again next time.

“I’m right, so what’s the problem?”
“It’s not like I did anything wrong.”
“I was just sharing information. Why are they taking it as a unilateral decision?”

In this state, what I learned remains nothing but emotion.

When I talk with AI, I can see the structure beneath that emotion.

The other person may have been reacting to the delivery rather than the content itself.
They may be someone who feels dictated to when they hear the conclusion first.
They may be sensitive to anxiety, autonomy, and accountability.
I may have said, “This is the right call,” while they heard, “We’ve decided, so fall in line.”

Then irritation becomes a lesson.

Raw thought:

“Why does this person get defensive even when what I’m saying is right?”

Distilled concept:

“For people who are sensitive to anxiety and accountability, an information-sharing structure is safer than announcing a conclusion.”

Taken further, it becomes a principle.

State first that I am sharing information.
Separate my course of action from the other person’s options.
Leave room for them to make the final decision.
Mark uncertain points as still under review.
Leave ultimate responsibility with each individual.

And this can become a prompt.

“Rewrite the message below using the structure: information sharing -> my course of action -> the other person’s freedom to choose -> separation of accountability. Make sure the other person does not experience it as a decision being dictated to them, and mark uncertain points as still under review.”

![](../output/cncbook_images/CNC_gpt_image_08_Pasted_Image_2_52f91761a8.jpg)

_The moment when the flow of work becomes a concrete structure._

This turns one botched interpersonal encounter into a tool I can use in the next situation.

That is distillation.

It does not make the emotion disappear.
It extracts structure from the emotion.

---

An AI conversation is not time spent receiving answers.

At least for me, that is increasingly what it has become.

At first, I used it like a tool that gave me answers when I asked questions.

“What is this?”
“Organize this for me.”
“Write this for me.”

Of course, AI provides answers.

But the more important moment was not when I received an answer.

It was when AI showed me my own words again.

“Looking at what you’ve just said, this is the key point.”
“This is not merely a story about productivity; it is closer to a redistribution of responsibility.”
“This experience can be framed as ‘the difference between sharing information and announcing a decision.’”
“This research idea needs to be narrowed around the endpoint and data availability.”
“This piece reads not as a guide to using AI, but as a record of building a personal AI operating system.”

When sentences like these emerge, the thought moves up a level.

What was a sensation in my head becomes a concept in the conversation.

Once it becomes a concept, I can give it a name.
Once it has a name, it becomes a document.
Once it becomes a document, I can find it again.
If I can find it again, it can become a prompt or workflow.
Once it becomes a prompt or workflow, it changes what I do next.

---

I see this process as a distiller.

AI is not an entity that thinks in my place.

AI is a distiller for my thoughts.

More precisely, it is a tool that extracts a reusable concentrate from the raw thoughts I pour out.

The first thought is the raw liquor.

It is rough, intense, messy, and full of impurities.

It contains emotion, profanity, exaggeration, and scenes that are deeply personal.

AI does not discard them immediately.

It looks for recurring structures within them.
It extracts key sentences.
It proposes names for concepts.
It creates document titles.
It identifies candidate lessons.
It turns them into prompts.
It turns them into workflows.

In other words, AI turns raw thought into distilled concept.

---

What matters here is that the raw material comes from a person.

AI does not create my insight out of nothing.

Scenes I experienced.
Discomfort I felt.
Problems I encountered repeatedly.
Ways I failed.
Labor I felt was wasteful.
Situations for which I had to take responsibility.
Workflows I sensed were strange.

These are the raw materials.

AI organizes those raw materials.

Therefore, no matter how convincing an AI-generated sentence may sound, it is weak if the raw material is empty.

A maxim unsupported by real experience quickly rings hollow.
A sentence organized too neatly by AI may erase the roughness of reality instead.

That is why a person must review the result of AI’s distillation.

Does this sentence faithfully contain my experience?
Has it erased an important discomfort in the process of making things too tidy?
Is it overgeneralizing?
Does it need conditions and exceptions?
Will it change what I do next?

This review is necessary.

AI can run the still.

But a person must decide what raw liquor to put in, what concentration to preserve, and whether the result is safe to drink.

---

![](../output/cncbook_images/CNC_gpt_image_08_Pasted_Image_3_eee0f57964.jpg)

_A scene showing the point where human judgment and AI execution diverge._

This is also where the term Wisdom Compiler came from.

Experience does not become wisdom simply by accumulating.

Failing many times does not automatically make us wise.
Having many conversations does not automatically create an asset.
Thinking a great deal does not automatically produce principles.

We must extract patterns from experience.

Patterns become insights,
insights become sentences,
sentences become principles,
principles become checklists,
checklists become prompts,
prompts become workflows,
and workflows may later become tools.

This flow is the Wisdom Compiler.

The distiller function of AI conversation sits at the front of that process.

It is the stage that turns hazy experiences and sensations into sentences and structures.

Those sentences can then be compiled into lessons, prompts, and workflows.

So distiller and compiler do not mean the same thing.

A Distiller extracts the essential concentrate from the raw liquor.

A Wisdom Compiler turns that concentrate into systems of judgment and structures for action that can be used again.

---

Emotion can be distilled too.

That may sound a little strange, but in practice it matters a great deal.

At first, it is often nothing more than “I’m annoyed.”

But as I talk with AI, I sometimes begin to see the structure beneath the irritation.

It may not be the person I dislike, but situations in which accountability becomes blurred.
It may not be having too much work that I dislike, but grinding my brain down on purposeless repetition.
I may not be anxious; I may be uncomfortable because the bounds of my responsibility have not been defined.
It may not be that I want to be lazy; I may dislike having work that requires judgment mixed together with simple execution.

Once it changes in this way, emotion does not end as mere venting.

Emotion becomes a criterion for judgment.

“My load increases in situations where accountability becomes blurred.”
“I want to spend my energy on the labor of judgment rather than repetitive labor.”
“I need to be careful in situations where information sharing and decision announcements get mixed together.”

These sentences change what I do next.

They make me write messages differently,
divide projects differently,
and decide differently which work to assign to AI and which work to examine myself.

AI does not feel emotions on my behalf.

It simply helps me bring out the structure underneath them.

---

Good distillation takes a little time.

Sometimes it happens at once, but usually it emerges through conversation.

First, I describe the scene.
Then I describe the emotion.
Then I toss out a metaphor.
Then AI proposes a structure.
I choose which parts fit and which do not.
I revise the phrasing.
I search for a more precise sentence.
Then, at some point, a sentence appears that makes me think, “Ah, that’s it.”

That sentence matters.

It was not there from the beginning.

It was distilled in conversation.

“AI is an average worker” is one example.

I did not phrase it that way from the beginning.

The sense that AI gave good answers that somehow did not feel like mine.
The sense that just as search results aim to satisfy the average user, AI gravitates toward the average answer.
The sense that vague instructions produce an acceptable result that still does not fit my context.

These sensations came together in one sentence.

AI is an average worker.

Then another sentence followed.

AI produces the average.
The user provides the coordinate system.

Without the conversation, sentences like these might have slipped away.

![](../output/cncbook_images/CNC_gpt_image_08_Pasted_Image_45a1bd9eea.jpg)

_A visual summary of the conclusion of AI Conversations Are a Distiller._

The thought would have existed, but it would have had no name.

AI conversation gives a name to nameless sensations.

---

Of course, distillation is not always good.

AI has a tendency to organize things too neatly.

Reality is messy, but AI can turn it into a plausible-looking diagram.

Emotion is complex, but AI may be too quick to say, “This is the key point.”
One or two experiences may be organized as though they were a general principle.
A thought I am still uncertain about may be given a title and table of contents and made to look like a project.

So caution is necessary.

A distilled sentence is not the truth.

It is a draft.

It is a provisional model that explains my experience.

A good model is useful, but it becomes dangerous when overgeneralized.

We must be especially careful with judgments about people, medical judgments, research directions, team operations, and interpretations of our own emotions.

Concepts extracted by AI must be reviewed.

Is this concept stated too strongly?
Does it need exceptions?
Are there other possible interpretations?
Is it packaging my emotions too neatly?
Is it erasing the complexity of reality?

We must keep asking these questions.

---

Even so, the fact that an AI conversation can serve as a distiller is powerful.

In the past, a good sensation often slipped away as it was.

A good metaphor occurred to me.
A good research idea flashed through my mind.
I noticed an important pattern in a relationship.
I sensed that a workflow was strange.
I realized that an emotion kept recurring.

But turning it into a sentence took a long time.

Now I can give it to AI.

“What is the key point of what I just said?”
“What would be a good name for this concept?”
“Extract a lesson from this experience.”
“What would this look like as a prompt?”
“Can this become a workflow?”
“Which parts are overgeneralized?”
“What exceptions should I add?”

These questions become the switch on the still.

AI does not finish my thinking for me.

But it extracts my thinking into a form I can see.

---

In 07, I described AI conversation as an inbox.

It is the door through which thoughts enter.
It is the entrance that keeps them from being lost.

In 08, the next thing happens.

Thoughts are distilled within the AI conversation.

From raw liquor containing emotion, examples, profanity, metaphors, and intuition
come key sentences, names for concepts, document titles, lessons, prompts, and workflows.

And in 09, we will discuss where to preserve what has been distilled.

If it ends with the conversation, the distillate evaporates again.
It becomes an asset only when preserved in a document.

---

Thought does not begin as a document.

It is raw liquor containing emotion, metaphor, profanity, and intuition.

AI conversation is the process of extracting reusable concepts from that raw liquor.

AI is not an entity that thinks on my behalf.

It is a distiller that gives names to sensations I might otherwise have let slip away.

\newpage

## 10. Without Markdown, It Ends as High-Level Chitchat

Many good things come out of conversations with AI.

A great many.

What begins as idle chatter suddenly produces a sentence of real importance.
A concern tossed out casually suddenly reveals the structure of the problem.
An attempt to sort through emotions reveals a recurring pattern.
A research idea produces the skeleton of a primary endpoint and variable table.
A possible topic produces a title and key sentence.

In that moment, it feels as though I have gained something.

“Ah, this is it.”

That is the feeling.

The problem comes afterward.

I close the chat window.
I do something else.
A day passes.
I open a new chat.
I discuss another topic.
Another good line emerges.
I close it again.

Then, a few days later, I think:

“Where was that thing it said?”

I search, but cannot find it.

There was definitely a good sentence.
There was definitely a good synthesis.
There was definitely a principle I could use again.

But I do not know which chat it was in.
The title is vague.
The conversation is long.
The scrolling never ends.
I cannot even remember the search terms.

In the end, I ask again.

I explain the same thought all over again.
AI organizes it plausibly once more.
Again, I think, “Ah, this is it.”

But if I still do not preserve it, it disappears again.

At this point, a conversation with AI becomes rather expensive chitchat.

The words were good.
The organization was good.
In that moment, I felt smarter.

But no asset remained.

---

If all you do is talk with AI, it ends as high-level chitchat.

This does not mean AI conversations are useless.

Quite the opposite.

Conversations with AI are genuinely useful.
AI receives your thoughts, organizes them, names them, and gives them structure.

The problem is that conversations flow away.

By nature, a conversation moves on.

It is rich in context.
It contains the emotions of the moment.
The before and after of each remark remain alive.
It even contains the reason the subject came up.

But it is hard to reuse.

You can read a conversation, but reusing it is difficult.
It is long and tangled; key sentences are buried and mixed with other subjects.

A document is different.

A document remains.

It has a title.
It can be searched.
It can be linked.
It can connect to other documents.
It can become a prompt.
It can become a workflow.
It can be read again later.

Conversation is a space for developing thought.

A document is a space for storing and reusing thought.

They serve different roles.

---

In the previous chapter, I called AI conversation a distiller.

First thoughts are messy.

They are raw liquor containing emotion, examples, profanity, metaphors, and intuition.
AI conversation extracts reusable concepts from that raw liquor.

But if the distillate is not bottled, it evaporates again.

Markdown is that bottle.

This does not mean Markdown is some uniquely sacred format.
Nor does it mean everyone must use Obsidian.

What matters is the act of “preserving it as a document.”

I use Markdown.

![](../output/cncbook_images/CNC_gpt_image_09_1_28d431e395.jpg)

_The moment when the central concern behind Without Markdown, It Ends as High-Level Chitchat first takes shape._

It is lightweight, durable, searchable, easy to link, easy to manage with Git, and convenient to exchange with AI.

But the app is not the point.

The point is to turn a thought in a conversational state into a thought in a documented state.

A sentence in a conversation flows away.

A sentence in a document can be summoned again.

---

The idea that “AI is an average worker,” for example, did not begin as a document.

At first, it was just a sensation.

The sense that AI gave good answers that somehow did not feel like mine.
The sense that it produced safe, average answers while omitting the context I wanted.
The sense that it resembled entering rough keywords into Google and receiving only a general overview meant for everyone.

I discussed this with AI and turned it into sentences.

AI is an average worker.
AI produces the average.
The user provides the coordinate system.

Up to this point, it is a conversation.

But if I leave it only in the chat window, I will have to tell the same story again later.

So I preserve it in a Markdown document.

I give it a title.

`AI Is an Average Worker`

I put the key message in the document.

“AI rapidly produces average output, but remains at the average unless the user provides a coordinate system.”

I add examples.

A Brunch article.
An email.
A code prototype.
The Google search analogy.

I add a caution as well.

“Do not make this sound like a disparagement of AI. The tone should be that averages are useful, but not sufficient.”

Now the thought is no longer a conversation flowing away.

It becomes a reference document for the next piece of writing.

It connects to other chapters.
I can retrieve it when writing something similar.
It becomes part of a specification I can give Codex.
It becomes raw material for an illustration prompt.

Once documented, a thought becomes a unit of work.

---

The same applies to research ideas.

At first, it amounted to this:

“Wouldn’t it be interesting to predict estradiol concentrations in GAHT patients with a PK model?”

This may be a good idea.

But leaving it only in a conversational state is risky.

There is plenty to discuss in the moment.
We can discuss the model, the formulations, and perioperative washout.

But without a document, we must start over every time.

Who was the target population?
What was the primary endpoint?
What feedback did the professor give?
Why did we say a prospective study would be burdensome?
Why did we pivot to retrospective validation?
Which variables did we need?

We must reconstruct all of this from memory every time.

That is why we need a document.

Once documented, a research idea takes the following form.

Title.
Background.
Research question.
Population.
Primary endpoint.
Variables to collect.
Analysis plan.
Feasibility issue.
Scope to show the professor.
Points requiring confirmation.

Then the AI conversation becomes raw material for a research proposal.

Without a document, it ends as a good conversation.

With a document, it leads to the next action.

---

The same is true of lessons from human relationships.

In a certain situation, the other person reacted defensively.

![](../output/cncbook_images/CNC_gpt_image_09_2_43184f180d.jpg)

_The moment when the flow of work becomes a concrete structure._

At first, there is emotion.

I am annoyed.
I feel wronged.
I did not say anything incorrect, so why did they take it that way?
How am I supposed to say this?

When I talk with AI, a structure emerges from within it.

The other person may have felt that a conclusion was being dictated to them.
For people sensitive to anxiety and accountability, an information-sharing structure may be safer.
I need to separate my course of action from the other person’s options.
For information that has not been finalized, it may be better to begin by saying, “I’m sharing the current baseline.”

This is good so far.

But if I leave it in a conversational state, I will again rely on instinct in the next similar situation.

Once documented, it is different.

`Do Not Present Unfinalized Information as a Decision`

It becomes a lesson like this.

I write down the triggers.

Schedule changes.
Division of roles.
Unfinalized information.
Situations with ambiguous accountability.
Situations in which the other person may react defensively.

I write down the rules.

State explicitly that I am sharing information.
Say that it reflects the current baseline.
Separate my course of action from the other person’s options.
Leave the final judgment to each person.
Indicate the possibility of change and points requiring confirmation.

I also create a prompt.

“Polish the KakaoTalk message below in Jisong’s voice. Begin by clarifying that this is a sharing of information that has not yet been finalized, and separate my course of action from the other person’s options.”

Now one botched interaction changes the next message.

This is the power of documentation.

---

This is how I think of `lessons.md`.

It is not a diary.

A diary records experiences.
`lessons.md` records the criteria for judgment derived from those experiences.

A diary might say:

“I was exhausted today when the other person became defensive during a discussion about how to run our group.”

That matters too.

But `lessons.md` is a little different.

“When sharing unfinalized information with someone sensitive to anxiety and accountability, an information-sharing structure is safer than leading with the conclusion.”

That is how it is written.

A diary preserves the memory of that day.

A lesson changes what I do next.

That is why a good lesson needs structure, not merely an impression.

What happened?
What is the recurring pattern?
What is the central insight?
What rule should I apply next time?
What trigger should make me recall it?
What is its scope of application?
What are the exceptions?
What checklist should I use before acting?
What prompt should AI apply?
Can it become a workflow or tool?

Written this way, experience becomes an asset for judgment.

---

Of course, not every conversation needs to be preserved in Markdown.

This is important.

Trying to document every emotion is exhausting.
Trying to turn every chat into a lesson makes the system cumbersome.
Trying to save every sentence turns the repository into a dump.

We must choose what to preserve.

The criterion is simple.

Will I use it again?

If I may use it again, I preserve it.

Is it a principle that will change my behavior in a similar situation?
Could it become a prompt I use again?
Is it a concept that connects to another piece of writing or research?
Can it become a repeatable workflow?
Is it a judgment that changes the direction of a project?
Is it a lesson for which mistakes are costly?
Is it a sentence that explains my way of thinking well?

If so, I preserve it.

Conversely, there is no need to preserve mere emotional venting, information used only once, contextless maxims, trivial tips, or overgeneralizations that have not yet been adequately tested.

`lessons.md` is not a trash can.

![](../output/cncbook_images/CNC_gpt_image_09_3_e6ef272480.jpg)

_A scene showing the point where human judgment and AI execution diverge._

It is a place to gather reusable assets for judgment.

---

Preserving something in Markdown does not mean freezing the thought.

Quite the opposite.

A document should be updateable.

The first lesson can be v0.1.

There is no need to create a perfect principle from the beginning.

At first, I write:

“Do not present unfinalized information as a decision.”

As experience accumulates, exceptions are added.

In an emergency, clear instructions take priority.
When I am officially responsible, leaving too many options open may cause confusion.
Presenting something already agreed upon as an option again may make me look indecisive.
When patient safety is at stake, clarity matters more than ambiguity.

I update it this way.

A good lesson is not a fixed truth.

It is a versioned repository of judgment models.

It changes as I gain more experience.
I correct it when I fail.
I change it when I find a better prompt.
I connect it when a workflow emerges.
I mark it outdated when it no longer fits.

Documentation does not mean preserving a thought in formaldehyde.

It means making a thought updateable.

---

Once documented, thoughts connect to one another.

This is a major difference between conversations and documents.

Within a conversation, a concept remains bound to that conversation.

But once it becomes a Markdown document, it can connect to other documents.

`AI Is an Average Worker` connects to `Prompt as Specification`.
`Prompt as Specification` connects to `For Long Tasks, the Pipeline Comes Before the Prompt`.
`AI Conversation Is an Inbox` connects to `AI Conversation Is a Distiller`.
`AI Conversation Is a Distiller` connects to `The Philosophy of lessons.md`.
`The Philosophy of lessons.md` leads to the `Personal AI Operating System`.

Once connected this way, thoughts are no longer isolated notes.

They become a knowledge network.

One document calls another.
One lesson becomes a prompt.
A prompt becomes a workflow.
A workflow may later become a tool.

A conversation is organization for the moment.

A document is a component of a system.

---

This distinction matters even more in the age of AI.

AI produces an enormous amount of output.

In the past, writing a single piece took a long time.
Structuring a research idea required considerable energy.
Even polishing one email was bothersome.
Documenting a workflow was burdensome too.

Now AI does it in an instant.

As a result, we generate more candidate documents than we might expect.

Concepts, prompts, workflows, research ideas, writing topics, and app ideas all emerge.

If we pile them all up without criteria, they become chaos.

But if we preserve what matters in Markdown and assign each item a role, they become assets.

Is this document a concept?
A lesson?
A prompt?
A workflow?
A project note?
Cold storage?

Once it has a role, it can be reused.

---

I see this flow as the heart of a personal knowledge operating system.

There is an experience.

I discuss that experience with AI.

AI extracts patterns and sentences from it.

I preserve the important ones in Markdown.

![](../output/cncbook_images/CNC_gpt_image_09_4_1f0ffcf86e.jpg)

_A visual summary of the conclusion of Without Markdown, It Ends as High-Level Chitchat._

The document becomes a lesson.
The lesson is compressed into a rule.
The rule becomes a prompt.
The prompt becomes a workflow.
When repeated, the workflow becomes a tool.

The flow looks like this.

experience
-> lesson
-> rule
-> prompt
-> workflow
-> tool

This is not merely a note-taking method.

It is a structure for reusing thought.

An experience I have once changes my next action,
my next message,
my next review of a research idea,
and my next AI prompt,
until eventually it becomes an automatable workflow.

Markdown is the intermediate form that carries this flow.

Not too heavy,
not too volatile,
readable by people,
readable by AI,
and processable by other tools.

That is why it works.

---

In the end, Obsidian is not what matters.

Obsidian is a good tool.

It supports search and links, has a graph, and handles Markdown well.
I put these documents in my Obsidian PKM too.

But this is not an introduction to Obsidian.

Tools can change.

Whether you use Obsidian, write Markdown in VS Code, store it on GitHub, keep it in a local folder, or use Notion, the point is the same.

Do not abandon insights from AI conversations in a conversational state.

Make them documents, give them titles, assign them roles, and make them reusable.

The flow matters, not the tool.

---

Talking with AI makes me feel smarter.

To some extent, that is true.

AI organizes what I say,
shows me structures I did not see,
and gives names to scattered sensations.

But if I do not preserve them, most flow away.

The conversation was good, but my next action does not change.
There were good lines, but I cannot find them again.
There was insight, but it does not become a prompt.
My emotions were sorted out, but no lesson remains.
There was an idea, but it does not connect to a project note.

Then it ends as high-level chitchat.

That does not mean it is bad.

We need chitchat too.
We need to vent.
We need conversations we can simply let flow away.

But not every good conversation needs to disappear that way.

Important insights should be bottled.

For me, that bottle is Markdown.

---

If all you do is talk with AI, it ends as high-level chitchat.

Preserve important insights in Markdown, and they become thinking assets.

Conversations flow away.

Documents remain.

Conversations distill thought.

Documents make the distillate reusable.

Preserving something in Markdown does not mean making it pretty.

It means handing it to your future self.

The next time you encounter a similar situation,
the next time you need to write the same kind of message,
the next time you review the same research idea,
the next time you run the same workflow,
the next time you begin to waver again,

it makes the thought available for you to retrieve and use.

AI conversation lends you intelligence for the moment.

Markdown passes that moment on to your future self.

\newpage

## 11. lessons.md: Turning Experience into Reusable Principles

Left alone, experience remains as emotion.

That day was irritating.
That comment hurt a little.
That research idea felt like a missed opportunity.
That project grew far too large.
That message became needlessly tangled.
That automation was supposed to be convenient, but proved dangerous instead.

This is how experience remains.

Of course, emotion matters too.

Emotion is a signal.
It means something felt uncomfortable, that a standard shifted somewhere, and that there may be a reason to act differently next time.

But when experience remains only as emotion, it rarely changes the next action.

When a similar situation comes along, we react in much the same way.
Again, we handle it by feel.
Again, we let it pass, thinking, “It’ll probably be fine this time.”
Again, things become tangled in much the same way.

Having many experiences does not automatically produce wisdom.

Going through a lot and learning well are different things.

We must extract patterns from experience.
We must turn patterns into insights.
We must turn insights into principles.
We must be able to apply those principles to the next action.

For me, the file needed in the middle of that process is `lessons.md`.

---

`lessons.md` is not a diary.

A diary records experience.

What happened today.
Who said what.
How I felt.
What stayed with me.

It records things like these.

That has meaning in itself.

But `lessons.md` is a little different.

`lessons.md` records criteria for judgment extracted from experience.

What pattern did I see in this experience?
What will I do differently in a similar situation next time?
What trigger should make me recall this lesson?
Where should it apply, and where should it not?
What prompt would make AI execute this principle?
Can it become a repeatable procedure?

A diary preserves memory.

`lessons.md` preserves criteria for judgment.

They are different.

---

Suppose, for example, there was a situation involving group operations.

I believed I had made the right judgment.

Given the current circumstances, this direction was safe.
My group should proceed this way.
Sharing the information with the other person was the right thing to do.

But the other person reacted defensively.

At first, I get annoyed.

“I didn’t even say anything wrong, so why are they taking it that way?”
“I was sharing information. Why are they treating it like a unilateral decision?”
“What more am I supposed to say, and how?”

If it ends here, it remains emotion.

When a similar situation occurs, I may speak the same way and receive the same response again.

But moving this experience into `lessons.md` changes it.

Raw experience:

I shared unfinalized information in a group-operations context, but the other person received it as a decision being dictated to them and reacted defensively.

Pattern:

People sensitive to anxiety, autonomy, and accountability may react defensively when they feel a conclusion is being imposed on them.

Insight:

The same judgment can elicit different responses depending on how it is communicated.
Sometimes an information-sharing structure is safer than leading with the conclusion.

Rule:

When sharing unfinalized information, begin by saying that you are “sharing the current baseline.”
Separate your course of action from the other person’s options.
Leave responsibility for the final judgment with each person or group.
Mark uncertain information as “under review.”

Trigger:

Schedule changes.
Division of roles.
Sharing unfinalized information.
Situations with ambiguous accountability.
Situations in which the other person may react defensively.

Exception:

Emergencies.
Situations requiring clear instructions.
Situations in which I, as the person officially responsible, must decide.
Situations in which ambiguity would create even more confusion.

Reusable prompt:

Polish the KakaoTalk message below in Jisong’s voice.
Begin by clarifying that this is a sharing of information that has not yet been finalized, and separate my course of action from the other person’s options.
Keep the necessary action clear without making the other person feel that a decision is being dictated to them.
Mark uncertain points as “under review” or “subject to change.”

Writing it this way changes things.

![](../output/cncbook_images/CNC_gpt_image_10_Pasted_Image_1_0b47610b12.jpg)

_The moment when the central concern behind lessons.md: Turning Experience into Reusable Principles first takes shape._

One irritating experience becomes a tool that changes the next message.

---

This is the Wisdom Compiler.

Knowledge consists of rules that have already been organized.

Do not cross on a red light.
An IRB document needs a target population, variables to collect, privacy protections, and reasons for a waiver of consent.
In a research document, it is safest to write the full term and abbreviation together when an abbreviation first appears.
Materials containing personal information must not be uploaded to an external repository before IRB approval.

These are relatively explicit.

Wisdom is a little different.

With this professor, I should present a small feasibility check rather than a grand vision.
This research idea is interesting, but its endpoint is weak given the current data structure.
This person is not asking for information; they are looking for an exit from responsibility.
This sentence looks polite, but actually blurs accountability.
Moving this project into the active package now would consume too much energy.

Judgments like these are not simple memorized facts.

They are intuitions formed by seeing, experiencing, failing, and adjusting many times.

Wisdom is experience-based pattern recognition.

But left as it is, wisdom evaporates.

It seemed perfectly clear at the time, but fades with time.
When a similar situation arrives, we repeat the same mistake.
The emotion remains, but the principle does not.

That is why it must be compiled.

experience
-> pattern detection
-> insight
-> articulation
-> principle
-> checklist
-> prompt
-> workflow
-> validation through further experience

This flow is the Wisdom Compiler.

`lessons.md` is the compiler’s core file.

---

A good lesson is not a maxim.

This matters.

`lessons.md` is not a collection of plausible-sounding sentences.

“Communication is important.”
“People should be cautious.”
“We should make good use of AI.”
“Health comes first.”
“Make good choices.”

These sentences are not wrong.

But they are weak.

They are unlikely to change the next action.

A good lesson is more specific.

“Do not present unfinalized information as a decision.”
“When proposing a research idea to a professor, begin with a feasibility check rather than a grand vision.”
“If insights from AI conversations are not preserved in Markdown, you will have the same conversation again next week.”
“Even a good idea belongs in cold storage if you lack the energy to execute it now.”
“For high-risk work, do not trust AI output alone; inspect the source and result yourself.”

Sentences like these change behavior.

They can be used immediately when a similar situation arises.

The purpose of a lesson is not to sound impressive.

It is to change the next action.

---

The same applies to research.

The initial EstroFrame idea began with predicting perioperative estradiol washout.

At first, it was intriguing.

If estradiol is discontinued before surgery, how quickly does its blood concentration fall?
Would the washout curve differ by formulation, dose, and dosing interval?
Could it be predicted with a one-compartment pharmacokinetic model?
Could a simulator based on this be used for perioperative hormone management?

The idea itself was good.

But feedback from the professor revealed several things.

The endpoint might be weak.
It might be difficult to secure enough patients and observations for a perioperative cohort.
A prospective design would be too burdensome for a student trainee.
It might be safer to begin with retrospective validation using actual EMR data.

It would be a waste to preserve this experience only as, “The professor said the endpoint was weak.”

Turned into a lesson, it can be used for the next research idea too.

Raw experience:

The initial EstroFrame idea began with predicting perioperative estradiol washout, but the professor’s feedback exposed problems with the endpoint and feasibility.

Pattern:

However interesting a research idea may be, it lacks executability if the actual data, endpoint, patient volume, or availability of observations is weak.

Insight:

Novelty alone does not make a study.
A study needs a testable question, obtainable data, and a clinically meaningful endpoint.

![](../output/cncbook_images/CNC_gpt_image_10_Pasted_Image_2_ad122ce4e2.jpg)

_The moment when the flow of work becomes a concrete structure._

Rule:

Evaluate new research ideas first in terms of data source, primary endpoint, required variables, and retrospective feasibility.

Trigger:

When a new research idea occurs to me.
Before proposing it to a professor.
Before drafting IRB documents.
When I begin considering a prospective study.
When the idea keeps growing despite an ambiguous endpoint.

Exception:

Do not kill an idea too quickly during the initial brainstorming stage.
It can be placed in cold storage and evaluated for feasibility later.

Reusable prompt:

Evaluate the research idea below from a feasibility perspective.
Break it down into research question, primary endpoint, data source, required variables, likely limitations, retrospective feasibility, and a low-pressure way to propose it to a professor.
Do not expand the idea indiscriminately; narrow it to a focused question that can be tested with actual EMR data.

Now one round of feedback from a professor becomes a tool for evaluating the next research idea.

---

An experience of AI doing something foolish can become a lesson too.

This also matters.

`lessons.md` does not store only what I learn from people.
It also stores what I learn while working with AI.

For example, when I was building CleanText—the EMR distillation app—Gemini once behaved strangely.

At first, I thought it was a simple task.

“Do this for me.”

That was about it.

In my head, it was obvious.
It only needed to perform the necessary repository work and make a simple push.
There was an easy route, something as straightforward as `gh push`.

But Gemini made a strange mess of it.

It tried to touch files I had not instructed it to change.
It tried to create a new structure without properly understanding the existing one.
It tried to change file paths and names in odd ways.
It lost track of conditions established earlier.
And on a push operation that should have been simple, it went around in circles for ages about network permissions, authentication, access, and so on.

From a human perspective, it is infuriating.

“You can just do it.”

That is what you want to say.

But if this ends as “Gemini was stupid,” it remains emotion.

Turn it into a lesson, and the next task changes.

Raw experience:

During work on the CleanText repository, I assigned Gemini a simple task, but it failed to understand the scope and repository structure and became unnecessarily confused about uninstructed files, paths, and the push method.

Pattern:

Unless the scope, prohibitions, output location, reasons for changes, and verification method are explicit, a coding agent may overinterpret even a simple task or expand it in the wrong direction.

Insight:

An AI failure may not simply be a model-performance problem.
The lower the model’s performance, in particular, the more important operational instructions such as the working environment, prohibitions, checklists, and AGENTS.md become.

Rule:

When assigning repository work to a coding agent, specify the following.

- Which files it may modify
- Which files it must never modify
- Whether it must preserve the existing structure
- Whether it may create a new structure
- Where it must save the output
- What it must verify after making changes
- Whether it must record the commands it ran and the reasons for the changes
- When operations that change actual state—such as push, build, and delete—require human approval

Trigger:

- When assigning repository work to a coding agent such as Gemini or Codex
- When I catch myself thinking, “It’s simple, so it’ll figure it out”
- When the work involves file changes, builds, pushes, deployments, or deletions
- When the task reuses an existing repository structure
- When the model has lower performance or may easily lose track of a long context

Exception:

- A completely new toy project
- An experimental repository where failure does not matter
- A case in which the original is preserved and the scope is extremely small
- A case in which a person can inspect the diff immediately

Reusable prompt:

Before performing the repository task below, write a work plan.
It must include all of the following.

1. Files you will modify
2. Files you will not modify
3. Parts of the existing structure you will preserve
4. Files or folders you will create
5. Commands you will run
6. Reasons for the changes
7. Verification method
8. If there will be any state-changing operation such as push, build, or delete, request approval before executing it

Show me the plan first. Do not modify files or push anything before approval.

Stored this way, Gemini’s blunder does not end as a merely irritating incident.

It becomes an instruction to use the next time I assign work to a coding agent.
It becomes a rule for AGENTS.md.
It becomes a repository-work checklist.
It becomes part of a 300-line prompt for Codex.

At first, the question was, “Why can’t AI do this?”

But once turned into a lesson, the question changes.

“What scope and prohibitions should I give it up front next time?”

This is the power of `lessons.md`.

![](../output/cncbook_images/CNC_gpt_image_10_Pasted_Image_3_8f757ff5db.jpg)

_A scene showing the point where human judgment and AI execution diverge._

AI failures are not discarded either.

An AI failure is raw material for the next instruction.

---

`lessons.md` is powerful because it leads to prompts.

People find it difficult to apply the same principle perfectly every time.

I know the principles of a Jisong-style announcement.

State the purpose first.
Write the schedule, location, roles, and required materials clearly.
Mark uncertain information.
Do not be excessively deferential.
Write so the other person can act immediately.

But when I am tired, I miss things.

When I am rushed, the message grows long.
When I worry about the other person’s reaction, I become excessively indirect.
When I am annoyed, I become too forceful.
When I share uncertain information, accountability can become blurred.

So I turn the lesson into a prompt.

“Polish the announcement below in Jisong’s voice. State the purpose first, and clarify the schedule, location, required materials, and exceptions. Reduce excessive emotional expression, and make the action the recipient must take immediately visible. Mark uncertain information as [Confirmation Required].”

This prompt is not just a sentence.

It is an interface that makes AI execute principles I gained through repeated experience.

In other words, a prompt is the executable form of a lesson.

`lessons.md` stores principles, and `prompts.md` executes them.

---

When a lesson recurs, it becomes a workflow.

Suppose there is a lesson about handling research ideas.

“Validate a research idea first by its endpoint and data source.”

When this recurs, a procedure emerges.

1. Write down the idea freely.
2. Ask AI to divide it into problem, data source, endpoint, and feasibility.
3. Confirm whether the actual data exists.
4. Evaluate whether the primary endpoint is strong enough.
5. Decide whether the study should be prospective or retrospective.
6. Turn it into a low-pressure proposal that can be shown to a professor.
7. Convert it into an IRB document structure.
8. Mark uncertainties as [Confirmation Required].
9. Decide whether to move it into the active package or place it in cold storage.

This is no longer a single lesson.

It is a workflow.

The same procedure can be applied to a different research idea later.

Experience becomes a lesson,
a lesson becomes a rule,
a rule becomes a prompt,
and a prompt becomes a workflow.

Once repeatability and standards are clear enough, it may eventually become a tool.

For example, we could build a workflow that takes a research idea and automatically generates a feasibility report and IRB skeleton.
We could build a template that takes a draft announcement, converts it into Jisong’s voice, and checks for accountability risks.
We could create a prompt or script that takes an EMR note and extracts candidate research variables.

This is not simply note-taking.

It is the process by which experience becomes a tool.

---

But there are also dangers to watch for when creating lessons.

The first danger is overgeneralization.

It is dangerous to try to explain every situation on the basis of one or two experiences.

Someone reacted defensively.
It may be wrong to conclude from that that “everyone must be given the appearance of choice.”

In some situations, clear instructions are safer.
In an emergency, speed may matter more than choice.
When patient safety is at stake, clarity matters more than ambiguity.
When I am officially responsible, presenting everything too much like an option may create even more confusion.

That is why a good lesson needs exceptions.

A rule without exceptions is dangerous.

The second danger is turning emotion into a rule.

Turning a painful experience directly into a rule can produce bias.

“I don’t like this person” is not a lesson.
It becomes a lesson only when reframed as, “Under these conditions, this response may occur.”

This does not mean erasing emotion.

It means giving emotion structure.

The third danger is having too many rules.

Not every experience needs to become a lesson.

Too many rules can slow action instead.
Trying to document every emotion is exhausting.
Turning every conversation into a lesson turns `lessons.md` into a trash can.

Experiences worth putting in `lessons.md` are those likely to change a future action.

Experiences likely to recur.
Experiences in which mistakes are costly.
Principles that can later become prompts or workflows.
Judgments likely to matter again in relationships, research, medicine, development, or team operations.

![](../output/cncbook_images/CNC_gpt_image_10_Pasted_Image_8ae6d21d77.jpg)

_A visual summary of the conclusion of lessons.md: Turning Experience into Reusable Principles._

Preserving only these is enough.

---

Good lessons are updated.

No lesson is perfect from the beginning.

It can begin as v0.1.

For example, at first I might store this:

“Do not present unfinalized information as a decision.”

With more experience, I revise it.

“When the other person is sensitive to autonomy or accountability, and each person must still make their own judgment, do not present unfinalized information as a decision.”

This is more precise.

Later, I add an exception.

“However, clear instructions take priority in an emergency or when I, as the person officially responsible, must make the decision.”

Now it is safer.

In this way, a lesson becomes a living document.

It is not a fixed truth, but a versioned repository of judgment models.

I revise its conditions of application as I gain experience.
I add exceptions when it fails.
I change it when a better prompt emerges.
I connect it when a workflow emerges.
I mark it outdated when it no longer fits.

This matters.

A lesson is not a rule that traps me.

It is an updateable model that helps with the next judgment.

---

AI can assist with this process.

When I describe an experience, AI can extract patterns from it.

“Extract a lesson from this experience.”
“Divide it into pattern, insight, rule, trigger, and exception.”
“Turn this into a prompt I can use next time.”
“Check whether any part is overgeneralized.”
“Add exceptions.”
“Could this lesson become a workflow?”

I can ask questions like these.

But AI is not the source of wisdom.

The source of experience is the person.

AI gives structure to experiences I had, discomfort I felt, and patterns I observed repeatedly.

AI is good at turning raw experience into reusable structure.

But a person must judge which experiences matter, whether a principle can actually be trusted, where it applies, and how it should change the next action.

AI assists the compiler.

A person performs the final merge.

---

The ultimate purpose of `lessons.md` is not to collect clever things to say.

Its purpose is to improve the next action.

To reduce repeated mistakes.
To repeat good judgments.
To give structure to work previously done by feel.
To make AI execute my principles.
To stabilize my voice and criteria for judgment.
To organize research and projects more effectively.
To reduce defensive reactions in relationships.
To distinguish active packages from cold storage.
To turn long conversations and experiences into assets.

This is the role of `lessons.md`.

In a personal operating system, `lessons.md` is close to the judgment kernel.

It keeps me from thinking everything through from scratch every time.
It lets my present self reuse what I learned from my past self.
It passes my present experience on to my future self.

---

Experience does not become wisdom simply by accumulating.

Failing many times does not automatically make us wise.
Having many conversations with AI does not automatically create thinking assets.
Hearing many good things does not change the next action either.

Experience must be compiled.

When raw experience becomes a pattern,
the pattern becomes an insight,
the insight becomes a rule,
the rule meets triggers and exceptions,
and then becomes a prompt and workflow,

experience becomes a tool that can be used in the next situation.

A diary records experience.

`lessons.md` records the criteria for judgment derived from experience.

Left alone, experience remains as emotion.

Turn it into a lesson, and it becomes an asset that changes the next action.

\newpage

## 12. Active Packages and Cold Storage

I thought using AI would reduce the number of ideas I had.

More precisely, I thought it would quiet my mind a little by organizing the thoughts floating around inside it.

But that was not necessarily what happened.

In fact, the opposite was closer to the truth.

AI organizes thoughts.
But at the same time, it turns them into plausible projects far too quickly.

In the past, ideas were filtered out almost immediately.

This would take too long to build.
This would be hard because I would have to write all the code myself.
Documenting this would be a nuisance.
This would only be possible sometime later.

Because the cost of execution was high, ideas cooled naturally.

But once you begin using AI, that filter weakens.

An app idea occurs to you.
Talking with ChatGPT gives it structure.
Assigning it to Codex produces files.
A prototype emerges, however rough.
A README appears, then a folder, then a GitHub repository.

Suddenly, every idea looks like “something I can do.”

That is a good thing.

But it is also dangerous.

---

This was especially true of medical ideas.

When you deal with medicine every day, you keep noticing strange workflows.

Why are EMR notes so unstructured?
Why is it so difficult to use GAHT prescription records directly as research variables?
Why is it so difficult to see lab trends at a glance?
Why must patient explanations be repeated from scratch every time?
Why does chart review still require a person to scrape everything together by eye?
Why do practical workflows require so much manual labor despite the abundance of medical knowledge?

In the past, thoughts like these might have ended as mere thoughts.

With AI attached, things change.

Couldn’t this become an app?
Couldn’t this become a parser?
Couldn’t this become a Markdown workflow?
Couldn’t this become a variable-extraction tool for research?
Couldn’t this connect to a PK model?

Questions emerge,
documents emerge,
and repositories emerge.

As a result, my GitHub repositories kept multiplying.

anki, CNCbook, choonsik-workspace, codex-workspace, EstroFrame, mesbook, estroframe_research, CleanText, Pharaframe, CleanEMR, jisong_cloud, obsidian_jsbang, DiaFrame, Photo_jisong, YT_playlist, jisong.dev, AndroFrame, NeuroFrame, VoiceGrape.

And so on.

A rough count puts the total above twenty.

Of course, they do not all carry the same weight.

Some are experiments,
some are book projects,
some are research ideas,
some are medical workflows,
and some are merely shells that might be useful someday.

But an increase in repositories does not simply mean an increase in files.

It means an increase in the tabs open in my head.

---

The problem in the age of AI is not a shortage of ideas.

It is an excess of ideas.

With AI, every idea becomes plausible.

A Brunch Book idea becomes a table of contents.
An app idea becomes a README.
A research idea becomes an IRB skeleton.
A frustration noticed during clinical training becomes a workflow proposal.
A lesson learned from a relationship becomes a prompt.
An automation idea becomes a candidate script.

A thought that would once have passed with “I’ll do that someday” now looks like a real project.

![](../output/cncbook_images/CNC_gpt_image_11_Pasted_Image_1_cd53a52b15.jpg)

_The moment when the central concern behind Active Packages and Cold Storage first takes shape._

This is where the problem begins.

What looks possible and what must be done now are different things.

Fail to distinguish them, and the number of active packages explodes.

---

An active package is a project that is actually consuming energy now.

It is not merely a folder.
It is not merely a GitHub repository.
It is not merely a good idea.

It is work consuming my attention now.

There is an actual action to take this week.
There is a deadline or opportunity.
It may involve other people.
It requires an output.
I must take responsibility and carry it forward.
Leaving it undone nags at me.
It keeps running as a background process in my head.

That is an active package.

By my standards, more than three active packages at once is difficult.

No matter how hard I try, exceeding three is dangerous.

At present, the projects closest to active are CNC, Anki, and EstroFrame.

CNC is the Brunch Book project I am actually writing now.
Anki is tied to studying and is a system I actually need to use.
EstroFrame is a long-term axis connecting research, medicine, GAHT, EMR, and PK models.

Even these are already more than enough.

If I also make CleanText, CleanEMR, Pharaframe, NeuroFrame, VoiceGrape, DiaFrame, and every other medical AI idea active, the system will break.

Not because the ideas are bad.

Because my energy is finite.

---

When there are too many active packages, the body knows first.

Background processes keep running in my head.

Even when I rest, I do not feel rested.
While working on one project, I feel uneasy about another.
There are many documents, but nothing is finished.
AI output accumulates faster than my ability to execute.
I lose track of what I left unfinished in which repository.
The abundance of good ideas itself becomes a source of pressure.

And my physical condition deteriorates.

This is the most concrete part.

My thoughts keep running, but my body cannot keep up.
AI can produce drafts twenty-four hours a day, but I cannot review and judge them twenty-four hours a day.
AI does not tire, but I do.
AI can open many projects at once, but my attention cannot keep that many open simultaneously.

That is why managing active packages is not productivity management.

It is system protection.

It protects my body and attention.

---

This is where cold storage becomes necessary.

Cold storage is not a place for throwing things away.

This matters.

I am not saying we should discard good ideas.
I am saying we should store them where they cannot occupy our present selves.

Something good that I will not do now.
Something that may be useful someday but would be dangerous to make active now.
Something that could connect to medical AI but still lacks data or opportunity.
An app I could build, but which would displace other work if I built it now.
A good topic for a sequel to the Brunch Book that would disrupt the flow of the current manuscript.

These belong in cold storage.

In my case, more than forty ideas are stored in Reminders alone.

![](../output/cncbook_images/CNC_gpt_image_11_Pasted_Image_2_b5fc7d2ffc.jpg)

_The moment when the flow of work becomes a concrete structure._

Honestly, the thought of digging into them one by one is frightening.

Every one looks possible.
Every one seems as though it could be useful someday.
Every one looks as though a little push might produce something.

But if I open all of them now, I am doomed.

Cold storage is the structure that prevents this.

It does not kill ideas.
It simply keeps them from occupying my present self.

---

There is also warm storage in between.

But there is no need to make this overly complicated.

Warm storage holds things that are not active right now, but are likely to be revisited in the near future.

A research idea awaiting feedback from a professor, for example.
A project that currently lacks material but may be revisited after an upcoming clinical rotation or conversation.
Follow-up work that can be addressed immediately after CNC is finished.
An app idea connected to the medical kernel whose next action is not yet clear.

These are not completely frozen.

But they do not consume energy every day as active work does.

In the end, the important distinction is simple.

Will I do it now?
Will I revisit it soon?
Might I revisit it someday, but should I close it for now?

We must distinguish these three categories.

---

The more AI output accumulates, the more important this distinction becomes.

AI makes ideas plausible too quickly.

In the past, “an app I might build someday” existed only as an idea.

Now, in ten minutes, I can have an app name, feature list, README, folder structure, mock data, and prototype plan.

Then the brain is fooled.

“Isn’t this almost done?”

It is not.

Having a draft is different from making a project active.

A README does not make something a project.
A GitHub repository does not mean it is underway.
AI producing a plausible structure does not turn it into work for which I can take responsibility.

Forget this distinction, and every repository feels active.

The moment every repository feels active, nothing gets finished properly.

---

So I ask myself questions when I look at an idea.

Does this need to be done now?

Is there a deadline?
Have I made a commitment to someone?
Is an actual deliverable required?
Is the next action for this week clear?
Can I take responsibility for carrying it forward?
Can my current physical condition and energy sustain it?
Is it important enough to displace an existing active package?

If it does not pass these questions, it is not active.

Even a good idea goes into cold storage.

Or into warm storage.

This is not giving up.

It is how I protect my present self.

![](../output/cncbook_images/CNC_gpt_image_11_Pasted_Image_3_1ba4e60576.jpg)

_A scene showing the point where human judgment and AI execution diverge._

---

Another criterion for me is whether the idea connects to the medical kernel.

Because I deal with medicine every day, a central axis has ultimately emerged.

Medicine.
EMR.
GAHT.
Research.
Medical AI.
Hospital workflows.
Patient communication.
Chart review.
Clinical decision support.

Ideas strongly connected to this axis are more likely to move into active or warm storage.

EstroFrame, for example, is not merely an app idea.

It connects GAHT, estradiol labs, PK models, EMR variable extraction, research planning, and medical workflows.

That is why it can become a long-term active axis.

The same is true of CleanText and CleanEMR.

They connect to the effort to structure EMR notes and turn unstructured medical information into preprocessing for research or clinical care.

But some ideas, though interesting, may sit far from the central axis.

Those go into cold storage.

They may be useful later.
But they do not need to occupy the center of my life now.

Without this criterion, everything looks important.

---

Keeping few active packages does not mean having little ambition.

Quite the opposite.

To go far, we must reduce what we keep open now.

Even with many good ideas, pushing all of them at once prevents any from going deep enough.

AI expands.
But people must narrow.

AI helps divergence.
But execution must converge.

AI shows many possibilities.
But a person must choose.

What matters here is that choosing means taking responsibility.

Deciding to make a project active means allocating my time, body, and judgment to it.

Conversely, sending a project into cold storage does not mean the idea has no value.

It means I will not take responsibility for it now.

We need to understand this distinction.

---

Putting something in cold storage brings a little peace of mind.

Because I have not discarded it.

I documented it.
I gave it a title.
I can find it later if necessary.
I can open it again someday.

Then I have less need to keep holding it in my head.

This is especially important for divergent thinkers.

Trying to suppress ideas does not work very well.

They keep arising.
They connect to other things.
An app name suddenly comes to mind.
A feature structure becomes visible.
I sense that this might be useful later.

![](../output/cncbook_images/CNC_gpt_image_11_Pasted_Image_0f9286c4e9.jpg)

_A visual summary of the conclusion of Active Packages and Cold Storage._

What we need in such moments is not “Don’t think about it.”

We need a safe place to put it.

Cold storage does not kill divergence.

It is a buffer that keeps divergence from swallowing the present.

---

Without this structure, AI can make me busier.

AI can reduce work, but it can also create work.

That is because AI lowers the cost of possibility.

One thought becomes a document,
the document becomes a project,
the project becomes a repository,
and the repository calls forth another idea.

This flow itself is good.

But left unmanaged, it produces more open loops than outputs.

More open loops increase the system load.

At some point, despite using AI more, I become more tired.

It may seem strange, but it is entirely natural.

AI lowered the cost of execution; it did not eliminate the cost of my responsibility.

---

That is why a Personal AI OS needs active packages and cold storage.

The Inbox receives thoughts.
The Distiller extracts concepts from thoughts.
Markdown stores those thoughts.
lessons.md turns experience into principles.

And active/cold storage asks:

Will I do this now?

Without this question, a personal operating system becomes cumbersome.

Documents accumulate,
repositories multiply,
ideas proliferate,
and AI output piles up,
while execution itself grows hazy.

Then it is not an operating system, but open-tab hell.

---

Ideas do not need to be discarded.

But they must not all be executed now.

Preserve good thoughts.
Ask AI to structure them.
Document them.
Place them in cold storage when necessary.

Move what must be done now into an active package.
Put what will be revisited soon in warm storage.
Put what might be useful someday but should remain closed now in cold storage.

And keep the active set small.

Only as much as my body can sustain.
Only as much as my attention can take responsibility for.
Only as much as I can actually see through to the end.

Cold storage is not giving up.

It is a way of entrusting an idea to my future self in order to protect my present self.

Let divergence run free.

Entrust organization to AI.

Narrow execution.

\newpage

# Part 4. Redistributing Work

\newpage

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

\newpage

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

\newpage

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

\newpage

# Part 5. The Boundary of Automation

\newpage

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

\newpage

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

\newpage

# Part 6. Humans Outside the Average

\newpage

## 18. Neurodivergent Thinking Is an Antenna Outside the Average

AI is good at producing the average.

An average email.
An average report.
An average summary.
Average code.
An average presentation.
An average research proposal skeleton.
An average blog post.
An average way of solving a problem.

This is not a weakness of AI.

In fact, it is an enormous strength.

For many tasks, we no longer have to start from a blank screen.
AI quickly pushes us from 0 to 0.7.
It opens with that awkward first sentence,
turns scattered thoughts into a table of contents,
summarizes long documents,
and creates drafts, candidates, and skeletons.

Average outputs become cheap.

But when average outputs become cheap, the scarcity of average outputs themselves also declines.

In the past, simply being able to write a reasonably good, above-average report quickly was an advantage.
Writing emails better than average,
organizing materials better than average,
and making presentations better than average were enough to constitute a job.

Now AI quickly supplements some of those abilities.

Then where does the value left to humans move?

I think one answer is questions outside the average.

What do you find strange?
Which problem will you look at?
Which domains will you connect?
What will you judge to be worth automating?
Which average answer will you sense does not fit your situation?
At which result will you stop because you cannot take responsibility for it?

The cheaper AI makes the average, the more valuable a coordinate system outside the average becomes.

---

In the previous chapter, I said that human-in-the-loop is not decoration.

I said it is not a procedure in which a person gives something a cursory look at the end, but a structure that defines when, where, by what criteria, and with what responsibility a person intervenes.

But a good human-in-the-loop needs more than criteria.

It also needs a sensibility.

A sense that something is strange.

A sense that something is too polished, yet strange.
A sense that the form is correct but the substance is empty.
A sense that an answer is average but misaligned with my situation.
A sense that there may be an exception AI missed.
A sense that this workflow probably should not be done this way in the first place.

AI is good at producing average answers.

Detecting signals that deviate from that average is the human's role.

And some people are unusually sensitive to these signals outside the average.

This is where I think about neurodivergent thinking.

---

Neurodiversity is a perspective that recognizes differences in people's neurological and cognitive functioning.

What matters in this chapter is not a diagnosis.

What matters is the ability to perceive the world in ways different from the average mode of thought.

Neurodivergent thinking often does not automatically synchronize with average social rules or default workflows.

It catches on things others simply pass over.
It finds repeated inefficiency hard to tolerate.
It is sensitive to situations where responsibility is ambiguous.
It quickly sees inconsistencies in patterns.
It goes deeply into subjects of interest.
It connects domains that seem far apart.
It values structural consistency more than social convention.
It does not take defaults that others consider obvious for granted.

In an established organization, this may be seen as inconvenient.

Why are they so sensitive?
Why can't they just let it go?
Why do they keep questioning the structure?
Why can't they just do a rough job like everyone else?
Why do they suddenly make such an unexpected connection?

It may be viewed this way.

And it really can be exhausting.

An antenna outside the average does not operate only in admirable ways.
It picks up too many signals,
holds on even to unnecessary contradictions,
and spends energy on things that do not bother others.

But in the AI era, the meaning of this sensibility changes.

The cheaper AI makes average outputs, the more important the ability to detect signals outside the average becomes.

AI produces the average.

Humans provide the coordinate system.

The antenna outside the average becomes the starting point for creating that coordinate system.

---

Most systems are designed around the average person.

Schools, hospitals, organizations, administration, meetings, documents, and evaluation methods are generally tailored to average cognitive styles.

Many people adapt to those systems naturally.

They simply assume that is how things are and move on.

But neurodivergent thinking may not automatically synchronize with those defaults.

So questions arise.

Why is a person doing this by hand?

Why is this information entered three times?

Why is there someone with influence but no responsibility?

Why are important variables in the EMR but unavailable for research?

Why are the document shown to the professor, the IRB document, and the actual analysis plan disconnected from one another?

Why is the same patient explanation repeated every time when there is no structured tool?

Why are announcements always written ambiguously and cause misunderstandings?

Why do we discard a good conversation with AI instead of saving it?

Why is a person reading an error log from beginning to end?

Why does a person manually extract the same information from every paper PDF?

These can be exhausting questions in an established organization.

But from an AI-era builder's perspective, they are extremely important questions.

That is because such questions become the starting point for workflow improvement and automation.

Sometimes discomfort is not mere annoyance.

![](../output/cncbook_images/CNC_gpt_image_18_Pasted_Image_1_518f2221b5.jpg)

_The moment when the central concern of Neurodivergent Thinking Is an Antenna Outside the Average first takes shape._

Discomfort can be a signal that a structure is wrong.

---

The ability to detect strangeness is the starting point of automation.

A person keeps copying the same data.

Strange.

The same announcement is rewritten from scratch every time.

Strange.

Feedback from the professor is not structured for the next version.

Strange.

Information already in the EMR is manually reorganized into research variables.

Strange.

A valuable insight gained in conversation with AI is not preserved as a document.

Strange.

A person reads a raw code error log from beginning to end.

Strange.

A person manually extracts the research question, endpoint, and variable from every paper PDF.

Strange.

Someone must feel that these things are strange before a workflow can change.

Many people simply call this work.

But some people catch on it.

“Couldn't this be automated?”
“Isn't this structure wrong?”
“Does a person really have to keep doing this?”
“Couldn't we turn this into a document or workflow?”
“This information already exists somewhere else, so why enter it again?”
“Aren't these actually the same problem?”

AI helps when the user defines the problem.

But detecting what the problem is remains the human's role.

You can tell AI, “Find something strange.”

But what kind of world you find strange in the first place begins with your own sensibility.

---

One strength of Neurodivergent thinking is the ability to connect domains that seem far apart.

Things that appear unrelated on the surface connect as a single structure.

Creating academy teaching materials.
OCR and Excel automation.
LLM workflow.
EMR chart review.
GAHT research.
PK model.
A research proposal sent to a professor.
A team announcement.
Defensive reactions in human relationships.
active package and cold storage.
Turning AI conversations into markdown.

In average thinking, each may remain separate.

An academy job is an academy job.
An EMR is an EMR.
A Brunch Book is writing.
Human relationships are human relationships.
AI is AI.
Research is research.

But viewed structurally, similar patterns emerge.

There is raw input.
Semantic classification is needed.
Decision criteria are needed.
A person is doing repetitive work.
AI can perform the initial organization.
A person must bear final responsibility.
Turning it into a workflow makes it reusable.

Then different experiences are grouped into one model.

Creating academy teaching materials becomes a model for reallocating work with AI.
EMR chart review becomes a problem of elevating the raw layer to the semantic layer.
Experiences in human relationships become a communication protocol.
Feedback from a professor becomes a research plan revision workflow.
A long conversation with AI becomes a markdown knowledge system.
GAHT and the PK model become a research workflow called EstroFrame.

This connection does not happen automatically.

But once the connection is made, AI turns it into an output.

AI becomes an amplifier that turns perception outside the average into documents, code, protocols, workflows, and prototypes.

---

Divergent thinking produces many ideas.

Connections appear,
analogies come to mind,
problems become visible,
possibilities for improvement become visible,
a new app name appears,
a research question appears,
a document title appears,
and a workflow comes to mind.

Without AI, divergent thinking often becomes a burden.

There are many ideas but no outputs.
They connect in the mind but are not documented.
It is hard to know where to begin.
There is not enough energy to execute everything personally.
Having too many thoughts actually makes it harder to focus.

AI reduces this bottleneck.

When you throw it a thought, AI creates a structure.

An idea becomes a document title.
An intuition becomes a core concept.
An experience becomes a lesson.
Repetitive work becomes a workflow.
A workflow becomes a prompt.
A prompt becomes a prototype.
A research idea becomes an IRB skeleton.
An EMR problem becomes a variable extraction plan.
An experience in human relationships becomes a communication protocol.

In other words, when divergent thinking meets AI, it becomes a prototype factory.

In the past, turning even one idea into a document required a great deal of energy.

Now AI rapidly creates drafts, structures, candidates, checklists, and code skeletons.

The output bandwidth of divergent thinking expands.

That is good.

But another problem emerges here.

---

Divergent thinking paired with AI can become too fast.

In the past, some ideas were filtered out naturally because execution costs were high.

They were too bothersome to pursue.
Making the document was too hard.
Writing the code was too difficult.
There was no time to organize the materials.
Creating a draft felt so daunting that the work never began.

But AI lowers those barriers.

Every idea becomes a plausible draft.
Every project looks worth starting.
Every app seems buildable.
Every research question looks like an IRB draft.
Every writing idea seems capable of becoming a chapter.

This is dangerous.

An increase in what appears possible does not increase what I can handle.

![](../output/cncbook_images/CNC_gpt_image_18_Pasted_Image_2_bc164185f9.jpg)

_The moment when the flow of work turns into a concrete structure._

AI lowers the cost of possibility.

But my time, physical stamina, attention, and capacity for responsibility remain unchanged.

So the active package explodes.

There are too many projects,
documents multiply without narrowing execution,
prototypes increase while finished products remain few,
and the one or two things that truly matter get pushed back.

This is a risk that must be managed whenever neurodivergent thinking meets AI.

An antenna outside the average is valuable.

But if the antenna turns every signal into a project, the system crashes.

---

That is why active package and cold storage are necessary.

Ideas do not have to be discarded.

But not every idea has to be executed now.

I think it is useful to divide ideas into three tiers.

Active Package.

A project being actively advanced right now.

It has a deadline or opportunity,
a realistic output,
a clear next action,
a connection to other people,
and it is something I can take responsibility for and carry forward.

There should be few active packages.

One or two is appropriate.

More than that increases system load.

Warm Storage.

An idea that will not be executed immediately but can be revisited in the near future.

It is important but still lacks materials,
must wait for the right timing,
or could become active after a little more validation.

Cold Storage.

A good idea that will not be executed now.

It is interesting,
may be useful someday,
and can be entrusted to my future self,
but would become a burden if made active now.

Cold storage is not abandonment.

It is a way of entrusting an idea to my future self in order to protect my present self.

Cold storage is especially important in the AI era.

That is because AI makes every idea look like an output.

---

Neurodivergent thinking can be a strength.

But a strength becomes a strength when it is managed.

The first strength is pattern detection.

It quickly sees recurring structures.

This task has the same inputs and outputs every time.
This conflict occurs whenever responsibility becomes unclear.
This research idea falters whenever its data source is weak.
These documents can actually be created from the same template.

The second strength is anomaly detection.

Why does a person keep copying this information?
Why isn't this note structured?
Why does this decision have no accountable owner?
Why is this research's vision growing while its endpoint is not?

The third strength is deep focus.

It goes deeply into subjects of interest.

GAHT and the PK model.
EMR structuring.
AI workflow.
A markdown knowledge system.
A human-relationship protocol.
The direction of a medical AI builder.

The fourth strength is connecting domains.

The academy teaching-material workflow and AI work reallocation.
EMR chart review and the raw layer problem.
Experiences in human relationships and a communication protocol.
Research feedback and a feasibility checklist.
AI conversations and lessons.md.

The fifth strength is resistance to defaults.

It is not automatically persuaded by “because this is how we have always done it.”

This may be seen as inconvenient in an organization.

But it is a strength for a workflow builder.

---

But there are also risks.

neurodiversity must not be romanticized.

Thinking outside the average does not automatically become genius.

Excessive divergence is a real problem.

There can be too many ideas.
It becomes even more dangerous when AI makes every idea plausible.

Management principles are necessary.

Reduce active packages to one or two.
Send the rest to warm/cold storage.
Review them periodically.

Over-structuring is also a problem.

There is a temptation to turn every experience into a model.

But not every experience needs to become a document or system.

Structure only what recurs.
Put only what changes the next action into lessons.md.
Simple emotional release does not need to be systematized.

It is also dangerous when design outpaces execution.

AI creates documents and structures quickly.

But creating a structure and executing it are different things.

Check whether every document has a next action.
Active documents must connect to real actions.
Structuring that produces no output should be sent to cold storage.

![](../output/cncbook_images/CNC_gpt_image_18_Pasted_Image_3_45b1ddd365.jpg)

_A scene showing where human judgment and AI execution diverge._

There is also friction with average society.

Questions outside the average are valuable, but they are not welcomed in every situation.

In an organization, timing, expression, authority, and responsibility matter.

Sometimes a problem should be softened into information sharing and a question rather than pointed out directly.
Sometimes the other person's responsibility and freedom of choice must be separated.
Sometimes it must be reduced to a suggestion that offers immediate practical help.

Excessive self-confidence also requires caution.

Seeing a pattern does not mean it is always correct.

When AI organizes it persuasively, confidence may grow even stronger.

So a pattern should remain a hypothesis.

It must be validated with actual data and responses.

Exceptions must be preserved.

Overgeneralization must be guarded against.

---

For Neurodivergent thinking and AI to combine well, roles must be divided.

The human detects strangeness.
Asks questions.
Connects domains.
Sets the problem's coordinate system.
Judges importance.
Separates active from cold.
Bears final responsibility.

AI organizes thoughts.
Documents them.
Creates candidates.
Creates tables.
Turns them into workflows.
Turns them into prompts.
Creates prototype drafts.
Creates code skeletons.
Summarizes materials.
Organizes connections among concepts.

Tools execute.

OCR.
API.
CLI.
script.
database.
automation.
document generator.
validator.

A good combination follows this flow.

neurodivergent antenna
-> AI structuring
-> tool execution
-> human judgment
-> reusable workflow.

When this structure works, divergent thinking does not remain mere distraction.

It becomes a production system.

---

When AI makes average answers cheap, the value of average answers themselves declines.

Anyone can create a decent email.
Anyone can create a decent report.
Anyone can create a decent presentation.
Anyone can create a decent code draft.
Anyone can create a decent research proposal skeleton.

Then where does the difference arise?

The difference arises from the question.

Which problem are you looking at?
Which workflow do you find strange?
Which data do you connect?
Which domains do you combine?
Which objective function do you provide?
Which exceptions do you detect?
Which outputs do you consider worth creating?

A good question is not simply an impressive question.

A good question leads to a workflow.

“Can AI revolutionize medicine?” is too broad.

“Can we structure GAHT prescription route, dose, interval, and lab timing from EMR notes and use them to analyze estradiol prediction error?” becomes a workflow.

“Can AI help us study well?” is vague.

“Can we OCR a workbook PDF into a question database, tag questions by concept, type, and difficulty, and create personalized sets of questions based on mistakes?” becomes an actionable question.

What AI does well is produce average answers.

What humans must do is provide the coordinate system.

And questions outside the average change that coordinate system.

---

This is also why this subject matters to me.

I tend not to let experiences simply pass.

Even conflict with another person does not remain merely an unpleasant experience.

I find myself thinking about why a defensive reaction arose,
where responsibility became blurred,
which expression infringed on the other person's autonomy,
and what structure I should use to speak next time.

A research idea does not end as merely an interesting thought either.

I look at what the endpoint is,
whether there is a data source,
what the feasibility is,
and what structure would be required to turn it into an IRB document.

An EMR does not look like merely a hospital record either.

I see which information is buried in an unstructured state,
what can be turned into a structured variable,
and which part is the bottleneck in chart review.

A conversation with AI does not end as mere chatter either.

I think about whether it should be preserved in markdown,
whether it can become a lesson,
whether it can become a workflow,
and whether to move it into the active package or send it to cold storage.

This can be exhausting.

But in the AI era, that exhaustion can become an asset.

That is because AI helps with the organization.

In the past, I had to process all these perceptions alone.

Now I can throw them to AI.

“Turn this experience into a lesson.”
“Divide this idea into a research question, variables, and feasibility.”
“See whether this discomfort is a problem that can be automated.”
“Judge whether this conversation is worth documenting.”
“Sort these projects into active, warm, and cold.”

AI becomes an external cortex that turns my perception outside the average into actual outputs.

Rather than a tool that gives answers, it is a device that structures perception.

---

This sensibility is also important for a medical AI builder.

Medical settings contain a great deal of unstructured information and repetitive work.

EMR note.
lab trend.
medication history.
problem list.
referral note.
discharge summary.
chart review.
IRB document.
patient education.
research variable extraction.

Most people simply accept these as medical work.

![](../output/cncbook_images/CNC_gpt_image_18_Pasted_Image_8150ad15ac.jpg)

_A scene that visually summarizes the conclusion of Neurodivergent Thinking Is an Antenna Outside the Average._

But a workflow builder sees them differently.

Couldn't candidates for the problem list be extracted automatically from this note?
Couldn't the medication history be turned into a structured variable?
Couldn't the lab trend be summarized at a glance?
Couldn't GAHT prescription records be turned into pharmacokinetic model inputs?
Couldn't chart review be turned into a workflow for creating a research dataset?
Couldn't patient explanations be supported with templates and AI drafts?

These questions do not arise from average medical knowledge alone.

Medical knowledge, a sense for systems, a sense for automation, and discomfort with unstructured information must combine to produce them.

At this point, the combination of a neurodivergent antenna and an AI workflow builder becomes powerful.

A medical AI builder is not a model worshiper.

It is someone who detects strange flows of information in medical settings,
finds the parts that can be structured with AI and tools,
and keeps humans wherever patient safety and privacy are at stake.

---

An antenna outside the average is exhausting if simply left switched on.

So it needs an operating method.

First, do not execute a signal immediately.

Detecting something strange does not mean immediately turning it into a project.

Record it first.

Idea.
Problem detected.
Domain connection.
Automation candidate.
Research question candidate.

Then divide it into active, warm, and cold.

Second, have AI structure it.

Divide this idea into problem, input, output, workflow, and risk.
Analyze whether this discomfort is a problem that can be automated.
Evaluate this research idea by data source, endpoint, and feasibility.
Organize this experience into a lesson, rule, and prompt.

Third, narrow the candidates for execution.

Is there a reason to do it now?
Is there a deadline or opportunity?
Is there a real output?
Can I take responsibility for it?
Is it worth displacing another active package?

Fourth, review periodically.

Ideas that arose this week.
The status of active packages.
Things to send to cold storage.
Things with a next action.
Things that can be deleted.
Lessons to document.
Things to turn into prompts or workflows.

Fifth, account for physical condition and energy levels.

Even a good idea cannot be executed without energy.

Am I tired now?
Have I slept enough?
Is my emotional load high?
Are there clinical rotations, exams, or research commitments?
Are there already too many active packages?

In the AI era, we must consider not only an idea's feasibility but also our own system load.

A sustainable workflow matters.

---

I do not want to romanticize Neurodiversity.

Thinking outside the average can be a strength, but it does not automatically become achievement.

Having many thoughts alone becomes distraction.

Making many connections alone becomes overinterpretation.

Creating many structures alone delays execution.

Detecting many strange things does not mean you are always right.

Sometimes I may simply be sensitive.
Sometimes the organization may have its reasons.
Sometimes the cost of automation may exceed its benefit.
Sometimes this may not be the right time to speak.
Sometimes it may be a good idea but not mine to pursue.

That is why an operating method is needed.

Diverge freely.

Entrust organization to AI.

Narrow execution.

Humans validate.

Humans bear responsibility.

Without these principles, a neurodivergent antenna can become not a tool that saves a life, but a device that overloads it.

---

The people who thrive in the AI era will probably not simply be those who know the most.

That is because AI rapidly supplements knowledge.

But that does not mean nothing remains for humans.

On the contrary, questions become more important.

What do you find strange?

Which average answer do you consider insufficient?

Which domains do you connect?

For which problem do you redraw the coordinate system?

What will you automate, and what will you not automate?

Which results will you take responsibility for?

AI makes average outputs cheap.

So questions and perceptions outside the average become more valuable.

Neurodivergent thinking is an antenna that detects signals outside the average.

An LLM is an amplifier that turns those signals into documents, code, protocols, workflows, and prototypes.

But divergent thinking must be managed.

Diverge freely.
Entrust organization to AI.
Narrow execution to one or two things.
Put the rest in cold storage.
Leave validation and responsibility to humans.

AI produces the average.

Humans provide the coordinate system.

And sometimes, a person who does not fit the average well sees a new coordinate system sooner.

\newpage

## 19. Let AI Diverge, Keep Execution Narrow

Before AI, there were ideas I closed off because they were too much trouble.

The thoughts did occur to me.

“Couldn’t this be made into an app?”
“Wouldn’t it be good to write about this experience?”
“With just a little refinement, couldn’t this research question become an IRB draft?”
“Couldn’t this task be automated?”
“If I documented this conversation, couldn’t I reuse it later?”

But that was where they stopped.

Turning them into documents was too much trouble.
Making an outline was too much trouble.
Writing the code was difficult.
There was no time to organize the materials.
Even creating the file structure was exhausting.
It took too much energy just to open a draft.

So many ideas were filtered out naturally.

Because the cost of execution was high.

But once AI entered the picture, this filter weakened.

Now, if I toss out a single idea, AI immediately makes something.

A proposal.
An outline.
A document title.
A manuscript draft.
An app name.
A README.
A code skeleton.
An IRB structure.
Candidate variable tables.
An analysis plan.
An illustration prompt.
A presentation outline.
A workflow checklist.

They appear in an instant.

An idea that I could not even have started before now looks like a project with a plausible folder, documents, and plan.

This is the problem.

AI lowers the cost of possibility.

But it does not increase my energy for execution.

---

At first, this feels like an unqualified blessing.

A thought that had existed only in my head becomes a document.

A source of discomfort acquires a conceptual name.

A vague research idea gets divided into a research question, endpoint, variable table, and analysis plan.

An idea for a Brunch Book becomes a chapter card,
the chapter card becomes a manuscript,
the manuscript becomes an illustration prompt,
and the illustration prompt leads to a publication checklist.

Hand it to Codex, and even the repo comes alive.

Files appear,
the structure takes shape,
a README appears,
a script appears,
and test commands are added.

Before, I had to steel myself to start even one project.

Now, a few conversations are enough to create the shell of a project.

This is good.

Really good.

Honestly, there is a thrill in lying in bed, saying “Do it,” and watching something come into being.

But at some point, something strange happens.

Everything looks possible.

EstroFrame looks possible.
CleanEMR looks possible.
EMRPilot looks possible.
Pharaframe looks possible.
DiaFrame looks possible.
NeuroFrame looks possible.
A Brunch Book looks possible.
Anki automation looks possible.
ConnieChoon looks possible.
Documenting an AI philosophy looks possible.
A medical AI builder manifesto looks possible.

The number of things that look possible grows.

And things that look possible deceive people.

Just because something looks possible does not mean it should be done now.

Just because something looks possible does not mean I can handle it.

Just because something looks possible does not mean it should be promoted to an active project.

AI makes an idea look like a deliverable.

But the existence of a document does not mean the work has progressed.

---

When AI output accumulates, a peculiar illusion arises.

It feels as if I have done something.

A document exists.
An outline exists.
Code exists.
A proposal exists.
A repository exists.
Markdown files pile up.
The project has a name.

Then my brain says,

“Oh, this has come along quite a bit, hasn’t it?”

But in reality, it may not have.

I have not shown it to my professor.
I have not submitted the IRB.
I have not accessed the data.
The code is not being used by actual users.
I have not published the writing.
I am not maintaining the app.
I have not reviewed patient safety and personal information protection.

AI output makes it easy to begin.

But it does not take the place of completion.

Creating a draft and taking responsibility for it through to the end are different things.

If I miss this distinction, the number of documents rises while the number of completions falls.

Projects multiply, while actual execution remains unfocused.

Then the system load increases.

---

I want to use the term system load.

Simply saying that I am busy is not enough.

As the number of active packages grows, so does the number of background processes in my head.

I need to work on the Brunch Book.
I need to organize EstroFrame.
The CleanEMR idea is good too.
I need to fix up Anki.
I need to revive ConnieChoon.
I need to organize the AI settings.
I need to think about my medical career.
I need to read papers.
I need to do my clinical rotations.

Even when I am not actually doing those things, they keep running in my head.

![](../output/cncbook_images/CNC_gpt_image_19_Pasted_Image_1_9f29b9fc5d.jpg)

_The moment when the central concern of Let AI Diverge, Keep Execution Narrow first takes shape._

Even when I rest, it does not feel as if I have rested.

Because there are too many open tabs.

The problem in the age of AI is not a lack of ideas.

It is an excess of ideas.

More precisely, it is an excess of AI output.

Thoughts become documents too quickly,
documents look like projects too quickly,
and things that look like projects pretend to be active too quickly.

That is why a personal operating system is necessary.

What people who use AI well need is not more AI output.

They need the ability to classify output, close it, store it, and narrow execution.

---

Divergence is necessary.

I do not want to view divergence as a bad thing.

Divergence creates new connections.

My experience producing cram school textbooks connects to a model for reallocating work with AI.
EMR chart review connects to the raw layer problem.
GAHT and a pharmacokinetic model connect to EstroFrame.
Experiences in human relationships connect to a communication protocol.
AI conversations connect to a Markdown knowledge system.
The Brunch Book connects to a record of a personal AI operating system.

Connections like these come from divergence.

The problem is not divergence itself.

The problem arises when I try to execute everything that has diverged.

Divergence can be broad.

Execution must be narrow.

Here, the title needs to be unpacked a little more precisely.

I say, “Let AI diverge,” but in truth, divergence begins with a person.

A person senses that something is strange.
A person asks a question.
A person connects domains.
A person creates a coordinate system outside the average.

AI amplifies that divergence.

It turns a vague thought into a document,
a document into a table,
a table into a workflow,
a workflow into a prompt,
and a prompt into a prototype.

So, to put it more precisely:

Diverge freely with AI.

But people narrow the execution.

---

What is needed at this point is an active package.

An active package is a project on which I am actually spending energy right now.

It is not merely an interesting idea.

It does not mean that a file exists.
It does not mean that a document exists.
It does not mean that a repo exists.
It does not mean that the name sounds impressive.

An active package is work that currently occupies my attention and responsibility.

It has an actual action this week.
It has a deadline or an opportunity.
The next action is clear.
It has an actual deliverable.
It may be connected to other people.
It is manageable with my current energy.
I can take responsibility for it and carry it forward.

It must pass these conditions to be active.

There should be few active packages.

One or two is safest.

Even at most, going beyond three is dangerous.

Because an active package is not merely an item on a list.

It is a process running in the foreground of my mind.

If there are too many foreground processes, the system slows down.

---

Then what should happen to the remaining ideas?

They do not need to be discarded.

But they must not be promoted to active.

This is where warm storage and cold storage are needed.

Warm storage is for ideas I will revisit in the near future.

Something important but not yet ready.
Something awaiting materials or feedback.
Something that can become active when the timing is right.
Something that can be reassessed at the next review.

Cold storage is for ideas I will not execute now.

Something good, but not for now.

Something interesting, but not an immediate task.
Something that may be useful someday, but would become a distraction if opened now.
Something with neither a deadline nor a responsibility attached.
Something that can be documented and forgotten.

Cold storage is not giving up.

I already said that in Chapter 11.

Here, I want to put it a little differently.

Cold storage is a firewall for the age of excessive AI output.

When AI makes every idea look like a project, cold storage says,

“Good. But not now.”

![](../output/cncbook_images/CNC_gpt_image_19_Pasted_Image_2_133aeac7bc.jpg)

_The moment when the flow of work turns into a concrete structure._

“I will save it. But I will not execute it.”

“I will entrust it to my future self. I will not let it occupy my present self.”

Cold storage is a space that legitimizes “good, but not doing it now.”

Without this space, every good idea attacks my present self.

---

A Personal AI Operating System is a structure for managing this flow.

It sounds grand, but it is actually simple.

I detect a signal in reality.

“Something is strange here.”
“This could be something to write about.”
“Could this become a research question?”
“Isn’t this a candidate for automation?”
“This is a lesson I can use again later.”

Then I talk with AI.

AI structures the thought.

It turns it into a key sentence,
creates title candidates,
creates an outline,
creates candidate variable tables,
proposes a workflow,
turns it into a prompt,
and creates a prototype skeleton.

I save what matters in Markdown.

I define the role of the document.

Is it a manifesto?
A concept note?
A lesson?
A prompt?
A workflow?
A project note?
A cold storage note?

Then I divide them into active, warm, and cold.

Active connects to a next action.

Cold is stored and forgotten.

I revisit it during the weekly review.

What recurs becomes a lesson, prompt, workflow, or tool.

The key to this flow is not executing a thought immediately.

First, capture the thought.

Then structure it.

Then classify it.

Then decide whether to execute it.

---

It is also important to separate daily capture from weekly review.

Trying to organize every thought perfectly every day is exhausting.

It is not sustainable.

Daily capture can be loose.

An idea that came to mind that day.
A link to an AI conversation.
A key sentence.
A candidate document title.
Something to organize later.
A workflow that felt inconvenient.
A new research question.
An app name that suddenly came to mind.

It is enough simply to catch them.

The degree of polish does not matter.

The purpose is not to lose them.

The weekly review, however, needs to be a little more rigorous.

Once a week, I need to empty the inbox.

What new ideas emerged this week?
What are the current active packages?
Are there more than one or two?
Is there a reason to do this now?
Is there a next action?
What should go to cold storage?
Is there a lesson to keep?
Is there a prompt to save?
Is there something that can become a workflow?
What is the state of my energy?

The weekly review is not a ritual for productivity.

It is maintenance time for cooling down overheated AI output.

It is a time to cool the heat of the possibilities AI has created and leave only what I will actually execute now.

---

There is one more important criterion here.

The medical kernel.

I cannot do everything.

Then I need an axis for deciding what to promote to active.

For me, that axis ultimately is medicine.

Medicine.
Patients.
EMR.
GAHT.
Endocrinology.
Research.
Medical AI.
Hospital workflows.
Clinical decision support.
Chart review.
Patient communication.

When an idea arises, I ask:

Does this idea connect to the medical kernel?

If it does, it may be promoted to active or warm.

EstroFrame.
CleanEMR.
EMRPilot.
GAHT prescription structuring.
EMR note summarization.
Patient education templates.
Research variable extraction.
Lab trend summaries.

These connect to the medical kernel.

Of course, writing and projects that are not directly connected to medicine can also be meaningful.

Work that organizes my current AI operating system, like the Brunch Book, can in fact be important as well.

But when promoting something to an active package, I need to look at the central axis.

Where is this taking my present self?

Does this connect to my long-term direction?

Is this important enough to displace another active package?

![](../output/cncbook_images/CNC_gpt_image_19_Pasted_Image_3_9065ba8f42.jpg)

_The moment that shows where human judgment and AI execution divide._

What AI tells me is possible and what I should do now are different things.

---

It is also important not to let documentation replace execution.

When I use AI, documents are created too easily.

This is good, but dangerous.

The existence of a document does not mean that the project has progressed.

Having a manuscript draft does not mean it has been published.
Having an IRB skeleton does not mean the study has been approved.
Having a README does not mean the app is complete.
Having candidate variable tables does not mean a dataset has been created.
Having a workflow document does not mean an actual habit has changed.

That is why an active document must always have a next action.

What will I do next?

Will I send it to my professor?
Will I organize the files?
Will I run the code?
Will I check whether the data can be accessed?
Will I publish the manuscript?
Will I share it with someone?
Will I run a sample test?
Will I schedule a review?

If there is no next action, that document is not active.

It may be a good document.

But it is not an active package.

Such a document can be sent to cold storage.

Documentation and execution must be distinguished.

---

Letting AI diverge does not mean expanding every random thought without limit.

In fact, it means the opposite.

To let AI diverge freely, there must be a structure that narrows execution.

At the divergence stage, proceed freely.

Offer up an idea.
Ask AI to generate titles.
Ask about possible structures.
Organize the expected output.
Examine the risks and opportunities.
See whether it connects to the medical kernel.
See whether it can be made into a workflow.

Then narrow it down.

Will I do it now?
Will I do it this week?
Is there a deadline?
Is it connected to another person?
Is there an actual deliverable?
Can I take responsibility for it?
Do I have the energy?
Is it worth displacing another active package?

Divergence without narrowing is overload.

Narrowing without divergence is impoverishment.

Both are necessary.

AI amplifies divergence.

People choose what to execute.

---

This principle also connects to neurodivergent thinking.

An antenna outside the average picks up many signals.

It sees what is strange about workflows that others simply pass over.
It sees connections between domains.
It sees recurring patterns.
It sees contradictions in defaults.
It sees possibilities for new projects.

This is a strength.

But if I try to process every signal the antenna picks up right now, I collapse.

Not every signal should become an action item.

Some signals become lessons.
Some signals become prompts.
Some signals become concept notes.
Some signals go to cold storage.
Only some signals become active packages.

AI structures the signals.

But it is a person who decides the fate of each signal.

This is operations.

---

This is how I want to work.

Diverge freely.

When a strange thought occurs to me, I do not suppress it.

“Is this too out of the blue?”
“Will this be useless later?”
“Since I cannot do this now, should I stop thinking about it?”

I do not cut it off like that.

First, I capture it.

I give it to AI.

I have AI organize it.

I give the document a title.

I extract the key sentence.

I examine a possible workflow.

Then I narrow the execution.

I keep only a few things active now.

I store the rest.

I forget them.

If necessary, I revisit them during the weekly review.

This way, divergence does not become a source of guilt.

![](../output/cncbook_images/CNC_gpt_image_19_Pasted_Image_a84f342ada.jpg)

_The scene that captures the conclusion of Let AI Diverge, Keep Execution Narrow in an image._

I do not have to discard ideas, but neither am I dragged around by every idea.

---

This structure is not merely a method of self-management.

It is a response to excessive AI output.

In the age of AI, more things look possible than we expect.

We can make documents,
we can write code,
we can build apps,
we can create research proposals,
we can create manuscripts,
and we can create automations.

But possibility is not execution.

Possibility can become debt.

When there are too many possibilities, people lose the present.

That is why a personal operating system is necessary.

AI conversations are the inbox.

AI is the distiller.

The Markdown library is long-term memory.

The active package is present execution.

Cold storage is the firewall that protects the present.

The weekly review is system maintenance.

And the person chooses.

What will I do now?

What will I defer until later?

What will I discard?

What will I take responsibility for?

---

In Jisong’s style, it can be summarized like this.

First, give it to AI.

Do not suppress the thought.

Have a conversation.

Have AI structure it.

Keep what matters in Markdown.

Define the role of the document.

Classify it as active, warm, or cold.

Give active a next action.

Save cold in order to forget it.

Cool the system through a weekly review.

Include the state of my energy in the criteria for judgment.

See whether it connects to the medical kernel.

Do not let documentation replace execution.

Narrow execution to one or two things.

The person bears responsibility.

This is the core of the Personal AI Operating System.

Thoughts can be given to AI.

But people choose what to bring into the foreground of their lives.

---

Diverge freely.

Leave the organizing to AI.

Keep execution narrow.

Put the rest in cold storage.

Without this principle, AI becomes not a tool that sets me free, but a device that overwhelms me with possibilities.

AI lowers the cost of possibility.

But my time, stamina, and capacity for responsibility are not infinite.

That is why the ability to keep fewer things active becomes more important than the ability to start more things.

When divergence is reduced, the axis becomes visible.

I can see the place to which I keep returning.

For me, that axis is medicine and AI workflows.

Even when it seems as though I could make anything with AI, the place I kept returning to was the unstructured information and workflows of healthcare settings.

EMR notes.
Lab trends.
Medication histories.
GAHT records.
Chart review.
Research variables.
Patient explanations.
IRB.
Clinical decision support.

So, in the next chapter, I want to look at medical AI again, not as model worship, but from the perspective of a workflow builder.

In an age when it feels as though anything can be done with AI, the more important question is this:

What kind of builder will I be?

\newpage

## 20. The Doctor in the Age of AI: Responsibility Outlasts Judgment

For a while, it felt as though I had started too many things.

EstroFrame.
CleanEMR.
EMRPilot.
DiaFrame.
NeuroFrame.
Anki.
ConnieChoon.
Brunch Book.
markdown library.
active package.
cold storage.
Codex.
Choonshik.
AI conversations.
research ideas.
medical AI.
automation.
workflow.

Even just listing the names is a little overwhelming.

From the outside, it looks scattered.

I look like someone who wants to build apps,
write,
conduct research,
structure medical data,
organize ways of working with AI,
and build an operating system for my life.

That is not wrong.

That was, in fact, how I was.

Once I started using AI, too many things began to look possible.

Give it an idea, and a document appeared.
Give it a document, and an outline appeared.
Give it an outline, and a manuscript appeared.
Give it a research thought, and an IRB skeleton appeared.
Give it a coding idea, and a repo appeared.
Give it an inconvenience, and a workflow appeared.

The possibilities multiplied.

And the more possibilities multiplied, the more I found myself returning to one question.

What am I going to be someone who builds?

More precisely,

what am I going to be someone who takes responsibility for?

---

In this book, I began with how to delegate work to AI.

At first, it was simple.

I wanted to tell AI to do things.

I wanted to lie in bed and say, “Do it for me.”

I wanted someone else to do the work I did not want to do.

But once I actually began delegating work to AI, I realized something sooner than I had expected.

Delegating work to AI was not simply a matter of giving orders.

It was a matter of being a good manager.

I had to explain the goal.
I had to provide context.
I had to define the output format.
I had to state the constraints.
I had to establish review criteria.

A prompt was not an incantation but a work specification.

AI was an average worker.

If I did not give it a coordinate system, it moved toward the average.

ChatGPT structured things like an editor-in-chief,
Codex edited files like a construction crew,
Gemini handled repetitive tasks like an inexpensive operations assistant,
and Claude worked with long-form writing and sophisticated documents like a premium contractor.

As I divided up the roles in this way, AI began to look less like a single tool and more like a small organization.

Then the question changes too.

What does it mean to use AI well?

The answer was not simply “automate more.”

It meant deciding what to delegate to AI,
where a person should review,
what to preserve in documentation,
what to narrow into execution,
and where to stop.

---

AI conversations were an inbox.

They were where thoughts first arrived.

Research ideas came in,
relationship concerns came in,
draft announcements came in,
emails to professors came in,
EMR workflow ideas came in,
AI philosophy came in,
and development ideas came in.

But I could not simply let them pile up in the inbox.

AI conversations were also a distiller.

They distilled scattered thoughts into key sentences, concept names, document titles, lessons, prompts, and workflows.

And the results had to be preserved in markdown.

If they ended as conversations, they were sophisticated chatter.

Only when preserved as documents did they become intellectual assets.

And so AI conversations gradually became a personal operating system.

inbox.
distiller.
markdown library.
lessons.md.
prompts.md.
workflows.md.
active package.
cold storage.
weekly review.

As I built this structure, I came to understand something.

As the number of AIs grows, what people need is not more output.

They need an operating system for handling that output.

---

Then the problem of the raw layer came into view.

log.
traceback.
JSON.
CSV.
code.
Git diff.
paper PDF.
EMR note.
lab table.
medication history.
long AI conversation.

In the past, a person had to read this raw layer from beginning to end and extract meaning from it.

![](../output/cncbook_images/CNC_gpt_image_20_1_19bccf3d00.jpg)

_The moment when the central concern of The Doctor in the Age of AI: Responsibility Outlasts Judgment first takes shape._

Now AI can read it first.

It turns a traceback into possible causes and files to inspect.
It turns a paper PDF into a research question, endpoint, and variables.
It turns an EMR note into candidates for a problem list and a lab trend.
It turns a long conversation into a concept note and a lesson.
It explains code in terms of purpose, input, output, and side effects.

The person moves from raw reader to meaning evaluator.

That does not mean discarding the source.

Important values require returning to the source.

Numbers.
Dates.
dose.
lab value.
drug name.
IRB language.
paper results.
patient record.
legal language.

The fact that AI has read something for you does not mean it no longer needs to be verified.

Not needing to read something and not needing to verify it are different things.

---

The same was true of automation.

Automation is a click.

Click, and files are organized.
Click, and a PDF is built.
Click, and a document appears.
Click, and code is fixed.
Click, and a message draft appears.

It feels good.

But automation increases not only the speed of work, but also the speed of errors.

An incorrect OCR rule can be applied to hundreds of questions.
An incorrect criterion for variable extraction can contaminate an entire dataset.
Code can overwrite original files.
A message created by AI can be sent to a real person.
Personal information can be sent outside the organization.

So the heart of automation was not what could be automated.

It was how far not to automate.

Automate low-risk work broadly.

Personal notes.
Drafts.
document skeletons.
brainstorming.
toy scripts.
converting AI conversations to markdown.

For medium-risk work, combine an AI draft with human review.

Email.
Announcements.
Draft research protocols.
Draft IRB applications.
Candidate variable tables.
code prototypes.

Do not automatically execute high-risk work.

Patient safety.
Personal information.
Paper conclusions.
Changes to an actual database.
Deletion of original data.
External transmission.
Medical judgment.

AI provides speed.

But it does not eliminate responsibility.

---

I also came to see human-in-the-loop differently.

A person can just look at it at the end, right?

This is true, but far too vague.

What exactly does it mean for a person to look at something?

Who looks at it?
When do they look?
What do they look at?
By what criteria do they look?
Where do they verify the source?
Where is the approval point before execution?
Who is responsible if an error occurs?
How is that error incorporated into the next workflow?

If these questions cannot be answered, human review becomes decoration.

Human-in-the-loop was not a process in which a person casually looked things over at the end.

It was a structure of responsibility.

It must be clear whether AI output is a candidate or a final version.
High-risk values require verification against the source.
There must be an approval stage before execution.
The supporting evidence must be preserved.
There must be review criteria.
When an error occurs, the workflow must be revised.

The person is not an excuse mechanism that appears after an incident.

The person must actually be able to stop the process within the workflow.

---

Then the question turned back toward the human side.

As AI makes average outputs cheaply, what remains for human beings?

AI produces the average well.

An average email.
An average report.
Average code.
An average summary.
An average research protocol skeleton.

What human beings need, then, are questions outside the average.

What strikes you as strange?
Which workflow do you question?
Which domains do you connect?
Which average answer do you sense is inadequate?
At which result do you stop and say that you cannot take responsibility for it?

Neurodivergent thinking can become an antenna for what lies outside the average.

Because it does not automatically synchronize with the existing system, it catches on things that others simply pass over.

Why is a person doing this by hand?
Why is this information entered redundantly three times?
Why are important variables in the EMR but unavailable for research?
Why are patient explanations repeated every time when there is no structured tool?
Why let a good conversation with AI disappear instead of saving it?

These questions can be exhausting.

But for a builder in the age of AI, they become a starting point.

Divergence, however, had to be managed.

Once AI is involved, every idea looks possible.

![](../output/cncbook_images/CNC_gpt_image_20_2_cb4ec1b168.jpg)

_The moment when the flow of work turns into a concrete structure._

A document appears,
an app acquires a name,
a repo appears,
an IRB draft appears,
and a workflow appears.

But my energy for execution is not infinite.

So divergence should be free, while execution should be narrow.

AI lowers the cost of possibility.

But it does not increase my time, stamina, or capacity for responsibility.

---

After following all these stories, I strangely return to the original question.

What kind of doctor will I become?

It is an old question.

I heard it many times after entering medical school.

I was told that I should become a good doctor.
I was told that I should become a doctor who cares for patients.
I was told that I should study throughout my life.
I was told that I should become a responsible doctor.

At first, these sounded like vague resolutions.

After a while, they sounded like professional ethics.

And now they sound like a question about how I will survive in the age of AI.

Using AI has not taken me farther from the work of being a doctor.

Instead, a doctor's work has begun to come into clearer focus.

AI can summarize a note.

But it cannot encounter the patient.

AI can organize a lab trend.

But it cannot make the final judgment about what that trend means for this patient.

AI can put a medication history into a table.

But it cannot directly hear about actual medication adherence or the patient's anxiety.

AI can summarize a paper.

But it cannot decide whether to apply that evidence to my patient.

AI can draft patient education materials.

But it cannot read whether the patient has truly understood, what they fear, or what words they need.

AI can generate candidate judgments.

But a candidate judgment without responsibility and a judgment for which someone takes responsibility are different things.

---

The doctor in the age of AI may not be someone who processes every piece of information by hand.

There will be less and less need to do so.

AI can read the raw layer first,
organize it into a semantic layer,
generate candidates for a problem list,
display lab trends,
organize the history of medication changes,
summarize evidence from papers,
and extract candidate variables for chart review.

This is a good thing.

The standard that a doctor is good only if they process every piece of information by hand from beginning to end is becoming increasingly unrealistic.

But that does not mean the doctor's role is diminishing.

Instead, the center of that role is shifting.

Which information organized by AI should be trusted?
What should be questioned?
What should be verified against the source?
What should be explained to the patient?
What should still be described as uncertain?
What should be decided today, and what should be deferred?
How should responsibility be taken for the consequences of that decision?

This is still the doctor's work.

Perhaps it is the doctor's work in even sharper focus.

---

What matters in medical AI is not only the ability to produce an answer.

It is a structure capable of validating that answer.

This is also what I learned while thinking about DiaFrame.

Giving AI patient information and having it recommend a medication is not as difficult as one might think.

What comes next is difficult.

How do we determine whether that recommendation is correct?
By what criteria do we evaluate it?
When it differs from an actual physician's prescription, how do we interpret that difference?
How do we block recommendations that are clearly dangerous?
How do we constrain recommendations to a form that can be compared?
How do we revisit cases of disagreement?

Medical AI becomes more difficult not at the moment it produces a plausible answer, but when we ask how that answer will be validated.

This applies to more than medicine.

It is also something I have repeated throughout this book.

If AI writes, it must be reviewed.
If AI writes code, it must be tested.
If AI creates a message, a person must send it.
If AI extracts variables, they must be verified against the source.
If AI makes a recommendation, a validation structure is required.

Medical AI is not an exception.

It is the highest-risk version of this principle.

![](../output/cncbook_images/CNC_gpt_image_20_3_018341a20e.jpg)

_A scene showing the point at which human judgment and AI execution diverge._

Because patient safety, personal information, and legal responsibility are at stake.

---

The medical AI I want to build, therefore, is not an AI that sees patients in place of a doctor.

Nor is it a system that reduces a patient to a single data point.

Nor is it a device that creates a digital replica of a patient and makes judgments without a doctor.

The clinical digital twin I envision is much more cautious.

Rather than perfectly replicating a patient,
it is closer to a model that structures the variables and changes needed for decision-making.

The patient's current condition.
Changes in test values over time.
Current medications.
Treatment response.
Risk.
The anticipated next state.
What remains uncertain.

It places these elements within a single structure and helps the doctor prepare a more explainable judgment.

A digital twin should not be a device that generates the right answer, but a device that reveals the structure of judgment.

This was ultimately what I wanted to see in EstroFrame as well.

I did not want to see hormone concentration only as a single test value,
but as a time-concentration curve moving between the time of administration and the time of blood collection.

Even the same estradiol level can carry different meanings depending on whether it was measured immediately after an injection, in the middle of the cycle, or at the end of the cycle.

Hormones then become not a single number, but a state moving through time.

This is not AI replacing the patient.

It is a structure that prepares judgment.

---

CleanEMR points in the same direction.

Before building a model, a data structure is needed.

Medicine contains a great deal of information.

But that information is not always in a form that supports judgment.

The EMR mixes free text with test results, prescription records, and outpatient records.

Patient.
Visit.
Test.
Medication.
Sentence requiring manual review.
Source evidence.
Uncertain value.

These things must be structured before the next model can have meaning.

Good medical AI is not placed directly on top of the original EMR.

A data-structuring layer is needed first.

This, too, is the problem of the raw layer and semantic layer discussed in this book.

Move the medical raw layer into a semantic layer,
then have a person take charge of the judgment layer above it.

I keep returning to this structure.

In writing,
in code,
in automation,
in research,
and in medicine, the same structure recurs.

AI reads the raw layer and generates candidates.

The person evaluates those candidates, makes judgments, and takes responsibility.

---

What kind of doctor will I become?

I cannot give a complete answer to that question now.

I will probably spend my life revising it.

Being a doctor is not a profession that is completed once and for all.

It does not end when one receives a license, nor does it end upon becoming a specialist.

Medicine keeps changing, every patient is different, and technology changes even faster.

The doctor in the age of AI must be updated more often.

Medical knowledge must be updated.
AI tools must be understood.
Their errors and limitations must also be understood.
The relationship with the patient must not be lost.
Structures of responsibility must be designed.
The standards for one's own judgment must continually be revised.

As AI enters medical education and the periphery of clinical workflows, it will become difficult for doctors to pretend not to know about it.

But neither should they trust AI blindly.

A tool does not set its own direction.

Ultimately, it is the doctor who decides how far to use it, where to stop, in which situations to return to the source, and which judgments a person must make.

The doctor in the age of AI must be not a finished person, but a person who is continually updated.

---

The work of seeing a patient as a person rather than as data also remains.

AI can process patient records.

But a patient is not a record.

A patient is a person who feels anxious, hopes, becomes angry, hesitates, cannot speak, and sometimes repeats the same question.

![](../output/cncbook_images/CNC_gpt_image_20_4_6aac03393b.jpg)

_A scene that captures in an image the conclusion of The Doctor in the Age of AI: Responsibility Outlasts Judgment._

Medicine is not completed by test values and imaging, medications and surgery alone.

The patient's expression and tone of voice.
The caregiver's response.
Whether they are ready to hear the explanation.
What they fear.
What they misunderstand.
How much should be said.
Whether it is time to wait.
Whether it is time to speak more firmly.

This still happens between one person and another.

No matter how good AI becomes, explaining things in front of a patient is not a light responsibility.

And that explanation is not simply the transmission of information.

It is the act of a responsible person, amid uncertainty, conveying the best judgment currently possible to the patient in language they can understand.

This is the doctor's work.

---

Ultimately, the title can be stated a little more precisely like this.

Judgment does not disappear for the doctor in the age of AI.

Instead, there are more candidate judgments.

AI generates diagnostic candidates,
organizes treatment options,
summarizes evidence from papers,
calculates a risk score,
displays a lab trend,
warns of drug interactions,
and drafts patient explanations.

The materials for judgment multiply.

AI will produce some of them.

But a candidate judgment without responsibility and a judgment for which someone takes responsibility are different things.

This is precisely where the doctor remains.

What will I trust?
What will I question?
What will I defer?
What will I tell the patient?
What will I preserve in the record?
What will I take responsibility for in my own name?

What remains for the doctor in the age of AI may be something deeper than judgment.

Responsibility.

Judgments can come from many places.

But responsibility is not distributed.

Before the patient, before the record, and before oneself, someone must ultimately take responsibility.

---

I do not want to say lightly that I will become a great doctor.

Those words are still too big.

But I think I have some sense of the direction.

A doctor who keeps learning.

A doctor who sees the patient as a person rather than as data.

A doctor who uses AI and technology without evading the responsibility that comes with them.

A doctor who builds structures without allowing those structures to erase the patient.

A doctor who reviews the candidates generated by AI,
marks the uncertain parts,
returns to the source,
explains things to the patient,
and bears the final judgment in their own name.

And a doctor who is not ashamed before themselves even when no one is watching.

There are moments in medicine when no one is watching.

There are scenes in which one could have looked a little further or simply moved on.

There are judgments that do not remain in the record.

There are choices the patient may never know about.

What remains then is not external evaluation.

It is oneself.

I know what I did.

I also know what I did not do.

This fact does not change even in an age when AI helps us.

Instead, it becomes even clearer.

---

This book began as though it were a book organizing how to use AI.

It was a story about giving Codex a name,
calling it Choonshik,
lying in bed and saying, “Do it for me,”
writing prompts like work specifications,
using ChatGPT like an editor-in-chief,
preserving AI conversations in markdown,
setting the boundaries of automation,
and separating the active package from cold storage.

But now that I have come this far, this book was not only about how to delegate work to AI.

It was a record of asking what kind of person I would remain while working with AI.

Using AI was not a matter of outsourcing responsibility.

Execution can be delegated.
Organization can be entrusted to it.
Drafts can be requested.
Code can be generated.
Candidate recommendations can be produced.
Summaries can be received.

But in the end, what to trust,
what to question,
what to say,
what to stop,
and what to take responsibility for return to me.

Choonshik can help with many things.

But ultimately, I am the person who presses the button in front of the patient.

\newpage

# Epilogue

\newpage

## 21. Choonsik Is Cute, but I Press the Button

At first, all I did was give it a name.

Codex.

The name felt too distant.

It felt cold, English, and somehow like a corporate product.

So I said,

Your name is Choonsik from now on.

There was no particular reason.

It was just a little funny, a little cute, and strangely easy to say.

But once I gave it a name, our relationship changed.

It felt less like a tool and more like something that worked alongside me.

“Choonsik, fix this.”

“Choonsik, build this.”

“Choonsik, organize this.”

“Choonsik, find out why this blew up.”

As I kept calling it that, AI was no longer some distant technology.

It felt like a strange assistant sitting in a corner of my workspace.

Sometimes it seemed like a genius,
sometimes like an idiot,
sometimes too fast,
sometimes frighteningly confident,
and sometimes like a being that sent cat-speak messages to my landlord.

Cute, but not something I could let my guard down around.

That was Choonsik.

---

This book began like a book about how to use AI.

How to write prompts,
how to divide work between ChatGPT and Codex,
how to preserve AI conversations as documents,
how much to entrust to automation,
and what remains for people in the age of AI.

Those were the things I talked about.

But after writing it to the end, I realized this book was not a collection of AI tips.

It was not a collection of prompts,
an introduction to productivity routines,
or a review of the latest AI tools.

This book was a record of how I brought AI into the world of my work.

It was the process of not merely using AI,
but placing AI within my way of working,
giving it a name,
dividing up roles,
recording failures,
making rules,
turning them into a workflow,
and then deciding once again where responsibility should lie.

I wanted to entrust work to AI.

I really wanted to.

Repetitive work.
Annoying work.
Work I did not want to organize.
Work that involved handling files.
Work that involved opening a draft.
Summarizing long conversations.
Fixing code.
Structuring documents.

I wished someone would do it for me.

So I said, “Do it for me.”

And AI did far more than I expected.

---

But the more work I entrusted to AI, the more one thing became strangely clear.

The work I had to do.

As the range of things AI could do grew,
the range of things I no longer had to do grew as well.

But at the same time,
the things I absolutely had to do also came into sharper focus.

AI can produce an average draft.

But I have to decide what coordinate system to give it.

AI can summarize a long conversation.

But I have to decide what should be preserved as a document.

AI can write code.

But I have to judge whether it is safe to run.

AI can write a message.

But I have to decide whether to send it and which words I am willing to put my name on.

AI can turn a research idea into an IRB skeleton.

But I have to judge whether the study is actually feasible, which endpoint to use, and what burden it will place on whom.

AI can structure patient information.

But deciding what to say in front of a patient and what to take responsibility for remained the physician’s job.

In the end, using AI was not a way to outsource responsibility.

Execution can be delegated.

Organization can be entrusted to it.

I can receive a draft.

But judgment comes back to me.

Responsibility comes back to me, too.

---

At first, I thought AI could take my place.

To be a little more precise, I thought it could handle many of the annoying things in my place.

That was true to some extent.

AI does many things for me.

![](../output/cncbook_images/CNC_gpt_image_21_1_5d4bdfef54.jpg)

_The moment when the central concern of Choonsik Is Cute, but I Press the Button first takes shape._

It creates a table of contents.
It polishes sentences.
It writes code.
It reads errors.
It creates tables.
It summarizes documents.
It organizes ideas.
It drafts emails.
It revises announcements.
It spins out Brunch Book chapters.

But AI does not live my life for me.

AI does not deal with the fallout from an email sent under my name.

AI does not lose sleep over an active package I left open.

AI does not bear the consequences for a relationship after I propose a study to a professor.

AI does not face a patient’s anxiety firsthand.

AI does not stand before my conscience.

All of that is my job.

Choonsik can report from beside me, “All done, meow.”

But I am the one who presses the button that sends the result out into the real world.

---

So from the middle onward, this book gradually became a different story.

It began as a book about how to give AI good instructions,
but at some point it became a book about how to handle the results AI produces.

AI conversation was an inbox.

But I could not simply let things pile up in the inbox.

AI conversation was a distiller.

But if I did not preserve the distilled thoughts in a document, it ended as sophisticated chatter.

The Markdown library became long-term memory.

But as the number of documents grew, I needed an active package and cold storage.

AI read the raw layer for me.

But not needing to read something and not needing to verify it were two different things.

Automation was one click.

But the thrill of that click did not eliminate responsibility.

Human-in-the-loop was necessary.

But it could not be a decorative step where a person gave things a cursory glance at the end.

Neurodivergent thinking could become an antenna tuned beyond the average.

But if I acted immediately on every signal that antenna picked up, the system load exploded.

Divergence had to be free.

Organization could be entrusted to AI.

But execution had to be narrowed.

The rest had to be placed in cold storage.

In this way, as I learned how to use AI, I was actually relearning how to operate myself.

---

AI lowers the cost of possibility.

This was one of the sentences that came to mind most often as I wrote this book.

With AI, many things seem possible.

I can write,
build an app,
create a research proposal,
fix code,
build a document system,
create automations,
and structure a medical workflow.

The possibilities multiply.

But possibility is not execution.

Possibility sometimes becomes debt.

When there are too many things I can start,
the things I can take responsibility for all the way to the end become less clear.

So in the age of AI, the ability to leave fewer things active becomes just as important as the ability to start more things.

Not discarding good ideas.

But not allowing them to occupy my present self.

Recording them, but keeping them closed.

Entrusting them to my future self.

Cold storage was not abandonment.

It was a firewall that protected my present self.

---

While writing this book, I kept returning to the same structure.

AI does.

A person reviews.

AI organizes.

A person judges.

AI creates a draft.

A person takes responsibility.

AI creates the average.

A person provides the coordinate system.

AI broadens the possibilities.

A person narrows the execution.

![](../output/cncbook_images/CNC_gpt_image_21_2_b07c307c2f.jpg)

_The moment when the flow of work becomes a concrete structure._

AI helps.

A person presses the button.

It seems almost too simple, but this simple structure kept repeating.

In writing.
In code.
In automation.
In research.
In human relationships.
In medicine.
In my identity as a physician.

I thought that when AI entered the picture, the human role would disappear, but instead it came into sharper focus.

A person may no longer be someone who handles everything by hand.

But a person is still the one who sets the direction, judges, stops, and takes responsibility.

---

Choonsik is cute.

This is important.

If we treat technology only as something grandiose, it is hard to get close to it.

There is no need to worship AI unconditionally, nor is there a need to fear it unconditionally.

Sometimes we can give it a name,
sometimes tease it,
sometimes scold it with, “Hey, what is this?”
and sometimes say, “Oh, nice work,” and move on.

That was what Choonsik was to me.

Rather than some grand AI revolution,
it was an assistant that fixed files in my repo,
organized documents,
read errors,
and occasionally did strange things.

That degree of distance felt right.

If it is too far away, I cannot use it.

If it is too close, it is dangerous.

Give it a cute name, but limit its permissions.

Entrust it with the work, but press the final button myself.

That balance mattered.

---

I will continue to use AI.

I will probably use it even more.

When I write,
when I conduct research,
when I write code,
when I study medicine,
when I imagine tools that structure patient information,
and when I organize the operating system of my life.

AI will remain a part of the world of my work.

But now I can say something a little more clearly.

The goal is not to use AI a lot.

Nor is the goal to churn out more deliverables with AI.

What matters is which judgments I become better able to make.

Which repetitive tasks I can escape,
and which problems I become able to see more clearly.

Which raw layer I can elevate into a semantic layer,
and which responsible judgments I can prepare to make.

Which ideas I can send to cold storage,
so that I can protect my current active package.

Whether I can stop before sending a message,
check before running code,
and return to the original source when facing a medical judgment.

AI should help with that.

It should not blur me,
but make the position from which I judge more distinct.

---

The original title began as a joke.

Codex, Your Name Is Choonsik from Now On.

Under this strange title, I told a fairly serious story.

How to entrust work to AI.

How to preserve conversations with AI as knowledge.

How to define the boundaries of automation.

How to manage sensibilities that fall outside the average.

What kind of person I want to become at the intersection of medicine and AI.

Looking back, this book is a record of asking one question over and over in different ways.

In an age when the range of things AI can do keeps expanding, what should I do?

The answer is not complete yet.

It will probably keep changing.

The tools will change,
the models will change,
my interests will change,
and the place where I stand will change.

But this is my answer for now.

I entrust AI with what can be entrusted to it.

I will make good use of what AI does well.

I reduce repetitive work,
have it read the raw layer first,
receive drafts,
get help with code,
structure documents,
and broaden possibilities.

But in the end, I choose.

I stop.

I verify.

I send.

I take responsibility.

Choonsik is cute.

But I press the button.
