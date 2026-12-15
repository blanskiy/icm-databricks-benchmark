# Publishing the article on Medium

Medium has no tables and no live charts. So the text comes from the article doc by copy and paste,
and every table and chart goes in as one of the images in `images/`.
`make_images.py` rebuilds them if a number changes.

## Steps

1. **Title and subtitle.** The title is already in. Press Enter after it and type the subtitle:
   `Does ICM make AI agents better, cheaper or faster? A controlled benchmark with Claude, gpt-oss and Genie.`
   Select the subtitle and click the small **T**.
2. **Paste the text one section at a time.** In the article doc, select from **Abstract** down to the first
   table. Copy it with Ctrl+C and paste it into Medium with Ctrl+V. Medium keeps headings, bold, links and
   lists. Leave out the date and @Bruce line under the doc's title.
3. **Add each image where its table or chart was.** Delete the pasted table text or the
   *"Chart: …"* / *"Diagram: …"* line. On the empty line, click **+**, then the camera icon, and upload
   the PNG. Click under the image and type the caption. Then paste the next section.
4. **Image size.** Click an image and choose the middle layout ("outset", wider than the text) for
   `06_results_matrix.png` and the charts. Keep the narrow tables at text width.
5. **Alt text.** Click each image and choose **Alt text**. Use the image's caption: screen readers
   and search use it.
6. **Folder tree.** Paste the `icm/ …` folder listing, select it, and press Ctrl+Alt+6 to make it a
   code block. Typing ``` on an empty line also works.
7. **Publish settings.** Click **Publish**, then set:
   - preview image: `05_accuracy.png`;
   - topics (up to 5): Databricks, AI Agents, Artificial Intelligence, Data Engineering, LLM.

   Check the preview title and subtitle, then publish, or schedule it for a Tuesday to Thursday morning,
   US time.

## Where each image goes

| Section | Put the image | Image | Caption |
| --- | --- | --- | --- |
| Databricks in two minutes | after "These are the parts I used:" | `01_databricks_parts.png` | The Databricks parts used in this study |
| Goals and hypotheses | after the paragraph ending "speed or many users." | `02_hypotheses.png` | Hypotheses, written before the test run, with results |
| Test strategy | after the paragraph ending "each run twice." | `03_arms.png` | The agent setups ("arms") compared. Shaded = built with ICM |
| Test strategy | in place of the "Diagram: …" line | `04_icm_stages.png` | ICM staged arm: icm/01_plan, 02_build, 03_review in the repo |
| Results | in place of the first "Chart: …" line | `05_accuracy.png` | results/test_summary.md in the repo, locked test run, 14 Dec 2026 |
| Results | in place of the results table, after "The full results matrix…" | `06_results_matrix.png` | Full results matrix. The note under the table in the doc is inside the image, so delete that paragraph |
| Results, Scale (H4) | in place of the "Chart: At 10 users…" line | `07_throughput.png` | results/h4_load.md in the repo: 20 test questions per level, 1 / 5 / 10 concurrent users |
| Where ICM wins | after the two bullets "ICM tree" and "Hand-built" | `08_governance.png` | Three Genie Agents in two domains, built two ways |
| Context scale | in place of the "Chart: At 57k tokens…" line | `09_scale_cost.png` | results/addendum_scale.md in the repo: 57k-token reference, 80 answers per arm |
| Conclusions | after "ICM is worth using, but in the right place." | `10_conclusions.png` | Where ICM helps, and where it doesn't |

The table images use the same numbers as the doc and `results/*.md`.
