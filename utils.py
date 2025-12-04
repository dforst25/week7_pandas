import pandas as pd


# level 0

def load_json_data(json_path: str) -> pd.DataFrame:
    return pd.read_json(json_path)


# level 1
def clean_price(df: pd.DataFrame, column: str, symbol_char: bool = False):
    if not symbol_char:
        df[column] = df[column].apply(lambda x: float(x))
    else:
        df[column] = df[column].apply(lambda x: float(x[:-1]))
    return df


def clean_date(df: pd.DataFrame, column: str):
    df[column] = pd.to_datetime(df[column])
    return df


# level 2
def clean_html(df: pd.DataFrame, column: str, tag: str, regex: bool, white_space: bool):
    space = ' ' if white_space else ''
    df[column] = df[column].str.replace(tag, space, regex=regex)
    return df


# level 3
def clean_coupon(df: pd.DataFrame, column: str, message: str) -> pd.DataFrame:
    df[column] = df[column].replace('', message)
    return df


# level 4
def add_column_month(df: pd.DataFrame, date_column: str, month_column_name: str) -> pd.DataFrame:
    df[month_column_name] = df[date_column].dt.month
    return df


# level 5
def add_column_high_value(df: pd.DataFrame, total_column: str, new_column_name) -> pd.DataFrame:
    df[new_column_name] = df[total_column] > df[total_column].mean()
    return df


def get_sorted_by_column(df: pd.DataFrame, column: str, asc=True) -> pd.DataFrame:
    return df.sort_values(column, ascending=asc)


# level 6
def add_mean_rating_per_country(df: pd.DataFrame, country_column: str, rating_column: str):
    avg_country_rating = df.groupby(country_column)[rating_column].mean()
    df = df.merge(avg_country_rating, how='inner', on='country')
    df = df.rename(columns={'rating_x': 'rating', 'rating_y': 'avg_country_rating'})
    return df


# level 7
def filter_by_query(df: pd.DataFrame, query: str) -> pd.DataFrame:
    return df.query(query)


# level 8
def add_delivery_status_column(df: pd.DataFrame, trash_hold=7) -> pd.DataFrame:
    df = df.assign(delivery_status=lambda x: x['shipping_days'] > trash_hold)
    df['delivery_status'] = df['delivery_status'].apply(lambda x: 'delayed' if x else 'on time')
    return df


# level 9
def create_csv(df: pd.DataFrame, path: str) -> None:
    df.to_csv(path, index=False)
