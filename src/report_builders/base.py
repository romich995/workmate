import tabulate as tab
import csv


class BaseReport:
    def __init__(self, rows, header):
        self.header = header
        self.rows = rows

    def print(self):
        print(tab.tabulate(self.rows, headers=self.header, floatfmt=".2f"))

    def __eq__(self, other):
        if not isinstance(other, BaseReport):
            return False
        return self.header == other.header and self.rows == other.rows

class BaseReportBuilder:
    __report_name__ = None
    def __init__(self, files):
        self.files = files

    def pre_handle(self):
        pass

    def middle_handle(self, row:dict):
        pass

    def post_handle(self) -> BaseReport:
        pass

    def run(self) -> BaseReport:
        self.pre_handle()

        for file in self.files:
            with open(file, mode='r') as fl:
                dict_reader = csv.DictReader(fl)
                for row in dict_reader:
                    self.middle_handle(row)

        return self.post_handle()

