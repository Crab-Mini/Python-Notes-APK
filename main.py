
from sql_db import Database
from ui_layouts import *
from kivymd.app import MDApp
from kivy.clock import Clock



class NotesApp(MDApp,UILayout):

    def build(self):
        Database.start_db()

        self.theme_cls.primary_palette = "Green"

        return UILayout.return_KV()









#    Window.size = [dp(350), dp(600)] #Uncomment if on pc

NotesApp().run()