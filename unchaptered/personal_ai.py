import pandas as pd
from datetime import datetime
import pyscript
import nltk
nltk.download('punkt')

data_path = "/Users/alokyadav/Downloads/Coding Projects/ATBSWP/Data_Ai_training/Programming/Kubernetes"
#currently book on japanese, coding, and blender
text = "Hi my name is bob"
tokens = nltk.word_tokenize(text)
tokens
tagged = nltk.pos_tag(tokens)
tagged[0:6]


#/Users/alokyadav/nltk_data path to nltk download