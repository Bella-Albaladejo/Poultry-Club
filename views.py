# -*- encoding: utf-8 -*-
"""
Copyright (c) 2019 - present AppSeed.us
"""

# Flask modules
from flask   import render_template, request, redirect, url_for, flash, json
from jinja2  import TemplateNotFound


# App modules
from app import app, dbConn, cursor
# from app.models import Profiles
import os 

# App main route + generic routing
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/login')
def login():
    return render_template('formValidation.html')

# Make add Product route page
# should allow user to upload information about product and save it in database
# also UPDATES existing product name if it is written 
# @app.route('/addProduct', methods=['GET', 'POST'])
# def add_product():
#     ProductDescription = None

#     if request.method == 'POST':
#         action = request.form.get('action')
#         if action == "/addProduct":
#             # get the user input values from request.form
#             ProductName = request.form.get("product_name")
#             ProductDescription = request.form.get("product_description")
#             UnitPrice = request.form.get("unit_price")
#             Quantity = request.form.get("quantity")
#             Product_Category = request.form.get("product_category")

#             sql = "INSERT INTO Merchandise(ProductName, ProductDescription, UnitPrice, Quantity, ProductCategory) VALUES(%s,%s,%s,%s,%s)"
#             cursor.execute(sql, [ProductName, ProductDescription, UnitPrice, Quantity, Product_Category])
#             dbConn.commit()
#             flash("A new product has been successfully added to the Merchandise inventory!")
#             return render_template('addProduct.html')
#     return render_template('addProduct.html')

# THIS ONE WORKS!!!!!!!!!!
# add product route TESTINGGGG 
@app.route('/addProduct', methods=['GET', 'POST'])
def add_product():
    if request.method == 'POST':
        try:
            # Get user input values from the form
            ProductName = request.form.get("product_name")
            ProductDescription = request.form.get("product_description")
            UnitPrice = request.form.get("unit_price")
            Quantity = request.form.get("quantity")
            Product_Category = request.form.get("product_category")
            
            # Validate input
            if not ProductName or not UnitPrice or not Quantity:
                flash("Product Name, Unit Price, and Quantity are required fields!", "error")
                return redirect(url_for('add_product'))

            # SQL Query to insert into the database
            sql = """INSERT INTO Merchandise 
                     (ProductName, ProductDescription, UnitPrice, Quantity, ProductCategory) 
                     VALUES (%s, %s, %s, %s, %s)"""
            cursor.execute(sql, [ProductName, ProductDescription, UnitPrice, Quantity, Product_Category])
            dbConn.commit()

            flash("A new product has been successfully added to the Merchandise inventory!", "success")
            return redirect(url_for('add_product'))
        
        except Exception as e:
            dbConn.rollback()
            flash(f"An error occurred: {str(e)}", "error")
            return redirect(url_for('add_product'))
        
    return render_template('addProduct.html')

# delete product app route
# search the product based on the name
# delete or modify 
@app.route("/deleteProduct", methods=["GET"])
def delete_product_page():
    # Fetch all orders
    sql_get_products = """
        SELECT *
        FROM Merchandise
    """
    cursor.execute(sql_get_products)
    products = cursor.fetchall()

    return render_template("deleteProduct.html", merchandises = products)

@app.route("/DeleteProductPage", methods=["POST"])
def delete_product():
    try:
        # Get Product Name from the form
        Product_Name = request.form.get("ProductName")
        if not Product_Name:
            flash("Product Name is required.")
            return redirect(url_for("delete_product"))

        # Execute delete query
        sql_delete = "DELETE FROM Merchandise WHERE ProductName = %s"
        cursor.execute(sql_delete, (Product_Name,))
        dbConn.commit()

        return render_template("deleteSuccess.html", Product_Name = Product_Name)
        flash(f"Product: {Product_Name} deleted successfully!")
    except Exception as e:
        dbConn.rollback()
        flash(f"Error deleting product: {str(e)}")

    return redirect(url_for("delete_product"))


# make app route for modifyProduct page
# needs to specify which product is being modified to work using the product name
@app.route('/modifyProduct', methods=['GET'])
def modify_product():
    # initialize page 
    return render_template('modifyProduct.html')

@app.route("/modifyingProductPage", methods = ["POST"])
def updated_product():
    try:
        Product_Name = request.form.get("ProductName")
        if not Product_Name:
            flash("Product Name is required.")
            return redirect(url_for("updated_product"))
        
        # Update product
        ProductName = request.form.get("product_name")
        ProductDescription = request.form.get("product_description")
        UnitPrice = request.form.get("unit_price")
        Quantity = request.form.get("quantity")
        Product_Category = request.form.get("product_category")

        # Update query
        update_query = """
                    UPDATE Merchandise
                    SET ProductDescription = %s, UnitPrice = %s, Quantity = %s, ProductCategory = %s
                    WHERE ProductName = %s
                """
        cursor.execute(update_query, [ProductName, ProductDescription, UnitPrice, Quantity, Product_Category])
        dbConn.commit()

        return render_template("updateSuccess.html", Product_Name = Product_Name)
        flash(f"Product: {Product_Name} deleted successfully!")
    except Exception as e:
        dbConn.rollback()
        flash(f"Error updating product: {str(e)}")

    return redirect(url_for("updated_product"))

# NEXT USE CASE 
# search products page
@app.route('/searchProduct')
def search ():
    # get a list of supplier records 
    sql = "select ProductCategory from Merchandise"
    cursor.execute(sql)
    result = cursor.fetchall()

    return render_template('searchProduct.html', Category = result)

# Search products app route Results
@app.route("/searchResult", methods=["GET"])
def SearchProducts():
    # get the selected supplier id from the get request
    suppid = request.args.get('sid')

    #query the products table
    sql = "select * from Merchandise where ProductCategory=%s"
    print(cursor.mogrify(sql, suppid))
    cursor.execute(sql, suppid)
    result = cursor.fetchall()

    return render_template("MerchTable.html", merchandises = result)


# app route for visualize product
# use JSON to make graph with the DATABASE
@app.route('/visualizeProduct')
def visualization():
    sql =  "select ProductCategory as label, Quantity as value from Merchandise"
    cursor.execute(sql)
    results = cursor.fetchall()
    chartData = json.dumps(results)
    return render_template('visualizeProduct.html', chartData=chartData)


# check for bugs
if __name__ == '__main__':
    app.run(debug=True) 


