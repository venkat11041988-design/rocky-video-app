import requests
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.label import Label

API_URL = "https://huggingface.co"

class VideoApp(App):
    def build(self):
        layout = BoxLayout(orientation='vertical', padding=20, spacing=15)
        self.token_input = TextInput(hint_text='Paste Hugging Face Token (hf_...) here', size_hint=(1, 0.15), multiline=False)
        self.prompt = TextInput(hint_text='Enter your video prompt in English...', size_hint=(1, 0.3))
        btn = Button(text='Generate Video', size_hint=(1, 0.15), background_color=(0.1, 0.6, 0.9, 1))
        btn.bind(on_press=self.create_video)
        self.status = Label(text='Ready', size_hint=(1, 0.2))
        
        layout.add_widget(self.token_input)
        layout.add_widget(self.prompt)
        layout.add_widget(btn)
        layout.add_widget(self.status)
        return layout

    def create_video(self, instance):
        token = self.token_input.text.strip()
        if not token:
            self.status.text = "Please enter Hugging Face Token first!"
            return
        self.status.text = "Generating video... Please wait (1-2 mins)"
        headers = {"Authorization": f"Bearer {token}"}
        try:
            response = requests.post(API_URL, headers=headers, json={"inputs": self.prompt.text})
            if response.status_code == 200:
                with open("/sdcard/Download/ai_video.mp4", "wb") as f:
                    f.write(response.content)
                self.status.text = "Done! Saved as ai_video.mp4 in Downloads."
            else:
                self.status.text = f"Error: {response.status_code}"
        except Exception as e:
            self.status.text = str(e)

if __name__ == '__main__':
    VideoApp().run()
