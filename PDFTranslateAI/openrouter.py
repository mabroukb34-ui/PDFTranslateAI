import reflex as rx

from .openrouter import translate_text


class State(rx.State):

    text = ""
    language = "Arabic"
    result = ""

    def translate(self):
        if self.text.strip():
            self.result = translate_text(
                self.text,
                self.language,
            )


def index():

    return rx.container(

        rx.heading(
            "PDFTranslate AI",
            size="8"
        ),

        rx.text_area(
            placeholder="Write some text...",
            value=State.text,
            on_change=State.set_text,
            width="100%",
        ),

        rx.select(
            [
                "Arabic",
                "English",
                "French",
                "Spanish",
                "German",
            ],
            value=State.language,
            on_change=State.set_language,
        ),

        rx.button(
            "Translate",
            on_click=State.translate,
        ),

        rx.divider(),

        rx.heading("Translation"),

        rx.text(State.result),

        spacing="5",
        padding="40px",
        max_width="800px",
    )


app = rx.App()
app.add_page(index)