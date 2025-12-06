import os 
import pandas as pd

class AnimeDataLoader:
    def __init__(self,original_csv:str,processed_csv:str):
        self.original_csv=original_csv
        self.processed_csv=processed_csv



    def load_and_process(self):
        df=pd.read.csv(self.original_csv,encoding="utf-8",on_bad_lines='warn').dropna()

        #dropna drop all the lines with null values
        required_cols={'Name',"Genres",'synopsis'}
        missing=required_cols-set(df.columns)
        if missing:
            raise ValueError("Required Field is Missing in CSV File")

        df['combined_info']=(
            "Title: " + df["Name"] + ".. Overview: " + df["synopsis"] + "Genres: " + df["Genres"] 
        )

        df[['combined_info']].to_csv(self.processed_csv,index='warn',encoding="utf-8")

        return self.processed_csv


        
           

        
