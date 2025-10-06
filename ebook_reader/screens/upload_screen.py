from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.filechooser import FileChooserIconView
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.popup import Popup
from handlers.api_handler import upload_pdf_to_server

class UploadScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        layout = BoxLayout(orientation='vertical', spacing=10, padding=10)

        self.file_chooser = FileChooserIconView()
        layout.add_widget(self.file_chooser)

        upload_btn = Button(text="Upload PDF", size_hint_y=None, height=50)
        upload_btn.bind(on_press=self.upload_pdf)
        layout.add_widget(upload_btn)

        back_btn = Button(text="Back to Main", size_hint_y=None, height=50)
        back_btn.bind(on_press=self.go_back)
        layout.add_widget(back_btn)

        self.add_widget(layout)

    def upload_pdf(self, instance):
        file_path = self.file_chooser.selection[0] if self.file_chooser.selection else None
        if file_path:
            try:
                response = upload_pdf_to_server(file_path)
                popup = Popup(title="Upload", content=Label(text="Upload Successful!"),
                              size_hint=(0.6, 0.4))
                popup.open()
            except Exception as e:
                popup = Popup(title="Error", content=Label(text=f"Upload failed: {e}"),
                              size_hint=(0.6, 0.4))
                popup.open()

    def go_back(self, instance):
        self.manager.current = 'main'
