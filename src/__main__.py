"""HondaECU main entry point."""
import sys
import argparse

import wx

from version import __VERSION__
from controlpanel import HondaECUControlPanel


def main():
    """Main entry point for HondaECU application."""
    parser = argparse.ArgumentParser(
        formatter_class=argparse.ArgumentDefaultsHelpFormatter
    )
    parser.add_argument(
        '--noredirect',
        action='store_true',
        help="don't redirect stdout/stderr to gui"
    )
    parser.add_argument(
        '-V',
        '--version',
        action='store_true',
        help="show version information"
    )
    args = parser.parse_args()

    if args.version:
        print(__VERSION__)
        sys.exit(0)

    app = wx.App(redirect=not args.noredirect)
    gui = HondaECUControlPanel(__VERSION__)
    app.MainLoop()


if __name__ == '__main__':
    main()
