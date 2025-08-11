from kivy.app import App
from kivy.uix.button import Button
from kivy.uix.boxlayout import BoxLayout

class ClickGame(App):
    def build(self):
        self.score = 0
        layout = BoxLayout(orientation='vertical')

        self.button = Button(text=f"Kattints rám! Pont: {self.score}",
                             font_size=32,
                             on_press=self.add_point)
        layout.add_widget(self.button)
        return layout

    def add_point(self, instance):
        self.score += 1
        self.button.text = f"Kattints rám! Pont: {self.score}"

ClickGame().run()
