# CodeAlpha_TaskAutomation

A Python automation script that extracts all unique email addresses from a `.txt` file and saves them to a new output file. Built as part of the **CodeAlpha Python Programming Internship** (Task 3).

## Overview
Manually copying email addresses out of long text files is slow and error-prone. This script automates the process using regular expressions (`re`) and file handling, removes duplicate entries, and writes the clean list to a separate file.

## Features
- Reads raw text from an input `.txt` file (`sample_input.txt`).
- Detects valid email addresses using a regular expression pattern.
- Removes duplicate emails while preserving their original order.
- Saves the extracted emails line-by-line to `extracted_emails.txt`.
- Handles missing input files gracefully with error handling.

## Key Concepts Used
- Regular Expressions (`re` module)
- File Handling (`open`, read/write modes)
- Exception Handling (`try-except`)
- Lists & Dictionaries (for deduplication)

## How to Run
1. Ensure **Python 3** is installed (no external packages required).
2. Clone the repository:
   ```bash
   git clone https://github.com/Juhili3103/CodeAlpha_TaskAutomation.git
cd CodeAlpha_TaskAutomation
