import pandas as pd

class AnimeDataLoader:
    def __init__(self,original_csv:str,processed_csv:str):
        self.orginal_csv = original_csv
        self.processed_csv = processed_csv

    def load_and_process(self):
        df=pd.read_csv(self.orginal_csv,encoding='utf-8' , on_bad_lines='skip').dropna() 
        required_cols = {'Name','Genres','sypnopsis'}
        missing = required_cols - set(df.columns)

        if missing:
            raise ValueError("missing column in csv file")
        
        df['combined_info'] = (
            "Title" + df["Name"] + ".. Overview: " +df["sypnopsis"] + "Genres : " + df["Genres"]
        )

        df[['combined_info']].to_csv(self.processed_csv , index = False , encoding = 'utf-8')

        return self.processed_csv
    
#1.load the dataset and preprocess it 
#2.choose required coloumns
#3.combine it as one column
#4.save that file as new dataset

    #it should return the processd dataset file 