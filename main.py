import utils


def main():
    # level 0
    json_path = "orders_simple.json"
    df = utils.load_json_data(json_path)
    # level 1
    df = utils.clean_price(df, 'total_amount', symbol_char=True)
    df = utils.clean_date(df, 'order_date')
    # level 2
    df = utils.clean_html(df, 'items_html', "<b>|</b>", regex=True, white_space=False)
    df = utils.clean_html(df, 'items_html', "<br>", regex=False, white_space=True)
    # level 3
    df = utils.clean_coupon(df, 'coupon_used', message='no_coupon')
    # level 4
    df = utils.add_column_month(df, 'order_date', 'order_month')
    # level 5
    df = utils.add_column_high_value(df, 'total_amount', 'high_value_order')
    df = utils.get_sorted_by_column(df, 'total_amount', asc=False)
    # level 6
    df = utils.add_mean_rating_per_country(df, 'country', 'rating')
    # level 7
    df = utils.filter_by_query(df, 'rating > 4.5 and total_amount > 1000')
    # level 8
    df = utils.add_delivery_status_column(df)
    # level 9
    utils.create_csv(df, 'clean_orders_313344376.csv')


if __name__ == "__main__":
    main()
