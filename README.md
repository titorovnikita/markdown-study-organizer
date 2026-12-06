# Markdown Study Organizer (`markdown-study-organizer`)

A lightweight, zero-dependency Python CLI tool that transforms messy lecture notes, meeting transcripts, or raw text files into cleanly structured Markdown documents with an auto-generated Table of Contents, extracted action items, and keyword tags.

## Features

- **Auto Table of Contents:** Scans Markdown headings (`#`, `##`, `###`) and builds clickable anchor links at the top of the file.
- **Action Item & Deadline Extraction:** Automatically detects `TODO:`, `DEADLINE:`, or `[ ]` tasks scattered across notes and groups them into a summary block.
- **Keyword Frequency Indexing:** Identifies top recurring terms to auto-generate YAML frontmatter tags for note-taking apps (Obsidian, Notion, Logseq).
- **Zero Dependencies:** Uses only the Python Standard Library.

## Quick Start

### Requirements
- Python 3.8 or higher.

### Usage

```bash
python organizer.py raw_notes.md -o structured_notes.md
