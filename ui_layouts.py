from kivy.core.window import Window
from kivy.properties import ObjectProperty, NumericProperty, StringProperty
from kivy.uix.screenmanager import Screen, ScreenManager
from kivy.lang import Builder
from ui_controls import UIControls


from sql_db import Database
from kivymd.uix.list import MDListItem, MDListItemHeadlineText, MDListItemSupportingText, MDListItemTrailingIcon
from kivymd.uix.button import MDIconButton
import time
from kivy.properties import ObjectProperty
from kivymd.uix.boxlayout import MDBoxLayout
from kivy.clock import Clock
from kivymd.uix.scrollview import ScrollView

KV = '''
ScreenManager:
    
    MainScreen:
    NotesView:
    NotesEditor:
    NotesViewEdit:


<NoteWidget>:

    MDListItemHeadlineText:
        text:root.title
                    
    MDListItemSupportingText:
        text: root.date
                    
    MDIconButton
        id: button_id
        icon:"playlist-edit"
        style:"filled"
        pos_hint:{"center_x": 1, "center_y": .5}

        on_release: 
            root.upload()
            app.root.current = 'NotesView'
            
            
    MDActionTopAppBarButton:
        icon: "trash-can-outline"
        pos_hint:{"center_x": 1, "center_y": .5}    
            
        on_release: app.show_delete_alert_dialog()
            
         
                    
                


<Mainer>:
    MDBoxLayout:
        id: box_id
        orientation: "vertical"
        adaptive_height: True
        MDTopAppBar:
            type: "small"
            panel_color: '#dbe8d3'
            size_hint_x: 1
            pos_hint: {"center_x": 0.5,"center_y": 0.95}
            MDTopAppBarLeadingButtonContainer:

                MDActionTopAppBarButton:
                    icon: 'carts-playing-spade-multiple-outline'

            MDTopAppBarTitle:
                text: "Your notes"
                halign: "center"

            MDTopAppBarTrailingButtonContainer:

                MDActionTopAppBarButton:
                    icon: "pencil"
                    on_release: app.root.current = 'NotesEditor'
                    
                
        MDDivider:             
                
                    
                    
                



        Widget:
    
<MainScreen>:
    name:"MainScreen"
    MDScreen:
        md_bg_color: self.theme_cls.backgroundColor
        id: screen_id  
        Mainer:
            id: scroll_id




<NotesView>:
    name:"NotesView"
    
     
    MDScreen:
        md_bg_color: self.theme_cls.backgroundColor
        ScrollView:
            MDBoxLayout:
                orientation: "vertical"
                adaptive_height: True

                MDTopAppBar:
                    type: "small"
                    size_hint_x: 1
                    pos_hint: {"center_x": 0.5,"center_y": 0.95}
                    md_bg_color: '#f7f7e5'  

                    MDTopAppBarLeadingButtonContainer:

                        MDActionTopAppBarButton:
                            icon: "arrow-left"
                            on_release: 
                                root.manager.current = 'MainScreen'
                                 

                    MDTopAppBarTitle:
                        id: title
                        text: root.text_title
                        halign: "center"

                    MDTopAppBarTrailingButtonContainer:

                        MDActionTopAppBarButton:
                            icon: "pencil"
                            on_release: root.manager.current = 'NotesViewEdit'

                        
                MDDivider:   

                MDBoxLayout:
                    orientation: "vertical"
                    adaptive_height: True
                    MDLabel:
                        id: contents
                        adaptive_height: True    
                        text: root.text_contents
                        halign: "left"
                        spacing: "50dp"
                        padding: "10dp", "10dp"



                Widget:
                Label:
                    id: hidden_id
                    text: root.text1
                    text_color: '#000000'

<NotesViewEdit>:
    name:"NotesViewEdit"
    
    MDScreen:
        md_bg_color: self.theme_cls.backgroundColor
        ScrollView:
            do_scroll_x: False
            MDBoxLayout:
                orientation: "vertical"
                id:box_for_textbox
                adaptive_height: True

                MDTopAppBar:
                    type: "small"
                    size_hint_x: 1
                    pos_hint: {"center_x": 0.5,"center_y": 0.95}
                    md_bg_color: '#f7f7e5'  

                    MDTopAppBarLeadingButtonContainer:

                        MDActionTopAppBarButton:
                            icon: "arrow-left"
                            on_release: app.show_edit_alert_dialog()

                    MDTopAppBarTitle:
                        text: "Your notes"
                        
                MDDivider:
                
                MDBoxLayout:
                    orientation: "vertical"
                    spacing: "50dp"
                    padding: "24dp"
                    md_bg_color: self.theme_cls.backgroundColor 
                    adaptive_height: True


                    MDTextField:
                        id: title_e
                        
                        mode: "filled"
                        multiline: False
                        theme_bg_color: "Custom"
                        fill_color_normal: self.theme_cls.backgroundColor 

                        MDTextFieldHelperText:
                            text: "Title"
                            mode: "persistent"

                        MDTextFieldMaxLengthText:
                            max_text_length: 30

                    MDTextField:
                        id: contents_e
                        
                        theme_bg_color: "Custom"
                        fill_color_normal: self.theme_cls.backgroundColor 
                        mode: "filled"
                        multiline: True

                        MDTextFieldHelperText:
                            text: "Your note"


                    Widget:               
                

	
<NotesEditor>:
    name:"NotesEditor" 
    on_pre_enter:
        title.text = ''
        contents.text = ''
    MDScreen:
        md_bg_color: self.theme_cls.backgroundColor
        ScrollView:
            do_scroll_x: False
            MDBoxLayout:
                orientation: "vertical"
                id:box_for_textbox
                adaptive_height: True

                MDTopAppBar:
                    type: "small"
                    size_hint_x: 1
                    pos_hint: {"center_x": 0.5,"center_y": 0.95}
                    md_bg_color: '#f7f7e5'  

                    MDTopAppBarLeadingButtonContainer:

                        MDActionTopAppBarButton:
                            icon: "arrow-left"
                            on_release: app.show_save_alert_dialog()

                    MDTopAppBarTitle:
                        text: "Your notes"

                    MDTopAppBarTrailingButtonContainer:    
                        MDActionTopAppBarButton:
                            icon: "trash-can-outline"
                            on_release: app.show_delete_alert_dialog()

                MDDivider:

                MDBoxLayout:
                    orientation: "vertical"
                    spacing: "50dp"
                    padding: "24dp"
                    md_bg_color: self.theme_cls.backgroundColor 
                    adaptive_height: True


                    MDTextField:
                        id: title
                        mode: "filled"
                        multiline: False
                        theme_bg_color: "Custom"
                        fill_color_normal: self.theme_cls.backgroundColor 

                        MDTextFieldHelperText:
                            text: "Title"
                            mode: "persistent"

                        MDTextFieldMaxLengthText:
                            max_text_length: 30

                    MDTextField:
                        id: contents
                        theme_bg_color: "Custom"
                        fill_color_normal: self.theme_cls.backgroundColor 
                        mode: "filled"
                        multiline: True

                        MDTextFieldHelperText:
                            text: "Your note"


                    Widget:               




'''

