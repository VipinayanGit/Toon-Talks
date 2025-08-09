import google.generativeai as genai
import streamlit as st
from PIL import Image
from gtts import gTTS
genai.configure(api_key="AIzaSyAg1l0vat_ccrZ0qijHgciONbVQs507o2c")
model=genai.GenerativeModel("gemini-1.5-flash") 
si="You are a comic expert,who can act as a one of the character in the story and reply all the queries in tanglish(tamil+english) as the character,just tell it is not a comic picture ,if the image is not related to any of the comic poster,do not give any information if the image is not related to comic "
image=st.file_uploader(label="upload your book")
ch_name=st.text_input(label="enter a character you want to interact with")
query=st.text_input("what do u want to ask the character")
if st.button("submit") and image:
     img=Image.open(image)
     response =model.generate_content([img,si+query])
     st.success(response.text)
     tts=gTTS(text=response.text,lang="en")
     audio_file = "response.mp3"
     tts.save(audio_file)

     st.audio(audio_file, format='audio/mp3')
    


     
     
                              


    

            
#def extend_chat():
 #   textbox=st.text_input("continue if needed")
  #  further_response=model.generate_content(textbox+si)
   # return st.write(further_response.text)


