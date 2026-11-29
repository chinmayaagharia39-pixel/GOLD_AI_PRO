from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.core.window import Window

Window.clearcolor = (0.04, 0.04, 0.06, 1)

class GoldAIApp(App):

    def build(self):
        layout = BoxLayout(
            orientation="vertical",
            padding=20,
            spacing=15
        )

        title = Label(
            text="[b]GOLD AI PRO[/b]",
            markup=True,
            font_size="30sp",
            color=(0.85, 0.65, 0.20, 1)
        )

        subtitle = Label(
            text="ADVANCED GOLD ANALYSIS",
            font_size="15sp"
        )

        upload = Button(
            text="UPLOAD GOLD CHART"
        )

        analysis = Button(
            text="START AI ANALYSIS"
        )

        result = Label(
            text="Your analysis will appear here"
        )

        layout.add_widget(title)
        layout.add_widget(subtitle)
        layout.add_widget(upload)
        layout.add_widget(analysis)
        layout.add_widget(result)

        return layout

GoldAIApp().run()
