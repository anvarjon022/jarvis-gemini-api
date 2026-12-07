"""Local Windows voice activation while the JARVIS window is closed."""
import os
from pathlib import Path

from PyQt6.QtCore import QObject, QProcess
from PyQt6.QtGui import QIcon
from PyQt6.QtWidgets import QApplication, QMenu, QSystemTrayIcon

from core import edition, inputlock

# System.Speech uses the installed recognizer and the default microphone.
_RECOGNIZE = """
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Speech
$engine = [System.Speech.Recognition.SpeechRecognitionEngine]::InstalledRecognizers() |
    Sort-Object { $_.Culture.TwoLetterISOLanguageName -ne 'en' } | Select-Object -First 1
if (!$engine) { throw 'Install Windows Speech Recognition for a language first.' }
$r = [System.Speech.Recognition.SpeechRecognitionEngine]::new($engine)
try {
    $words = [System.Speech.Recognition.Choices]::new([string[]]@('Jarvis', 'Hey Jarvis'))
    $grammar = [System.Speech.Recognition.GrammarBuilder]::new()
    $grammar.Culture = $engine.Culture
    $grammar.Append($words)
    $r.LoadGrammar([System.Speech.Recognition.Grammar]::new($grammar))
    $r.SetInputToDefaultAudioDevice()
    [Console]::WriteLine("READY")
    while ($true) {
        $hit = $r.Recognize([TimeSpan]::FromSeconds(3))
        if ($hit -and $hit.Confidence -ge 0.72) { break }
    }
} finally { $r.Dispose() }
"""


class Standby(QObject):
    def __init__(self, window, change):
        super().__init__(window)
        self.window = window
        self.change = change
        self.active = False
        self.listener = None
        icon = QIcon(str(Path(__file__).resolve().parents[1] / "config" / "jarvis.ico"))
        self.tray = QSystemTrayIcon(icon, self)
        self.menu = QMenu(window)
        self.menu.addAction("Open JARVIS", self.restore)
        self.menu.addAction("Quit JARVIS completely", QApplication.instance().quit)
        self.tray.setContextMenu(self.menu)
        self.tray.setToolTip(edition.TITLE)
        self.tray.activated.connect(self._tray_clicked)
        self.tray.show()
        QApplication.instance().aboutToQuit.connect(self.stop_listener)

    def _tray_clicked(self, reason):
        if reason in (QSystemTrayIcon.ActivationReason.Trigger,
                      QSystemTrayIcon.ActivationReason.DoubleClick):
            self.restore()

    def enter(self):
        if self.active:
            return
        self.active = True
        self.change(True)
        self.window.stop_camera_stream()
        self.window.hide()
        self.tray.setToolTip("JARVIS standby")
        if self.window._muted or inputlock.held():
            self.tray.showMessage("JARVIS", "Microphone paused. Open JARVIS from the tray.")
            return
        proc = QProcess(self)
        self.listener = proc
        proc.readyReadStandardOutput.connect(lambda: self._ready(proc))
        proc.finished.connect(lambda code, status: self._finished(proc, code))
        proc.errorOccurred.connect(lambda error: self._failed(proc, proc.errorString())
                                   if error == QProcess.ProcessError.FailedToStart else None)
        shell = Path(os.environ["SystemRoot"]) / "System32/WindowsPowerShell/v1.0/powershell.exe"
        proc.start(str(shell), ["-NoLogo", "-NoProfile", "-NonInteractive", "-WindowStyle",
                                "Hidden", "-Command", _RECOGNIZE])

    def _ready(self, proc):
        if proc is self.listener and bytes(proc.readAllStandardOutput()).strip() == b"READY":
            self.tray.setToolTip(f"{edition.TITLE} — say Jarvis")
            self.tray.showMessage("JARVIS", "Say Jarvis to open the assistant.")

    def _failed(self, proc, detail):
        if proc is self.listener:
            self.listener = None
            self.tray.setToolTip("JARVIS standby — click to open")
            self.tray.showMessage("Voice activation unavailable", "Click the JARVIS icon to open it.")
            self.window._log_sig.emit(f"ERR: Windows speech recognition: {detail[:300]}")
        proc.deleteLater()

    def _finished(self, proc, code):
        if proc is not self.listener:
            return
        if code:
            self._failed(proc, bytes(proc.readAllStandardError()).decode(errors="replace").strip())
            return
        self.listener = None
        proc.deleteLater()
        if self.active and not inputlock.held() and not self.window._muted:
            self.restore(voice=True)

    def stop_listener(self):
        proc, self.listener = self.listener, None
        if proc:
            proc.kill()
            proc.waitForFinished(1500)
            proc.deleteLater()

    def restore(self, voice=False):
        self.stop_listener()
        if self.active:
            self.active = False
            self.change(False, voice=voice)
        self.tray.setToolTip(edition.TITLE)
        self.window.showNormal()
        self.window.raise_()
        self.window.activateWindow()
