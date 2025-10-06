from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.popup import Popup
import requests

class LoginScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        layout = BoxLayout(orientation='vertical', spacing=10, padding=10)

        self.username_input = TextInput(hint_text="Username", size_hint_y=None, height=40)
        self.password_input = TextInput(hint_text="Password", password=True, size_hint_y=None, height=40)

        login_btn = Button(text="Login", size_hint_y=None, height=50)
        login_btn.bind(on_press=self.login)

        signup_btn = Button(text="Don't have an account? Sign Up", size_hint_y=None, height=50)
        signup_btn.bind(on_press=self.go_to_signup)

        layout.add_widget(self.username_input)
        layout.add_widget(self.password_input)
        layout.add_widget(login_btn)
        layout.add_widget(signup_btn)

        self.add_widget(layout)

    def login(self, instance):
        username = self.username_input.text
        password = self.password_input.text

        # Make an HTTP POST request to login.php (assumed to be hosted on your server)
        url = 'http://localhost/ebook_api/login.php'
        data = {'username': username, 'password': password}
        response = requests.post(url, data=data)

        if response.text == "Login successful!":
            self.manager.current = 'main'  # Go to main screen if login is successful
        else:
            popup = Popup(title="Login Failed", content=Label(text=response.text), size_hint=(0.7, 0.4))
            popup.open()

    def go_to_signup(self, instance):
        self.manager.current = 'signup'  # Navigate to the SignUp screen
