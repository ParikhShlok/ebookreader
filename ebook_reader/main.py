# main.py

from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, FadeTransition

from screens.splash_screen import SplashScreen
from screens.login_screen import LoginScreen
from screens.signup_screen import SignUpScreen
from screens.ebook_app import EbookApp
from screens.upload_screen import UploadScreen
from screens.fetch_screen import FetchScreen

class MyApp(App):
    def build(self):
        sm = ScreenManager(transition=FadeTransition())

        # Add all screens
        sm.add_widget(SplashScreen(name='SplashScreen'))
        sm.add_widget(LoginScreen(name='login'))
        sm.add_widget(SignUpScreen(name='signup'))
        sm.add_widget(EbookApp(name='main'))
        sm.add_widget(UploadScreen(name='upload'))
        sm.add_widget(FetchScreen(name='fetch'))

        # Start with splash
        sm.current = 'SplashScreen'

        return sm

if __name__ == '__main__':
    MyApp().run()
