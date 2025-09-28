import tkinter as tk
from tkinter import messagebox, ttk
import boto3
import pygame
import os
from datetime import datetime

class TextToSpeechApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Text-to-Speech with Amazon Polly")
        self.root.geometry("400x500")
        
        # Initialize pygame for audio playback
        pygame.mixer.init()
        
        # AWS Polly client
        self.polly_client = boto3.client(
            'polly',
            region_name='us-east-1',
            aws_access_key_id='YOUR_ACCESS_KEY',
            aws_secret_access_key='YOUR_SECRET_KEY'
        )
        
        # GUI elements
        tk.Label(root, text="Enter Text:", font=("Arial", 12)).pack(pady=10)
        
        self.text_input = tk.Text(root, height=5, width=40)
        self.text_input.pack(pady=10)
        
        tk.Label(root, text="Select Voice:", font=("Arial", 12)).pack(pady=10)
        
        self.voice_var = tk.StringVar(value="Joanna")
        voices = ["Joanna", "Matthew", "Emma", "Brian", "Amy"]
        self.voice_menu = ttk.Combobox(root, textvariable=self.voice_var, values=voices, state="readonly")
        self.voice_menu.pack(pady=10)
        
        tk.Button(root, text="Convert to Speech", command=self.convert_to_speech).pack(pady=10)
        tk.Button(root, text="Save Audio", command=self.save_audio, state="disabled").pack(pady=10)
        
        self.status_label = tk.Label(root, text="", font=("Arial", 10))
        self.status_label.pack(pady=10)
        
        self.audio_file = None

    def convert_to_speech(self):
        text = self.text_input.get("1.0", tk.END).strip()
        voice = self.voice_var.get()
        
        if not text:
            messagebox.showwarning("Input Error", "Please enter some text!")
            return
        
        self.status_label.config(text="Converting...")
        self.root.update()
        
        try:
            response = self.polly_client.synthesize_speech(
                Text=text,
                OutputFormat='mp3',
                VoiceId=voice,
                Engine='neural'
            )
            
            # Save the audio stream temporarily
            self.audio_file = f"output_{datetime.now().strftime('%Y%m%d_%H%M%S')}.mp3"
            with open(self.audio_file, 'wb') as file:
                file.write(response['AudioStream'].read())
            
            # Play the audio
            pygame.mixer.music.load(self.audio_file)
            pygame.mixer.music.play()
            
            self.status_label.config(text="Conversion successful! Playing audio...")
            self.root.after(2000, lambda: self.status_label.config(text="Ready"))
            tk.Button(self.root, text="Save Audio", command=self.save_audio, state="normal").pack(pady=10)
            
        except Exception as e:
            self.status_label.config(text=f"Error: {str(e)}")
            messagebox.showerror("Error", f"Failed to convert text: {str(e)}")

    def save_audio(self):
        if not self.audio_file or not os.path.exists(self.audio_file):
            messagebox.showwarning("Error", "No audio file to save!")
            return
        
        save_path = tk.filedialog.asksaveasfilename(defaultextension=".mp3", filetypes=[("MP3 files", "*.mp3")])
        if save_path:
            os.rename(self.audio_file, save_path)
            self.audio_file = None
            self.status_label.config(text="Audio saved successfully!")
            tk.Button(self.root, text="Save Audio", command=self.save_audio, state="disabled").pack(pady=10)

if __name__ == "__main__":
    root = tk.Tk()
    app = TextToSpeechApp(root)
    root.mainloop()