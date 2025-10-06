# screens/fetch_screen.py
from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label
from kivy.uix.popup import Popup
import webbrowser
from handlers.api_handler import fetch_pdfs_from_server

class FetchScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        layout = BoxLayout(orientation='vertical', padding=10, spacing=10)

        self.scroll = ScrollView()
        self.pdf_list = BoxLayout(orientation="vertical", size_hint_y=None, spacing=10)
        self.pdf_list.bind(minimum_height=self.pdf_list.setter('height'))
        self.scroll.add_widget(self.pdf_list)

        refresh_btn = Button(text="Refresh PDF List", size_hint_y=None, height=50)
        refresh_btn.bind(on_press=self.load_pdfs)

        back_btn = Button(text="Back to Main", size_hint_y=None, height=50)
        back_btn.bind(on_press=lambda x: setattr(self.manager, 'current', 'main'))

        layout.add_widget(refresh_btn)
        layout.add_widget(self.scroll)
        layout.add_widget(back_btn)
        self.add_widget(layout)

        self.load_pdfs()

    def load_pdfs(self, *args):
        try:
            data = fetch_pdfs_from_server()
            self.pdf_list.clear_widgets()
            for pdf in data:
                btn = Button(text=pdf["filename"], size_hint_y=None, height=40)
                btn.bind(on_press=lambda x, pdf_id=pdf["id"]: self.open_pdf(pdf_id))
                self.pdf_list.add_widget(btn)
        except Exception as e:
            popup = Popup(title="Error", content=Label(text=str(e)), size_hint=(0.7, 0.4))
            popup.open()

    def open_pdf(self, pdf_id):
        url = f"http://localhost/ebook_api/download.php?id={pdf_id}"
        webbrowser.open(url)
