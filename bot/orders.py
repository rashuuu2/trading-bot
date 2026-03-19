import logging

def place_order(client, symbol, side, order_type, quantity, price=None):
    
    try:
        if order_type == "MARKET":
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity
            )

        elif order_type == "LIMIT":
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                quantity=quantity,
                price=price,
                timeInForce="GTC"
            )

        # ✅ ADD HERE
        print(f"\n🔍 Full Response: {order}")

        logging.info(f"Order Success: {order}")
        return order

    except Exception as e:
        logging.error(f"Order Failed: {str(e)}")
        raise