# Mock_Pandas_1
Write a solution to report the movies with an odd-numbered ID and a description that is not "boring".

Return the result table ordered by rating in descending order.

The result format is in the following example.

 
------------------------------------------------
import pandas as pd

def not_boring_movies(cinema: pd.DataFrame) -> pd.DataFrame:
    return cinema[(cinema['id'] % 2 == 1) & (cinema['description'] != 'boring')].sort_values('rating', ascending=False)


------------------------------------------------


A single number is a number that appeared only once in the MyNumbers table.

Find the largest single number. If there is no single number, report null.

The result format is in the following example.

------------------------------------------------

import pandas as pd

def biggest_single_number(numbers: pd.DataFrame) -> pd.DataFrame:
    # Filter rows where the number appears only once
    counts = numbers['num'].value_counts()
    singles = counts[counts == 1].index
    # Find max among single occurrence numbers
    max_single = numbers[numbers['num'].isin(singles)]['num'].max()
    # Return as dataframe
    return pd.DataFrame({'num': [max_single]})


------------------------------------------------