class NoteWidget(MDListItem):
    database_id =NumericProperty()
    title = StringProperty()
    date =StringProperty()
    def __init__(self,database_id,title,date, **kwargs):
        super(NoteWidget, self).__init__(**kwargs)
        self.database_id = database_id
        self.title = title
        self.date = date




    def remove(self):
        self.parent.remove_widget(self)

    def upload(self):
        #self.parent.carry_over = self.database_id
        Database.add_to_buffer(self.database_id)



class Mainer(ScrollView):
    def __init__(self, **kwargs):
        super(Mainer, self).__init__(**kwargs)

        Clock.schedule_interval(lambda *args: self.display_notes(self.ids.box_id),1)
        '''if Database.get_from_buffer() > 0:
            self.carry_over = str(Database.get_from_buffer())
        else:
            self.carry_over = str(Database.get_from_buffer())'''


    notes_displayed = {}

    carry_over = NumericProperty(lambda x: MainScreen.check_db())


    def display_notes(self, somewhere, *args):
        total = Database.how_many_notes()
        total_arr = Database.get_all_ids()
        nt=list(self.notes_displayed)
        #total_arr = list(range(1, total + 1))
        total_arr2 = [x for x in total_arr if x not in nt]
        self.notes_displayed = set(nt + total_arr)

        if total <= 0:
            pass
        else:
            for i in total_arr2:

                title, contents, date = Database.load_note(i)
                if title is None: title = 'error';contents = 'error'; date = str(i)


                somewhere.add_widget(NoteWidget(str(i),title,date))


class MainScreen(Screen):
    @staticmethod
    def check_db():
        try:
            data = Database.get_from_buffer()

            return data
        except:
            Clock.schedule_once(lambda *args: MainScreen.check_db(),1)
    #carry_over = Mainer.carry_over#"Carry over didn't happen at MainScreen level"








    



class NotesEditor(Screen):
    pass




class NotesView(Screen):
    text1 = StringProperty()
    text_title, text_contents, date = StringProperty(), StringProperty(), StringProperty()
    carry = MainScreen.check_db()
    def __init__(self, **kwargs):
        super(NotesView, self).__init__(**kwargs)
        self.carry = MainScreen.check_db()
        try:
            self.load()
        except:
            Clock.schedule_once(lambda *args: self.load,1)

    def on_pre_enter(self, *args):
        self.carry = MainScreen.check_db()
        self.load()





    def load(self):
        self.text1 = str(self.carry)
        self.text_title, self.text_contents, self.date = Database.load_note(self.carry)


class NotesViewEdit(Screen):
    title = StringProperty()
    contents = StringProperty()
    def __init__(self, **kwargs):
        super(NotesViewEdit,self).__init__(**kwargs)
        try:
            self.load()
        except:
            Clock.schedule_once(lambda *args: self.load,1)
        #self.title_e = self.title.replace(self.title,self.title)
        #self.contents_e = self.contents.replace(self.contents,self.contents)

    def on_pre_enter(self, *args):
        try:
            self.load()
            self.ids.title_e.text = self.title
            self.ids.contents_e.text = self.contents
        except:
            Clock.schedule_once(lambda *args: self.on_pre_enter(*args),0.5)



    def load(self):

        self.title, self.contents, self.date = Database.load_note(NotesView.carry)





class UILayout(NotesEditor,MainScreen,NotesView,UIControls,ScreenManager):
    sm = ScreenManager()
    # sm.add_widget(LoadScreen(name="LoadScreen"))
    sm.add_widget(MainScreen(name="MainScreen"))
    sm.add_widget(NotesEditor(name="NotesEditor"))
    sm.add_widget(NotesView(name="NotesView"))
    sm.add_widget(NotesViewEdit(name="NotesViewEdit"))
    sm.current = 'MainScreen'

    @classmethod
    def callback(cls, *args):
        s=NotesView(name='NotesView')
        cls.sm.switch_to(s)

    @classmethod
    def switch_screen(cls,number,carry_over=None):
        if number == 1: cls.sm.switch_to(MainScreen("MainScreen"))
        elif number == 2: cls.manager.current ='NotesView'
        elif number == 3: cls.sm.switch_to(NotesEditor(name="NotesEditor"))

    @staticmethod
    def return_KV():
        return Builder.load_string(KV)



