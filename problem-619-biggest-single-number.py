import pandas as pd


def biggest_single_number(my_numbers: pd.DataFrame) -> pd.DataFrame:
    number_fre = {}
    for i in range(len(my_numbers)):
        num = my_numbers['num'][i]

        if num in number_fre:
            number_fre[num] += 1
        else:
            number_fre[num] = 0

    heighest_num = -1

    for key, value in number_fre.items():

        if key > heighest_num and value == 0:
            heighest_num = key

    if heighest_num == -1:
        return pd.DataFrame([None], columns=["num"])
    else:
        return pd.DataFrame([heighest_num], columns=["num"])


######## second problem

import pandas as pd

def biggest_single_number(my_numbers: pd.DataFrame) -> pd.DataFrame:

    my_numbers.drop_duplicates(keep=False, inplace=True)
    my_numbers.sort_values(by='num', ascending=False, inplace=True)

    if len(my_numbers) == 0:
        return pd.DataFrame([None], columns=['num'])
    else:
        return pd.DataFrame([my_numbers['num'].values[0]], columns=['num'])

## third solution

import pandas as pd

def biggest_single_number(my_numbers: pd.DataFrame) -> pd.DataFrame:

    df = my_numbers.groupby('num')['num'].count().reset_index(name='count')
    df.sort_values(by=['count', 'num'], inplace=True)
    df = df[(df['count'] == 1)]

    if len(df) == 0:
        return pd.DataFrame([None], columns=['num'])
    else:
        return pd.DataFrame([df.tail(1)['num'].values[0]], columns=['num'])