from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.anchorlayout import AnchorLayout
from kivy.uix.button import Button
from kivy.uix.image import Image
from kivy.uix.label import Label
from kivy.uix.popup import Popup
from kivy.metrics import dp
from kivy.core.window import Window
from kivy.uix.behaviors import ButtonBehavior

# Set default mobile resolution for testing on desktop
Window.size = (360, 640)

# ImageButton class: A custom button with an image and text
class ImageButton(ButtonBehavior, BoxLayout):
    def __init__(self, image_path, text, on_press_callback, **kwargs):
        super().__init__(orientation='vertical', spacing=5, size_hint=(None, None),
                         size=(dp(100), dp(120)), **kwargs)

        self.image = Image(source=image_path, size_hint=(1, 0.8))
        self.label = Label(text=text, size_hint=(1, 0.2), font_size='14sp', halign='center')
        self.label.bind(size=self.label.setter('text_size'))  # wrap text center

        self.add_widget(self.image)
        self.add_widget(self.label)

        self.bind(on_press=on_press_callback)

# EbookApp class: Main screen for the app
class EbookApp(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        # Main layout of the screen
        main_layout = BoxLayout(orientation='vertical')

        # AnchorLayout to pin the buttons to the top
        anchor = AnchorLayout(anchor_y='top', size_hint=(1, None), height=dp(150))

        # Create a horizontal layout for the buttons
        button_row = BoxLayout(size_hint=(None, None), size=(dp(320), dp(130)), spacing=10)

        # Create buttons
        upload_btn = ImageButton("assets/upload.png", "Upload PDF", self.go_to_upload)
        fetch_btn = ImageButton("assets/download.png", "Read PDFs", self.go_to_fetch)
        about_btn = ImageButton("assets/logo.png", "About Us", self.show_about)

        # Add buttons to the row
        button_row.add_widget(upload_btn)
        button_row.add_widget(fetch_btn)
        button_row.add_widget(about_btn)

        # Add button row to anchor
        anchor.add_widget(button_row)

        # Add the anchor to the main layout
        main_layout.add_widget(anchor)

        # Add more widgets below if needed
        # main_layout.add_widget(Label(text="Welcome!", size_hint=(1, None), height=40))

        self.add_widget(main_layout)

    def go_to_upload(self, instance):
        self.manager.current = 'upload'

    def go_to_fetch(self, instance):
        self.manager.current = 'fetch'

    def show_about(self, instance):
        popup = Popup(
            title="About Us",
            content=Label(text="This app allows you to upload and fetch PDF files.", halign='center'),
            size_hint=(0.7, 0.4)
        )
        popup.open()

