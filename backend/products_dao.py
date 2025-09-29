from sql_connection import get_sql_connection

def get_all_products(connection):


    query = ("SELECT products.product_id , products.product_name , products.uom_id , products.price_per_unit , uom.uom_name FROM products inner join uom on products.uom_id = uom.uom_id; ")

    cursor = connection.cursor()
    cursor.execute(query)

    response = []

    for (product_id , product_name ,uom_id , price_per_unit , uom_name ) in cursor:
        response.append(
            {
                'product_id' : product_id,
                'product_name' : product_name,
                'uom_id' : uom_id,
                'price_per_unit' : price_per_unit,
                'uom_name' : uom_name
            }
        )

    return response




def insert_new_products(connection , products):

    cursor  = connection.cursor()

    add_new_product_query = ("INSERT INTO products (product_name, uom_id, price_per_unit) VALUES (%s , %s , %s)")
    data  = (products['product_name']  , products['uom_id'] , products['price_per_unit'] )

    cursor.execute(add_new_product_query , data)
    connection.commit()

    return cursor.lastrowid




def delete_product(connection , product_id):
    cursor  = connection.cursor()

    delete_query = ("DELETE FROM products where product_id =" +str(product_id))

    cursor.execute(delete_query)

    connection.commit()

    return " deleted the column sucesssfuly"






if __name__  == '__main__':
    connection = get_sql_connection()

    print(get_all_products(connection))

    products = {
        'product_name' : 'appalam',
        'uom_id' : '1',
        'price_per_unit' : '2'
    }
    print(insert_new_products(connection , products ))


    print(delete_product(connection , 4))
    

