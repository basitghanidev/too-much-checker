# Plan used to build too-much-checker

This is the plan that was used. The tool is now built in full.

## Step 1 - Ask for a folder

Ask the user to type a folder name with input().
If the folder is given on the command line, use that.
If the user presses Enter, use the current folder.

## Step 2 - Find the Python files

Look inside that folder. Keep only the files that end with .py.
Use os.listdir. Sort the list so the report is in order.

## Step 3 - Count lines in each file

Open each file, read all the lines, count them with len().

## Step 4 - Say TOO MUCH or OK

Use if and else.
If lines are more than 100, print TOO MUCH.
If lines are 100 or less, print OK.

## Step 5 - Check functions too

Read the file with ast.parse.
Count the functions. If there are more than 5, say it does too many jobs.
For each function, count its lines. If a function has more than 30 lines, say it is too long.

## Step 6 - Give a split idea

When a file is TOO MUCH, print one plain idea.
Example: put the maths in one file and the printing in another file.

## Step 7 - Test it

Run this command:

```
python main.py examples
```

You should see short.py as OK and long.py as TOO MUCH.

## Step 8 - Publish

1. Create a public repo on GitHub named too-much-checker.
2. Upload README.md, PLAN.md, main.py, LICENSE, and the examples folder.
3. Add one line in the repo description: A small tool that tells Python beginners when one file does too much.

## What is not in version 1

No auto fix. No AI. No other checks. Keep it to one problem only.
