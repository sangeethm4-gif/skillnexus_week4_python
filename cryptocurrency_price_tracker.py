import requests

coin=input('Enter cryptocurrency name(bitcoin,ethereum): ')

url='https://api.coingecko.com/api/v3/simple/price'

params={
    'ids':coin.lower(),
    'vs_currencies':'inr'
}

response=requests.get(url,params=params)

if response.status_code==200:
    data=response.json()

    if coin.lower() in data:
        price=data[coin.lower()]['inr']
        print('\n----------CRYPTOCURRENCY PRICE -------------')
        print('Coin: ',coin.title())
        print('Price: ₹', price)
    else:
        print('Crryptocurrency not found')

else:
    print('Unable to fetch data')
