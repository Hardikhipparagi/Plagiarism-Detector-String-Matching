def save_report(report, filename):

    with open(filename, "w", encoding="utf-8") as file:
        file.write(report)