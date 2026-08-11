#!/usr/bin/env python3
"""Assemble translated CNCbook chapters into one English Markdown book."""

from __future__ import annotations

from pathlib import Path


BOOK_ROOT = Path(__file__).resolve().parents[2]
CHAPTER_DIR = BOOK_ROOT / "cnc_book_manuscript_en"
OUTPUT = CHAPTER_DIR / "book.md"
COVER = "../output/cncbook_images/CNC_gpt_codex_choonsik_cover_text_ni_a99e4e8ab4.jpg"

CHAPTERS = [
    (1, "Prologue", "01_Clicking_from_Bed_I_Wanted_to_Say_Do_It_for_Me.md", "Clicking from Bed, I Wanted to Say, “Do It for Me”"),
    (2, "Part 1. Onboarding Choonsik", "02_Codex_Your_Name_Is_Choonsik_Now.md", "Codex, Your Name Is Choonsik Now"),
    (3, "Part 2. How to Delegate Work to AI", "03_Delegating_Work_to_AI_Means_Becoming_a_Good_Manager.md", "Delegating Work to AI Means Becoming a Good Manager"),
    (4, "Part 2. How to Delegate Work to AI", "04_A_Prompt_Is_a_Work_Specification_Not_an_Order.md", "A Prompt Is a Work Specification, Not an Order"),
    (5, "Part 2. How to Delegate Work to AI", "05_AI_Is_an_Average_Worker.md", "AI Is an Average Worker"),
    (6, "Part 2. How to Delegate Work to AI", "06_ChatGPT_Is_the_Editor_in_Chief_Codex_Is_the_Construction_Crew.md", "ChatGPT Is the Editor-in-Chief; Codex Is the Construction Crew"),
    (7, "Part 2. How to Delegate Work to AI", "07_For_Long_Tasks_Build_the_Pipeline_Before_the_Prompt.md", "For Long Tasks, Build the Pipeline Before the Prompt"),
    (8, "Part 3. A Personal AI Operating System", "08_AI_Conversations_Are_an_Inbox.md", "AI Conversations Are an Inbox"),
    (9, "Part 3. A Personal AI Operating System", "09_AI_Conversations_Are_a_Distiller.md", "AI Conversations Are a Distiller"),
    (10, "Part 3. A Personal AI Operating System", "10_Without_Markdown_It_Ends_as_High_Level_Chitchat.md", "Without Markdown, It Ends as High-Level Chitchat"),
    (11, "Part 3. A Personal AI Operating System", "11_lessons_md_Turning_Experience_into_Reusable_Principles.md", "lessons.md: Turning Experience into Reusable Principles"),
    (12, "Part 3. A Personal AI Operating System", "12_Active_Packages_and_Cold_Storage.md", "Active Packages and Cold Storage"),
    (13, "Part 4. Redistributing Work", "13_I_Did_OCR_Teaching_Assistant_Wang_Classified_and_the_Director_Judged.md", "I Did OCR, Teaching Assistant Wang Classified, and the Director Judged"),
    (14, "Part 4. Redistributing Work", "14_The_LLM_Is_Not_King_It_Is_an_Adapter.md", "The LLM Is Not King; It Is an Adapter"),
    (15, "Part 4. Redistributing Work", "15_The_Age_of_Not_Reading_the_Raw_Layer.md", "The Age of Not Reading the Raw Layer"),
    (16, "Part 5. The Boundary of Automation", "16_The_Heart_of_Automation_Is_Deciding_What_Not_to_Automate.md", "The Heart of Automation Is Deciding What Not to Automate"),
    (17, "Part 5. The Boundary of Automation", "17_Human_in_the_Loop_Is_Not_Decoration.md", "Human-in-the-Loop Is Not Decoration"),
    (18, "Part 6. Humans Outside the Average", "18_Neurodivergent_Thinking_Is_an_Antenna_Outside_the_Average.md", "Neurodivergent Thinking Is an Antenna Outside the Average"),
    (19, "Part 6. Humans Outside the Average", "19_Let_AI_Diverge_Keep_Execution_Narrow.md", "Let AI Diverge; Keep Execution Narrow"),
    (20, "Part 6. Humans Outside the Average", "20_The_Doctor_in_the_Age_of_AI_Responsibility_Outlasts_Judgment.md", "The Doctor in the Age of AI: Responsibility Outlasts Judgment"),
    (21, "Epilogue", "21_Choonsik_Is_Cute_but_I_Press_the_Button.md", "Choonsik Is Cute, but I Press the Button"),
]

AUTHOR_BIO = """# About the Author

## Jisong

Jisong works at the intersection of medicine and engineering, structuring uncertain problems from clinical practice and translating them into model-based medical tools and personal AI workflows.

She is studying medicine at Konkuk University School of Medicine and holds a degree in Civil, Environmental and Architectural Engineering from Korea University. She approaches medicine not simply as a body of facts to memorize, but as a system where data, structure, models, and responsibility meet.

Her primary interests include clinical decision support systems, pharmacokinetic and risk modeling, endocrine AI prototypes, medical-record text structuring, personal knowledge management, and AI operating systems. Through research and educational prototypes such as DiaFrame, EstroFrame, AndroFrame, NeuroFrame, CleanText, and CleanEMR, she explores where people should exercise judgment and where AI can assist execution within real medical workflows.

She publishes writing and project records on Brunch, GitHub, and jisong.dev. The medical tools mentioned in this book are personal projects and research prototypes for structuring medical data and explaining model-based thinking. They are not medical devices and are not intended to replace diagnosis or treatment.

Web: jisong.dev  ·  GitHub: github.com/jsbang01357  ·  Brunch: brunch.co.kr/@jsbang"""


def table_of_contents() -> str:
    lines = ["# Contents", ""]
    current_part = None
    for number, part, _, title in CHAPTERS:
        if part != current_part:
            if current_part is not None:
                lines.append("")
            lines.extend([f"## {part}", ""])
            current_part = part
        lines.append(f"- {number}. {title}")
    return "\n".join(lines)


def build() -> None:
    missing = [filename for _, _, filename, _ in CHAPTERS if not (CHAPTER_DIR / filename).exists()]
    if missing:
        raise SystemExit("Missing translated chapters:\n- " + "\n- ".join(missing))

    sections = [
        f"![]({COVER}){{width=100%}}",
        "\\newpage",
        "# CNC\n\n## Codex, Your Name Is Choonsik Now\n\n*Machine-translated English edition · August 2026*",
        "\\newpage",
        AUTHOR_BIO,
        "\\newpage",
        table_of_contents(),
    ]
    current_part = None
    for _, part, filename, _ in CHAPTERS:
        if part != current_part:
            sections.extend(["\\newpage", f"# {part}"])
            current_part = part
        sections.extend(["\\newpage", (CHAPTER_DIR / filename).read_text(encoding="utf-8").strip()])

    OUTPUT.write_text("\n\n".join(sections).strip() + "\n", encoding="utf-8")
    print(f"Built {OUTPUT} from {len(CHAPTERS)} translated chapters.")


if __name__ == "__main__":
    build()
