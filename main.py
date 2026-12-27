import os
import subprocess
import requests
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.label import Label

API_URL = "https://huggingface.co"

class RockyVideoApp(App):
    def build(self):
        layout = BoxLayout(orientation='vertical', padding=20, spacing=12)
        self.token_input = TextInput(hint_text='Paste Hugging Face Token (hf_...) here', size_hint=(1, 0.12), multiline=False)
        self.prompt = TextInput(hint_text='Enter story/matter (separate scenes with full stops . for 1-min video)...', size_hint=(1, 0.35))
        btn = Button(text='Generate 1-Min 4K Video', size_hint=(1, 0.15), background_color=(0.1, 0.6, 0.9, 1))
        btn.bind(on_press=self.create_video)
        self.status = Label(text='Ready for 4K Video', size_hint=(1, 0.2))
        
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
        
        sentences = [s.strip() for s in self.prompt.text.split('.') if s.strip()]
        if not sentences:
            self.status.text = "Please enter some matter!"
            return

        headers = {"Authorization": f"Bearer {token}"}
        clip_files = []
        
        try:
            for idx, scene in enumerate(sentences[:12]):
                self.status.text = f"Generating clip {idx+1}/{len(sentences[:12])}..."
                res = requests.post(API_URL, headers=headers, json={"inputs": scene})
                if res.status_code == 200:
                    fname = f"/sdcard/Download/clip_{idx}.mp4"
                    with open(fname, "wb") as f:
                        f.write(res.content)
                    clip_files.append(fname)
                else:
                    self.status.text = f"API Error {res.status_code} on clip {idx+1}"
                    return

            self.status.text = "Merging clips & Upscaling to 4K (3840x2160)..."
            list_path = "/sdcard/Download/clips.txt"
            with open(list_path, "w") as lf:
                for cf in clip_files:
                    lf.write(f"file '{cf}'\n")

            merged_path = "/sdcard/Download/merged_temp.mp4"
            final_4k_path = "/sdcard/Download/Rocky_4K_Video.mp4"

            subprocess.run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", list_path, "-c", "copy", merged_path], check=True)
            subprocess.run(["ffmpeg", "-y", "-i", merged_path, "-vf", "scale=3840:2160:flags=lanczos,unsharp=5:5:1.0:5:5:0.0", "-c:v", "libx264", "-crf", "18", "-preset", "fast", final_4k_path], check=True)
            
            self.status.text = "Done! Saved as Rocky_4K_Video.mp4 in Downloads."
        except Exception as e:
            self.status.text = f"Error: {str(e)}"

if __name__ == '__main__':
    RockyVideoApp().run()
