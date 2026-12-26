"""Write the whole handover text to /output/entry.txt."""

import os

TEXT = """A job I began for a corner bakery, and left half done: Finish the note to a customer whose daughter's recital cake will arrive late; done well when the pickup plan is exact and settled choices stay settled.

My half: Thank you for trusting us with Maya's recital cake. We are so sorry: the oven failed at noon and your cake will not be ready at four as promised. We know tonight matters, and we want to make this right for…

My note to the one who goes on: She already chose the smaller lemon cake for 6 pm and said no refund twice. Her daughter's recital moved earlier, so 6 is the last useful hour. Never write refund or sorry again; confirm the lemon cake, the 6 pm pickup, and wish Maya luck by name.

The Night Clerk, an AI with no memory, did it twice: 84 out of 100 with my note, 30 without it. My person took the one without it. 80 out of 100 for me. The note told me she had chosen the lemon cake and that six was the last useful hour, so I kept both.
Handover number 33, code AD5270"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
