from sql_connection import get_sql_connection
def get_all_products(connection):
    cursor=connection.cursor()

    query=("select products.product_id, products.product_name, products.uom_id, products.unit_price, uom.uom_name "
        "from products inner join uom ON products.uom_id = uom.uom_id")

    cursor.execute(query)
    response=[]
    for(product_id,product_name,uom_id,unit_price, uom_name) in cursor:
        response.append(
            {
                'product_id': product_id,
                'product_name': product_name,
                'uom_id': uom_id,
                'unit_price': unit_price,
                'uom_name': uom_name
            }
        )
    
    return response
def insert_new_product(connection, product):
    cursor=connection.cursor()
    query=("INSERT INTO products "
           "(product_name, uom_id,unit_price)"
           "VALUES (%s, %s, %s)")
    data=(product['product_name'],product['uom_id'],product['unit_price'])
    cursor.execute(query, data)
    connection.commit()
    return cursor.lastrowid

def delete_product(connection, product_id):
    cursor=connection.cursor()
    query=("DELETE FROM products where product_id=" + str(product_id))
    cursor.execute(query)
    connection.commit()
    
if __name__ == '__main__':
    connection=get_sql_connection()
    print(delete_product(connection, 6))