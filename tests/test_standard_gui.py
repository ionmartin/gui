from pywinauto.application import Application
import unittest

class TestSample(unittest.TestCase):
  def testAdd(self):
    app = Application(backend="win32")
    app.start("Calc.EXE")
    dlg = app['Calculator']
    # dlg.wait('ready', timeout=5)
    dlg.menu_select("Open Navigator -> Scientific")
    divDlg = app['CorporateDivisions']
    divDlg.wait('ready')
    divDlg.menu_select("Edit -> Add")
    app.DivisionDetails.DivisionNumberEdit.set_text("11")
    app.DivisionDetails.DivisionNameEdit.set_text("DIV1")
    app.DivisionDetails.DivisionManagerNumberEdit.set_text("0")
    app.DivisionDetails.OK.click()
    divDlg.wait('ready', timeout=3)
    count = divDlg.DivisionNameListBox.item_count()
    self.assertEqual(count, 1, "Division not added")
    app.set_focus()
    app.close