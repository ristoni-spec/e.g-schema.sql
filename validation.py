from os import name
import re


def validate_product_data(data, require_all=True):
    """
    Validates product fields from request body dict,
     Args:
      data: product data thatneed to be validated
       require_all:boolean if True then all fields must be present (used for POST)
         Returns:
         (error_message, status_code) on failure, (None, None) on success"""
    
    # validate required fields
    required_fields = ["name", "sku", "price"]
    missing = [f for f in required_fields if data.get(f) in (None, "")]
    if require_all and missing:
        return f"Missing required fields: {', '.join(missing)}", 400

    # Validate name
    name = data.get("name")
    if not isinstance(name, str) or not name.strip():
        return "Field 'name' must be a non-empty string.", 400
    if len(name.strip()) > 100:
        return "Field 'name' must not exceed 100 characters.", 422


        #name = data.get("name")
        #price = data.get("price")
        #stok_quantity = data.get("stock_quantity")

        #if require_all and name is none:
            #return "Field 'name' is required.", 400
        #if name is not none:
            #if not isinstance(name, str) or not name .strip():
                #return "Field 'name' must be a non-empty string.", 400
            #if len (name.strip())>100:
                #return "Field 'name' must not exceed 100 characters.", 422

    sku = data.get("sku")
    if not isinstance(sku, str) or not re.fullmatch(r"^[a-zA-Z0-9_-]+$", sku):
        return "Field 'sku' must be a non-empty alphanumeric string (can include '-' and '_').", 422 

    price = data.get("price")
    if not isinstance(price, (int, float)) or isinstance (price,bool):
        return "Field 'price' must be a number.", 422
    if price < 0:
        return "Field 'price' must be a non-negative number.", 422

    stock_quantity = data.get("stock_quantity",0)

    if "stock_quantity" in data:
        if not isinstance(stock_quantity, int) or isinstance(stock_quantity, bool):
            return "Field 'stock_quantity' must be an integer.", 400
    if stock_quantity < 0:
        return "Field 'stock_quantity' must be a non-negative integer.", 422

        return None, None  # No errors




            
        
                                                    