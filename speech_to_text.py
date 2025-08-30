import speech_recognition as sr

def transcribe_audio():
    # Initialize recognizer
    recognizer = sr.Recognizer()
    
    # Use microphone as source
    with sr.Microphone() as source:
        print("Adjusting for ambient noise... Please wait.")
        recognizer.adjust_for_ambient_noise(source, duration=5)
        
        print("Ready! Start speaking...")
        try:
            # Listen for audio input
            audio = recognizer.listen(source, timeout=10, phrase_time_limit=30)
            
            print("Processing audio...")
            # Convert audio to text using Google's Speech Recognition
            text = recognizer.recognize_google(audio)
            
            print("Transcription:")
            print(text)
            return text
            
        except sr.WaitTimeoutError:
            print("No speech detected within timeout period.")
            return None
        except sr.UnknownValueError:
            print("Could not understand the audio.")
            return None
        except sr.RequestError as e:
            print(f"Could not request results; {e}")
            return None

def save_transcription(text, filename="transcription.txt"):
    if text:
        with open(filename, 'w') as file:
            file.write(text)
        print(f"Transcription saved to {filename}")

if __name__ == "__main__":
    # Run transcription
    transcribed_text = transcribe_audio()
    
    # Save transcription to file if successful
    if transcribed_text:
        save_transcription(transcribed_text)