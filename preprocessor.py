import pandas as pd

def preprocess(df, region_df):

    # filter Summer Olympics
    df = df[df['Season'] == 'Summer']

    # remove duplicate columns before merge
    df.drop(columns=['region', 'notes'], inplace=True, errors='ignore')

    # merge
    df = df.merge(region_df, on='NOC', how='left')

    # drop duplicates
    df.drop_duplicates(inplace=True)

    # one-hot encoding
    df = pd.concat([df, pd.get_dummies(df['Medal'])], axis=1)

    return df 
