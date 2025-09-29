from flask import Flask , request , jsonify
import json
import products_dao
import uom_dao
import order_dao
from sql_connection import get_sql_connection

app = Flask(__name__)

connection  = get_sql_connection()


@app.route('/getUOM', methods=['GET'])
def get_uom():
    response = uom_dao.get_uoms(connection)
    response = jsonify(response)
    response.headers.add('Access-Control-Allow-Origin', '*')
    return response


#get all the product
@app.route('/getProducts' , methods = ['GET'])
def get_products():
    response  = products_dao.get_all_products(connection)
    response_json = jsonify(response)
    response_json.headers.add("Access-Control-Allow-Origin", '*')
    return response_json

#insert an new product
@app.route('/insertProduct' , methods = ['PUT'])
def insert_product():
    request_payload  = json.loads(request.form['data'])
    product_id  = products_dao.insert_new_products(connection , request_payload)

    response = jsonify({
        'product_id' : product_id
    })

    response.headers.add("Access-COntrol-Allow-Origin" , '*' )
    return response


#get all the orders
@app.route('/getAllOrders' , methods = ['GET'])
def get_orders():
    response  = order_dao.get_all_orders(connection)
    response_json  = jsonify(response)
    response_json.headers.add("Access-Control-Allow-Origin", '*')
    return response_json


#insert an new order
@app.route('/InsertOrder' , methods  = ['POST'])
def insert_new_order():
    request_payload = json.loads(request.form['data'])
    order_id  = order_dao.insert_order(connection , request_payload)
    response  = jsonify({
        'order_id' : order_id
    }
    )
    response.headers.add('Access-Control-Allow-Origin', '*')
    return response


@app.route('/deleteProduct', methods=['POST'])
def delete_product():
    return_id = products_dao.delete_product(connection, request.form['product_id'])
    response = jsonify({
        'product_id': return_id
    })
    response.headers.add('Access-Control-Allow-Origin', '*')
    return response

if __name__ == "__main__":
    print("Starting Python Flask Server For Grocery Store Management System")
    app.run(port=5000)


