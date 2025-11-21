import argparse
import importlib
import os

from report_builders.base import BaseReportBuilder

parser = argparse.ArgumentParser()
parser.add_argument("--files", nargs="+")
parser.add_argument("--report",)

args = parser.parse_args()

for file in os.listdir("report_builders"):
    if file.endswith(".py"):
        module_name = file.split(".")[0]
        importlib.import_module(f"report_builders.{module_name}")

for subclass in BaseReportBuilder.__subclasses__():
    if subclass.__report_name__ == args.report:
        subclass(args.files).run().print()


