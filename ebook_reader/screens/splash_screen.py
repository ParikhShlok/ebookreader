# screens/splash_screen.py

from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.image import Image
from kivy.uix.label import Label
from kivy.clock import Clock
from kivy.core.window import Window

# Optional: simulate mobile screen size during testing
Window.size = (360, 640)

class SplashScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        layout = BoxLayout(orientation='vertical', spacing=20, padding=20)
        
        # Add your logo/image
        logo = Image(source='assets/logo.jpg', size_hint=(1, 0.6))
        
        # Add a welcome label
        label = Label(text='Welcome to eBook App', font_size='20sp', size_hint=(1, 0.2))
        
        layout.add_widget(logo)
        layout.add_widget(label)

        self.add_widget(layout)

    def on_enter(self):
        Clock.schedule_once(self.go_to_login, 10)  # Navigate after  seconds

    def go_to_login(self, dt):
        self.manager.current = 'login'
