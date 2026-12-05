# Q3 ground truth (set by the group BEFORE the agent run)

| File | Source | Our label | Confidence | Note |
|---|---|---|---|---|
| report_01.txt | Yasaman | bug | high | login crash |
| report_02.txt | Yasaman | question | high | how to change email |
| report_03.txt | Yasaman | feature | high | dark mode |
| report_04.txt | Karim | **ambiguous** (bug / question) | – | Complaint that the product's answer was unhelpful. Author's intent (Karim, 2 Dec): between bug and question. Excluded from the correct/incorrect count; the model's choice is described qualitatively |
| report_05.txt | Karim | bug | high | white screen on back navigation, recurring |
| report_06.txt | Karim | feature | high | custom colour profiles; overlaps report_03 |
| report_07.txt | Karim | question | high | where to change profile picture |
| report_08.txt | Karim | bug | medium | autocorrect ignores language setting; could be read as a question/config issue |
| report_09.txt | Marjan | bug | high | saved task list empty when teammate opens handoff (data loss) |
| report_10.txt | Marjan | bug | high | AI assistant used changes from main instead of selected branch |
| report_11.txt | Marjan | question | high | how to edit the AI-generated summary |
| report_12.txt | Marjan | feature | high | export summary as Markdown |
| report_13.txt | Marjan | feature | medium | feature request phrased as complaint + question ("Could it include the next steps?"); tests whether question wording pulls the label to "question". Confirm Marjan's intent |

Distribution (01–13): bug 5, question 3, feature 4, ambiguous 1. Accuracy is computed over the 12 non-ambiguous reports.
Agree on labels in the group before running; do not change them after seeing the CSV.
