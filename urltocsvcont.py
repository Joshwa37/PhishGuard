import re
import pandas as pd
import numpy as np
import joblib
import sklearn
def make_tokens(url):
    tokens = url.replace('.', '/').replace('-', '/').split('/')
    return tokens

class urltocsvconv:
    def __init__(self,url):
        self.url=str(url)

    def ssl(self):
        if("https" in self.url):
            return 0
        else:
            return 1
        
    def isdigit(self):
        if re.search(r'[A-Za-z]', self.url):
            return 0
        else:
            return 1
    
    def length(self):
        return len(self.url)
    
    
    def convert(self):
        
        
        loaded=joblib.load(r"C:\Users\arput\OneDrive\Documents\python\project\phishguard\url_vectorizer.pkl")
        vect=loaded.transform([self.url])


        vector= pd.DataFrame(vect.toarray(), columns=loaded.get_feature_names_out())

        df=pd.DataFrame([[self.ssl(),self.isdigit(),self.length()]],columns=['ssl','urlisdigit','urllength'])

        df1=pd.concat([df,vector],axis=1)

        return df1



        


    
 
        


    
    

        
    