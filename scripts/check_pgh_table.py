import pdfplumber

pdf_file = (
    r"2611-X-0057454&22016.pdf"
)

with pdfplumber.open(
    pdf_file
) as pdf:

    for page_no, page in enumerate(
        pdf.pages,
        start=1,
    ):

        print()
        print("=" * 80)
        print(
            f"PAGE {page_no}"
        )
        print("=" * 80)

        tables = (
            page.extract_tables()
        )

        print(
            "TABLE COUNT:",
            len(tables)
        )

        for idx, table in enumerate(
            tables,
            start=1,
        ):

            print()
            print(
                f"TABLE {idx}"
            )

            for row in table[:20]:
                print(row)