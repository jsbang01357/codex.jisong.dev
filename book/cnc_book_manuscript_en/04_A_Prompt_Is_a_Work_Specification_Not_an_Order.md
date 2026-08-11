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
