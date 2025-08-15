from Plugins.Plugin import PluginDescriptor
from .ui import MainScreen

PLUGIN_VERSION = "1.6"  # Sinhronizovano sa najnovijim MainScreen
PLUGIN_NAME = "..:: speedy005E2Converter ::.."

def main(session, **kwargs):
    session.open(MainScreen)

def Plugins(**kwargs):
    return [
        PluginDescriptor(
            name="speedy005Converter",
            description=f"Convert m3u to enigma2 (Version {PLUGIN_VERSION})",
            where=PluginDescriptor.WHERE_PLUGINMENU,
            icon="/usr/lib/enigma2/python/Plugins/Extensions/speedy005Converter/icon.png",
            fnc=main,
        )
    ]
