from kivy.uix.widget import Widget
from kivymd.uix.dialog import (
    MDDialog,
    MDDialogIcon,
    MDDialogHeadlineText,
    MDDialogSupportingText,
    MDDialogButtonContainer,
    MDDialogContentContainer,
)
from kivymd.uix.button import MDButton, MDButtonText
from kivy.metrics import dp
from kivymd.uix.list import MDListItem, MDListItemHeadlineText, MDListItemSupportingText, MDListItemTrailingIcon
import sql_db
from sql_db import Database
from ui_layouts import *

class UIControls:

    def show_delete_alert_dialog(self):
        self.dialog=MDDialog(
            MDDialogHeadlineText(
                text='Are you sure you want to delete this note?',
            ),
            MDDialogButtonContainer(
                Widget(),
                MDButton(
                    MDButtonText(text="Cancel"),
                    style="text",
                    on_release=self.close_dialog
                ),
                MDButton(
                    MDButtonText(text="Delete"),
                    style="text",
                    on_release=self.delete_dialog
                ),
                spacing="8dp",
            ),
        )
        self.dialog.open()
    def show_edit_alert_dialog(self):
        self.dialog=MDDialog(
            MDDialogHeadlineText(
                text='Do you want to save the edit on this note?',
            ),
            MDDialogButtonContainer(
                Widget(),
                MDButton(
                    MDButtonText(text="Cancel"),
                    style="text",
                    on_release=self.close_dialog
                ),
                MDButton(
                    MDButtonText(text="Exit without saving"),
                    style="text",
                    on_release=self.ok_dialog
                ),
                MDButton(
                    MDButtonText(text="Save"),
                    style="text",
                    on_release=self.update_text
                ),
                spacing="8dp",
            ),
        )
        self.dialog.open()

    def show_save_alert_dialog(self):
        self.dialog=MDDialog(
            MDDialogHeadlineText(
                text='Do you want to save this note?',
            ),
            MDDialogButtonContainer(
                Widget(),
                MDButton(
                    MDButtonText(text="Cancel"),
                    style="text",
                    on_release=self.close_dialog
                ),
                MDButton(
                    MDButtonText(text="Exit without saving"),
                    style="text",
                    on_release=self.ok_dialog
                ),
                MDButton(
                    MDButtonText(text="Save"),
                    style="text",
                    on_release=self.save_text
                ),
                spacing="8dp",
            ),
        )
        self.dialog.open()

    def close_dialog(self,*args):
        self.dialog.dismiss()

    def ok_dialog(self,*args):
        self.dialog.dismiss()
        self.root.current = 'MainScreen'

    def delete_dialog(self,*args):
        self.dialog.dismiss()
        Database.delete_note(int(self.root.get_screen('NotesView').ids.hidden_id.text))
    def update_text(self,*args):
        Database.edit_note(self.root.get_screen('NotesView').ids.hidden_id.text,'title',self.root.get_screen('NotesViewEdit').ids.title_e.text)
        Database.edit_note(self.root.get_screen('NotesView').ids.hidden_id.text, 'contents',
                           self.root.get_screen('NotesViewEdit').ids.contents_e.text)
        self.ok_dialog()

    def save_text(self, *args):
        Database.save_note(self.root.get_screen('NotesEditor').ids.title.text,
                           self.root.get_screen('NotesEditor').ids.contents.text)
        self.ok_dialog()
