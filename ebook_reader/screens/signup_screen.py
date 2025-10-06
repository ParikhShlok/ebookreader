from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.popup import Popup
import requests

class SignUpScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        layout = BoxLayout(orientation='vertical', spacing=10, padding=10)

        self.username_input = TextInput(hint_text="Username", size_hint_y=None, height=40)
        self.password_input = TextInput(hint_text="Password", password=True, size_hint_y=None, height=40)
        self.confirm_password_input = TextInput(hint_text="Confirm Password", password=True, size_hint_y=None, height=40)

        signup_btn = Button(text="Sign Up", size_hint_y=None, height=50)
        signup_btn.bind(on_press=self.signup)

        back_btn = Button(text="Back to Login", size_hint_y=None, height=50)
        back_btn.bind(on_press=self.go_to_login)

        layout.add_widget(self.username_input)
        layout.add_widget(self.password_input)
        layout.add_widget(self.confirm_password_input)
        layout.add_widget(signup_btn)
        layout.add_widget(back_btn)

        self.add_widget(layout)

    def signup(self, instance):
        username = self.username_input.text
        password = self.password_input.text
        confirm_password = self.confirm_password_input.text

        if password != confirm_password:
            popup = Popup(title="Password Error", content=Label(text="Passwords do not match!"), size_hint=(0.7, 0.4))
            popup.open()
            return

        # Make an HTTP POST request to register.php (assumed to be hosted on your server)
        url = 'http://localhost/ebook_api/register.php'
        data = {'username': username, 'password': password}
        response = requests.post(url, data=data)

        if "successful" in response.text:
            popup = Popup(title="Registration Successful", content=Label(text="You can now log in!"), size_hint=(0.7, 0.4))
            popup.open()
            self.manager.current = 'login'  # Go to login screen after successful registration
        else:
            popup = Popup(title="Registration Failed", content=Label(text=response.text), size_hint=(0.7, 0.4))
            popup.open()

    def go_to_login(self, instance):
        self.manager.current = 'login'  # Navigate back to the Login screen
