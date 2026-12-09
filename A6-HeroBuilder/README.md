# A6 — Hero Builder Part 2

## What it does

Creates a Warrior hero after validating a name, hero ID, and email with `re.fullmatch()`. Invalid fields trigger repeated prompts. The program saves four comma-separated fields to `hero_save.txt` and can retrieve them on a later run. This small validate-store-retrieve workflow connects to data quality in ETL pipelines, data warehouses, and business intelligence.

The original extensionless `Hero_Builder2` file is plain Python source. It was renamed `Hero_Builder2.py`; its code was preserved.

## How to run

Requires Python 3; uses only the standard library. Start in this folder:

```bash
python3 Hero_Builder2.py
```

On a fresh run, try `Nova7` then `Nova Vale` for the name, `X1` then `NOV123` for the ID, and `invalid` then `nova@example.com` for the email. Run the program again in the same directory and enter `Y` to load the saved hero. The email and ID are fictional.

No save file is required initially: the program creates it. To create another hero when a save exists, answer `N`; saving the new hero overwrites that file.

## Verified behavior

- Rejected the three invalid field examples and accepted their corrected values.
- Created `Nova Vale the Warrior` and printed `Hero saved!`.
- Saved `Nova Vale,Warrior,NOV123,nova@example.com` to disk.
- A second process loaded the file and printed the matching welcome-back record.

Validation checks formats, not whether an email exists. The name pattern also accepts spaces alone, and malformed save-file contents are not handled by this version. The damage and level-up helper functions exist but are not called by this creation/save flow.

## Screenshot

Screenshot of the actual captured Python execution output, displayed in a browser for readability; test inputs are labeled above each run.

![Actual A6 execution showing invalid fields, creation, saving, and a second-run load](screenshot2.png)

## Career Map discussion

**Prompt: What is an ETL pipeline and how is it different from an ELT pipeline?**

ETL stands for extract, transform, and load: data is collected, cleaned or reshaped, and then stored in its destination. ELT loads the extracted data first and performs transformations inside the destination system. My hero builder follows a small version of the ETL idea by checking field formats before writing a record to a file. In business intelligence, choosing when to transform data affects how raw records become reliable information for reports and dashboards.

## AI and outside-source disclosure

This is Akhil Nalluri's completed course program. ChatGPT assisted with portfolio documentation, the discussion-response draft, execution checks, and screenshot preparation. Career connections and the prompt come from the course Career Map. No replacement program or external software package was added for this portfolio.
