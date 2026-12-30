# -*- coding: utf-8 -*-
"""Navigateur Chromium installé sur le poste, pour les fabriques qui dessinent des images ou des PDF."""
import os


def navigateur(p):
    for exe in (os.path.join(os.environ.get(v, ""), c) for v in ("ProgramFiles", "ProgramFiles(x86)", "LOCALAPPDATA")
                for c in (r"BraveSoftware\Brave-Browser\Application\brave.exe", r"Google\Chrome\Application\chrome.exe", r"Microsoft\Edge\Application\msedge.exe")):
        if os.path.isfile(exe):
            return p.chromium.launch(executable_path=exe, headless=True)
    return p.chromium.launch(headless=True)
