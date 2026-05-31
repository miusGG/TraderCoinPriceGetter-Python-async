#python3
import httpx # async parsing lib
import asyncio # async
# pip install htttpx
# pip install asyncio

# We will parse geko coin (api.coingecko.com)

class CoinGekoCryptoService:
    def __init__(self, exchange="binance", currency="USDT"):
        self.exchange = exchange
        self.currency = currency

    def __del__(self):
        pass

    async def get_price_geko(self,coin_id:str, vs_currency=None, timeout_input=10.0, symbol=True):
        """
        PLEASE DO IN YOUR INPUT IN coin_id LOWER IF YOU WANNA BETTER WORK WITH OUTPUT(return)
        :param coin_id: name/symbol of your coin
        :param vs_currency: if wanna change your currency in self of class
        :param timeout_input: timeout for waiting answer
        :param symbol: True - if coin_id == symbol (btc)| False - if coin_id == name/id (Bitcoin/bitcoin) 
        :return: {'coin_id': {'currency': price}}
        """

        if vs_currency is None:
            if self.currency == "USDT":
                vs_currency = "usd"
            else: vs_currency = self.currency.lower()
        async with httpx.AsyncClient(timeout=timeout_input) as client:  # Укажи таймаут
            try:
                headers = {
                    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/100.0.4896.60 Safari/537.36'}

                if symbol:
                    response = await client.get(
                        f"https://api.coingecko.com/api/v3/simple/price?symbols={coin_id}&vs_currencies={vs_currency}",
                        headers=headers
                    )
                if not symbol:
                    response = await client.get(
                        f"https://api.coingecko.com/api/v3/simple/price?ids={coin_id}&vs_currencies={vs_currency}",
                        headers=headers
                    )
                response.raise_for_status()
                data = response.json()
                return data

            except httpx.HTTPStatusError as e:
                print(f"Ошибка HTTP запроса: {e.response.status_code} - {e.response.text}")
            except httpx.RequestError as e:
                print(f"Ошибка запроса: {e}")
            except Exception as e:
                print(f"Неизвестная ошибка, скорее всего вы ввели неверное название, например 'BTC' замените на 'bitcoin', проверьте введенное название: {e}")
        return None


async def main():
    cr = CoinGekoCryptoService()
    # ids must be lower for good class work!
    btc_name = await cr.get_price_geko("Bitcoin", symbol=False)
    btc_symbol = await cr.get_price_geko("BTC", symbol=True)
    print(btc_name)
    print(btc_symbol)


if __name__ == "__main__":
    asyncio.run(main()) # tester
