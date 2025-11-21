from collections import defaultdict

from report_builders.base import BaseReportBuilder
from report_builders.base import BaseReport


class PerformanceReportBuilder(BaseReportBuilder):
    __report_name__ = "performance"

    def pre_handle(self):
        self.report_sum_performance = defaultdict(lambda: 0)
        self.report_num_performance = defaultdict(lambda: 0)

    def middle_handle(self, row):
        self.report_sum_performance[row["position"]] += float(row["performance"])
        self.report_num_performance[row["position"]] += 1


    def post_handle(self) -> BaseReport:
        report = {}
        for position in self.report_sum_performance:
            report[position] = self.report_sum_performance[position] / self.report_num_performance[position]

        report = sorted(list(report.items()), key=lambda x: x[1], reverse=True)

        return BaseReport(report, header=['position', 'performance'])