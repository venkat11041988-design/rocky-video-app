import flet as ft
import requests

API_URL = "https://huggingface.co"

def main(page: ft.Page):
    page.title = "Rocky Video App"
    page.theme_mode = ft.ThemeMode.DARK
    page.padding = 20

    token_box = ft.TextField(label="Hugging Face Token (hf_...)", password=True, can_reveal_password=True)
    prompt_box = ft.TextField(label="Enter Video Matter / Story (English)", multiline=True, min_lines=4)
    status_text = ft.Text("Ready to generate video", color="green")

    def generate_click(e):
        token = token_box.value.strip()
        matter = prompt_box.value.strip()
        if not token or not matter:
            status_text.value = "Please enter both Token and Video Matter!"
            status_text.color = "red"
            page.update()
            return

        status_text.value = "Generating AI Video... Please wait (1-2 mins)"
        status_text.color = "yellow"
        page.update()

        try:
            headers = {"Authorization": f"Bearer {token}"}
            res = requests.post(API_URL, headers=headers, json={"inputs": matter})
            if res.status_code == 200:
                with open("/sdcard/Download/Rocky_AI_Video.mp4", "wb") as f:
                    f.write(res.content)
                status_text.value = "Success! Saved as Rocky_AI_Video.mp4 in Downloads."
                status_text.color = "green"
            else:
                status_text.value = f"API Error: {res.status_code}"
                status_text.color = "red"
        except Exception as ex:
            status_text.value = f"Error: {str(ex)}"
            status_text.color = "red"
        page.update()

    gen_btn = ft.ElevatedButton("Generate AI Video", on_click=generate_click, width=300, height=50)

    page.add(
        ft.Text("ROCKY VIDEO APP", size=24, weight="bold", color="cyan"),
        token_box,
        prompt_box,
        gen_btn,
        status_text
    )

ft.app(target=main)
