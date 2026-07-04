#!/usr/bin/env python3
"""
Personal Finance Dashboard - Main Entry Point
Track your income and expenses with beautiful analytics
"""

import sys
from PyQt5.QtWidgets import QApplication
from ui.dashboard import FinanceDashboard


def main():
    """Run the application"""
    app = QApplication(sys.argv)
    window = FinanceDashboard()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
