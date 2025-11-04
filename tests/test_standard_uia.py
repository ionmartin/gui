import unittest
from pywinauto import Desktop, Application

class TestSample(unittest.TestCase):
  def testCalc(self):
    app = Application(backend="uia").start('calc.exe')

    dlg = Desktop(backend="uia").Calculator  # window specification
    dlg.type_keys('2*3=')
    dlg.print_control_identifiers()  # this is also window spec method

    dlg.minimize()
    # minimized window needs some tricks to find it and restore
    Desktop(backend="uia").window(title='Calculator', visible_only=False).restore()
    app.close