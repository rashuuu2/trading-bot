import logging

logger = logging.getLogger(__name__)

def place_order(client, symbol, side, order_type, quantity, price=None):
    try:
        logger.info(f"Request: symbol={symbol}, side={side}, type={order_type}, qty={quantity}, price={price}")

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

       
        logger.info(f"Order Success: {order}")
        return order

    except Exception as e:
        logger.error(
            f"Order Failed: symbol={symbol}, side={side}, type={order_type}, qty={quantity}, price={price}, error={str(e)}"
        )
        raise