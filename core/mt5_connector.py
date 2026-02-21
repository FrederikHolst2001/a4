import MetaTrader5 as mt5

class MT5Connector:

    def __init__(self):
        mt5.initialize()

    def open_positions(self):
        positions = mt5.positions_get()
        return positions if positions else []

    def execute(self, decision):

        tick = mt5.symbol_info_tick(decision["symbol"])
        if tick is None:
            print("No tick data")
            return

        order_type = mt5.ORDER_TYPE_BUY if decision["action"] == "BUY" else mt5.ORDER_TYPE_SELL
        price = tick.ask if decision["action"] == "BUY" else tick.bid

        request = {
            "action": mt5.TRADE_ACTION_DEAL,
            "symbol": decision["symbol"],
            "volume": decision["lot"],
            "type": order_type,
            "price": price,
            "deviation": 20,
            "magic": 1000001,
            "comment": "V10_ENTRY",
            "type_time": mt5.ORDER_TIME_GTC,
            "type_filling": mt5.ORDER_FILLING_IOC,
        }

        result = mt5.order_send(request)
        print("Entry:", result)

    def close_position(self, position):

        tick = mt5.symbol_info_tick(position.symbol)
        if tick is None:
            return

        order_type = mt5.ORDER_TYPE_SELL if position.type == 0 else mt5.ORDER_TYPE_BUY
        price = tick.bid if position.type == 0 else tick.ask

        request = {
            "action": mt5.TRADE_ACTION_DEAL,
            "symbol": position.symbol,
            "volume": position.volume,
            "type": order_type,
            "position": position.ticket,
            "price": price,
            "deviation": 20,
            "magic": 1000002,
            "comment": "V10_EXIT",
        }

        result = mt5.order_send(request)
        print("Closed:", result)
