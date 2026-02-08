import sys
import types
import importlib
from types import ModuleType

SRC_DIR = r'd:/Ecu Hacking/HondaECU_2.0/src'
if SRC_DIR not in sys.path:
    sys.path.insert(0, SRC_DIR)

# minimal version stub to avoid running git
version_mod = ModuleType('version')
version_mod.__VERSION__ = '0.0.0-headless'
sys.modules['version'] = version_mod

# Dummy objects to satisfy attribute access
class Dummy:
    def __init__(self, *a, **k):
        pass
    def __call__(self, *a, **k):
        return Dummy()
    def __getattr__(self, name):
        return Dummy()
    def __iter__(self):
        return iter(())
    def __len__(self):
        return 0
    def __bool__(self):
        return False

# Minimal wx stub
wx = ModuleType('wx')
class App:
    def __init__(self, redirect=False, useBestVisual=False):
        pass
    def MainLoop(self):
        return None
class _Widget:
    def __init__(self, *a, **k):
        pass
    def SetSizer(self, *a, **k):
        pass
    def GetSize(self):
        return (0, 0)
    def SetMinSize(self, *a, **k):
        pass
    def Show(self, *a, **k):
        pass
    def Hide(self, *a, **k):
        pass
    def Bind(self, *a, **k):
        pass
    def Enable(self, *a, **k):
        pass
    def SetIcons(self, *a, **k):
        pass
    def SetMenuBar(self, *a, **k):
        pass
    def SetStatusBar(self, *a, **k):
        pass
    def SetSize(self, *a, **k):
        pass
    def SetBitmap(self, *a, **k):
        pass

def NewId():
    NewId._i = getattr(NewId, '_i', 1000) + 1
    return NewId._i

# Constants used by the app
consts_int = {
    'EVT_CHAR': 1,
    'EVT_MENU': 2,
    'EVT_TEXT': 3,
    'EVT_BUTTON': 4,
    'EVT_CHOICE': 5,
    'EVT_CLOSE': 6,
    'ID_ANY': -1,
    'ALIGN_CENTRE_HORIZONTAL': 0x100,
    'ALIGN_CENTRE_VERTICAL': 0x200,
    'CB_READONLY': 0x400,
    'WXK_BACK': 8,
    'WXK_DELETE': 9,
    'SB_SUNKEN': 0,
    'DEFAULT_FRAME_STYLE': 0,
    'BORDER_SUNKEN': 0,
    'BITMAP_TYPE_ANY': 0,
    'STB_SIZEGRIP': 1,
    'ST_SIZEGRIP': 1,
}
for k, v in consts_int.items():
    setattr(wx, k, v)
wx.App = App
wx.Panel = _Widget
wx.Dialog = _Widget
wx.Frame = _Widget
wx.Validator = object
wx.StaticText = _Widget
wx.TextCtrl = _Widget
wx.Button = _Widget
wx.Choice = _Widget
wx.MenuBar = lambda *a, **k: Dummy()
wx.Menu = lambda *a, **k: Dummy()
wx.MenuItem = lambda *a, **k: Dummy()
wx.IconBundle = lambda *a, **k: Dummy()
wx.Image = lambda *a, **k: Dummy()
wx.StaticBitmap = _Widget
wx.BoxSizer = lambda *a, **k: Dummy()
wx.GridBagSizer = lambda *a, **k: Dummy()
wx.StaticBoxSizer = lambda *a, **k: Dummy()
wx.NewId = NewId
wx.ID_ANY = Dummy()
wx.StatusBar = _Widget
wx.CallAfter = lambda fn, *a, **k: fn(*a, **k)
wx.ListCtrl = _Widget
wx.Gauge = _Widget
wx.FilePickerCtrl = _Widget
wx.DefaultPosition = (0, 0)
wx.DefaultSize = (0, 0)
wx.LC_REPORT = 0x0001
wx.LC_HRULES = 0x0002
wx.LIST_FORMAT_CENTER = 0
wx.EXPAND = 1
wx.ALL = 2
wx.LEFT = 4
wx.RIGHT = 8
wx.BOTTOM = 16
wx.CENTRE = 32
wx.STAY_ON_TOP = 64
wx.GA_HORIZONTAL = 128
wx.GA_SMOOTH = 256

