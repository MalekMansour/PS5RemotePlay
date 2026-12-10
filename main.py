"""PS5 Remote Play - entry point. Sets up crash protection, then starts the Qt app."""
import faulthandler
import logging
import os
import sys
import threading
import traceback


        psutil.Process().nice(psutil.ABOVE_NORMAL_PRIORITY_CLASS)
    except Exception:
        log.info("could not raise priority", exc_info=True)


def main() -> int:
    _boost_priority()
    from PySide6 import QtCore, QtGui, QtWidgets
    QtCore.QLoggingCategory.setFilterRules("qt.qpa.*=false")
    QtGui.QSurfaceFormat.setDefaultFormat(_gl_format(QtGui))


def _gl_format(QtGui):
    f = QtGui.QSurfaceFormat()
    f.setSwapInterval(1)
    return f

if __name__ == "__main__":
    sys.exit(main())
