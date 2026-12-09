
from pathlib import Path


def read_faq(path):
    """Turn the FAQ file into a list of sections."""

    # Get the file location relative to this Python file
    file_path = Path(__file__).parent / path

    sections = []

    # Check whether the FAQ file exists
    if not file_path.exists():
        print("Error: FAQ file not found!")
        print("Expected location:", file_path)
        return []

    # Read the FAQ file
    try:
        lines = file_path.read_text(encoding="utf-8").splitlines()

        for line in lines:

            # Find FAQ headings
            if line.startswith("## "):
                sections.append({
                    "title": line[3:].strip(),
                    "text": ""
                })

            # Store answers
            elif sections and line.strip():
                old = sections[-1]["text"]

                sections[-1]["text"] = (
                    old + " " + line.strip()
                ).strip()

        return sections

    except (OSError, UnicodeError) as error:
        print("Error reading FAQ:", error)
        return []


# Main program
if __name__ == "__main__":

    sections = read_faq("data/faq.md")

    if sections:

        print("\n========== FAQ QUESTIONS AND ANSWERS ==========\n")

        # Display all questions and answers
        for number, section in enumerate(sections, start=1):

            print(f"Question {number}: {section['title']}")
            print(f"Answer: {section['text']}")
            print("-----------------------------------------------")

        print("\nTotal FAQs:", len(sections))

    else:
        print("No FAQ sections found.")
