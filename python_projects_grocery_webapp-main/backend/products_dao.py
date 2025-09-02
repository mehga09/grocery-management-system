from sql_connection import get_sql_connection

def get_all_products(connection):
    cursor = connection.cursor()
    query = "SELECT id, Product, Price, Quantity, Total FROM grocery_stores"
    cursor.execute(query)
    response = []
    for (id, product, price, quantity, total) in cursor:
        response.append({
            'product_id': id,
            'name': product,
            'price_per_unit': price,
            'quantity': quantity,
            'total': total
        })
    return response


def insert_new_product(connection, product):
    cursor = connection.cursor()
    query = ("INSERT INTO grocery_stores "
             "(Product, Price, Quantity) "
             "VALUES (%s, %s, %s)")
    data = (product['product_name'], product['price_per_unit'], product['quantity'])

    cursor.execute(query, data)
    connection.commit()

    return cursor.lastrowid


def delete_product(connection, product_id):
    cursor = connection.cursor()
    query = "DELETE FROM grocery_stores WHERE id = %s"
    cursor.execute(query, (product_id,))
    connection.commit()

    return cursor.lastrowid


if __name__ == '__main__':
    connection = get_sql_connection()
    # Example test
    print(insert_new_product(connection, {
        'product_name': 'Potatoes',
        'price_per_unit': 10,
        'quantity': 5
    }))
