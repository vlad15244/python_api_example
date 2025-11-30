import argparse
from reports import ReportFactory
from utils import CSVHandler
import sys

def main():
    parser = argparse.ArgumentParser(description="Generate reports from CSV files.")
    parser.add_argument('--files', nargs='+', required=True, help="List of CSV files")
    parser.add_argument('--report', type=str, required=True, help="Report type (performance)")

    args = parser.parse_args()

    csv = CSVHandler(args.files)
    csv.handler()
    # Читаем данные из файлов
    data = csv.alldata

    # Генерим отчет
    try:

        factory = ReportFactory()

        report = factory.get_report(
            args.report,
            data
        )

        result = report.generate()

        # вывыодм данные
        if result:
            headers = result[0].keys()
            rows = [list(row.values()) for row in result]
            print(f"Report: {args.report}")
            print()
            print(tabulate(rows, headers=headers, tablefmt="grid"))
        else:
            print("No data matching the criteria.")
            
    except ValueError as e:
        print(f"Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    from tabulate import tabulate  # Импортируем только для вывода
    main()