# minimal wx.lib packages
wx_lib = ModuleType('wx.lib')
wx_lib.__path__ = []
wx_lib.agw = ModuleType('wx.lib.agw')
wx_lib.agw.__path__ = []
labelbook = ModuleType('wx.lib.agw.labelbook')
labelbook.LabelBook = lambda *a, **k: Dummy()
labelbook.INB_FIT_LABELTEXT = 0x1
labelbook.INB_LEFT = 0x2
labelbook.INB_DRAW_SHADOW = 0x4
labelbook.INB_GRADIENT_BACKGROUND = 0x8
wx_lib.agw.labelbook = labelbook
wx_lib.buttons = ModuleType('wx.lib.buttons')
wx_lib.buttons.Button = lambda *a, **k: Dummy()
class ThemedGenBitmapTextButton(_Widget):
    def __init__(self, *a, **k):
        super(ThemedGenBitmapTextButton, self).__init__()
        self.bmpLabel = None
        self.bmpDisabled = None
        self.bmpFocus = None
        self.bmpSelected = None
        self.hasFocus = False
        self.up = True
    def SetInitialSize(self, size):
        self._size = size
    def GetFont(self):
        return Dummy()
    def GetForegroundColour(self):
        return Dummy()
    def IsEnabled(self):
        return True
    def GetLabel(self):
        return ''
wx_lib.buttons.ThemedGenBitmapTextButton = ThemedGenBitmapTextButton

# wx.lib.mixins.listctrl stub (module objects created here; registration happens after wx.lib is set)
mixins = ModuleType('wx.lib.mixins')
mixins.__path__ = []
listctrl = ModuleType('wx.lib.mixins.listctrl')
class ListCtrlAutoWidthMixin:
    def __init__(self, *a, **k):
        pass
    def setResizeColumn(self, idx):
        self._resize_col = idx
listctrl.ListCtrlAutoWidthMixin = ListCtrlAutoWidthMixin
mixins.listctrl = listctrl

sys.modules['wx'] = wx
sys.modules['wx.lib'] = wx_lib
sys.modules['wx.lib.agw'] = wx_lib.agw
sys.modules['wx.lib.agw.labelbook'] = labelbook
sys.modules['wx.lib.buttons'] = wx_lib.buttons
wx.lib = wx_lib
wx.lib.agw = wx_lib.agw
wx.lib.buttons = wx_lib.buttons
setattr(wx, '__getattr__', lambda name: 0)
setattr(labelbook, '__getattr__', lambda name: 0)

# register mixins after wx.lib exists
sys.modules['wx.lib.mixins'] = mixins
sys.modules['wx.lib.mixins.listctrl'] = listctrl
wx.lib.mixins = mixins

# stub pydispatcher
pydispatch = ModuleType('pydispatch')
dispatcher = ModuleType('pydispatch.dispatcher')
def _nop(*a, **k):
    return None
setattr(dispatcher, 'connect', _nop)
setattr(dispatcher, 'send', _nop)
sys.modules['pydispatch'] = pydispatch
sys.modules['pydispatch.dispatcher'] = dispatcher

# stub appdirs
appdirs = ModuleType('appdirs')
class AppDirsStub:
    def __init__(self, *a, **k):
        self.user_config_dir = r'd:/Ecu Hacking/HondaECU_2.0/.config'
sys.modules['appdirs'] = appdirs
sys.modules['appdirs.AppDirs'] = AppDirsStub
setattr(appdirs, 'AppDirs', AppDirsStub)

# stub usb.util
usb = ModuleType('usb')
usb.util = ModuleType('usb.util')
sys.modules['usb'] = usb
sys.modules['usb.util'] = usb.util

# stub eculib.honda
eculib = ModuleType('eculib')
ecuh = ModuleType('eculib.honda')
setattr(ecuh, 'ECUSTATE', Dummy())
setattr(ecuh, 'checksum8bitHonda', lambda *a, **k: 0)
sys.modules['eculib'] = eculib
sys.modules['eculib.honda'] = ecuh

# stub threads to prevent hardware interaction
threads_pkg = ModuleType('threads')
threads_kline = ModuleType('threads.kline')
class KlineWorkerStub:
    def __init__(self, parent=None):
        pass
    def start(self):
        return None
threads_kline.KlineWorker = KlineWorkerStub
threads_usb = ModuleType('threads.usb')
class USBMonitorStub:
    def __init__(self, parent=None):
        pass
    def start(self):
        return None
threads_usb.USBMonitor = USBMonitorStub
sys.modules['threads'] = threads_pkg
sys.modules['threads.kline'] = threads_kline
sys.modules['threads.usb'] = threads_usb

# Run the main module with safe args
if __name__ == '__main__':
    import runpy
    import os
    # run the package's __main__.py in a fresh namespace
    print('Starting headless run (safe mode)')
    try:
        runpy.run_path(os.path.join(SRC_DIR, '__main__.py'), run_name='__main__')
    except SystemExit as e:
        print('Exited:', e)
    except Exception as e:
        print('Import/run error:', type(e).__name__, e)
else:
    print('Imported headless_run')
