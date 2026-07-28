from app.pdf_loader import extract_pdf_text


def parse_holidays(text):

    lines = [
        line.strip()
        for line in text.split("\n")
        if line.strip()
    ]

    holidays = []

    i = 0

    while i < len(lines):

        if lines[i].isdigit():

            try:

                occasion = lines[i+1]

                date = lines[i+2]

                category = lines[i+3]


                if (
                    "Holiday" in category
                ):

                    holidays.append({

                        "occasion": occasion,

                        "date": date,

                        "category": category

                    })


                    i += 4

                else:

                    i += 1


            except:

                i += 1

        else:

            i += 1


    return holidays


if __name__ == "__main__":


    text = extract_pdf_text()


    holidays = parse_holidays(
        text
    )


    print(
        "Total holidays:",
        len(holidays)
    )


    for h in holidays:

        print("================")

        print(
            h
        )