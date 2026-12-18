# Cowork prompt: build the Unit 8 video script document (version 2)

Use this after `UNIT8_VIDEO_SCRIPT.md` is final. It produces a Word document in the same layout as the first version, with the easier wording and the demo commands that were rehearsed. Review the output before you record.

```
Open the project repository folder (UoP_Capston_Project_dilip). Create a Word document (.docx)
named UNIT8_Video_Script_v2.docx and save it next to the first version in the course
submission folder under Submissions\Revised\8\ (do not overwrite UNIT8_Video_Script.docx).

Source of truth: docs/project-management/UNIT8_VIDEO_SCRIPT.md. Use its text exactly. Do not
change any command, file name, line number, number, percentage or time. You may only fix
spelling and apply the formatting below. If something in the source looks wrong, list it at the
end of your reply and do not fix it yourself.

Layout: copy the structure and styling of the first version, UNIT8_Video_Script.docx in the
same folder (read it for the look only; take no text from it). The new document has these parts,
in this order:
1. Title, then a short box "How this was checked" (the section "How the demo was checked").
2. "Why the time is split 6:00 and 8:05" (one short paragraph, plus the note on the two long runs).
3. Run of show: one table with the columns Item, Time, Running total, On screen. Keep all 28
   rows. The running total must end at 14:05.
4. Part A: the slides. One heading per slide ("Slide 4 (0:35)"), then the words to say in
   quotation marks. Mark each Say paragraph so I can reword it: put the label "SAY" in bold
   before it.
5. Part B: the live demo. First "Before you record" as a numbered checklist. Then one section
   per step D1 to D13. Each step has these labelled lines, in this order, only where the source
   has them: Type (commands in a grey code block, Consolas 10 pt, one command per line, never
   wrapped or split), You see, Highlight (a bullet list of "file, lines, what to point at"),
   Say, Editing. Keep the steps' time in the heading.
6. The highlight map table.
7. "If something goes wrong on camera": the table, all 6 rows.
8. The checklist before I press record.

Formatting: Calibri 11 pt, headings in the same colour as the first version, 2 cm margins,
page numbers in the footer, double line spacing only for the SAY paragraphs. Code blocks must
keep every character: straight quotes, double hyphens (--) and backslashes exactly as written.
Do not add a name, email, employer, local path or any client information. Do not add any
sentence about AI or about who wrote the document; I will add my own notes.

Checks to do before you finish, and report the result of each:
- 15 slides in Part A, 13 steps in Part B (D1 to D13).
- The running total in the table ends at 14:05, and every row's time matches its heading.
- Every command in the document appears character for character in the source.
- Every file path and line range in the highlight map appears in the step that uses it.
- No placeholder text remains except: <PASTE_THE_ID> in D10, and "[as measured, or not
  measured]" in Slide 13. List both for me.
```

## After Cowork finishes

1. Open the document and check the code blocks: a command wrapped over two lines will fail when you copy it.
2. Run `.\scripts\demo_rehearsal.ps1 -Headed` on your laptop (it must end with `ALL 20 CHECKS PASSED`), then `.\scripts\demo_reset.ps1`, then record.
3. Reword every SAY paragraph in your own voice. Do not read the script word for word.
4. Fill in Slide 13: say authoring time "as measured" only if you have done the stopwatch measurement; otherwise say "not measured".
