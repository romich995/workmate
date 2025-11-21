import pytest

from report_builders.performance import PerformanceReportBuilder
from report_builders.base import BaseReport

def test_get_report():
    performance_report_builder = PerformanceReportBuilder(['./employees1.csv', './employees2.csv'])
    performance_report = performance_report_builder.run()
    assert performance_report == BaseReport([('Backend Developer', 4.833333333333333),
                ('DevOps Engineer', 4.800000000000001),
                ('Data Engineer', 4.7),
                ('Fullstack Developer', 4.7),
                ('Frontend Developer', 4.65),
                ('Data Scientist', 4.65),
                ('Mobile Developer', 4.6),
                ('QA Engineer', 4.5)],
['position', 'performance'])
