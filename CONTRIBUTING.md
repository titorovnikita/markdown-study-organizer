# Contributing to Markdown Study Organizer

Thank you for your interest in contributing to **Markdown Study Organizer**!

## How You Can Contribute

1. **Multi-Language Stop Words:** Add stop-word dictionaries for additional languages (e.g., Portuguese, Dutch, Spanish) to improve keyword tag extraction.
2. **Task & Deadline Patterns:** Expand regex patterns to detect additional date formats and priority markers.
3. **Bug Reports & Feature Requests:** Open an issue with sample Markdown input and expected structured output.

## Submitting Changes

1. Fork the repository and create a new branch (`git checkout -b feature/your-feature`).
2. Add or update unit tests in `test_organizer.py`.
3. Run the test suite to verify everything passes:
   ```bash
   python -m unittest test_organizer.py
