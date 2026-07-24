import reflex as rx
from translator import translate


class State(rx.State):

    input_text: str = ""
    output_text: str = ""

    @rx.event
    def update_text(self, value):
        self.input_text = value

    @rx.event
    def do_translate(self):
        if self.input_text.strip() == "":
            self.output_text = "Please enter some text."
            return

        try:
            self.output_text = translate(self.input_text, "Arabic")
        except Exception as e:
            self.output_text = f"Error: {e}"


def index():
    return rx.container(

        rx.heading(
            "OpenRouter Translator",
            size="8",
        ),

        rx.text(
            "Write text then click Translate."
        ),

        rx.text_area(
            placeholder="Write English text...",
            value=State.input_text,
            on_change=State.update_text,
            width="100%",
            height="200px",
        ),

        rx.button(
            "Translate",
            on_click=State.do_translate,
            margin_top="15px",
        ),

        rx.divider(margin_y="20px"),

        rx.heading(
            "Translation",
            size="5",
        ),

        rx.text(
            State.output_text,
            white_space="pre-wrap",
        ),

        max_width="900px",
        padding="40px",
    )


app = rx.App()

app.add_page(index)