from ursina import *
app = Ursina(development_mode=False, use_ingame_console=True)
def input(key):
    print(key)
app.run()
