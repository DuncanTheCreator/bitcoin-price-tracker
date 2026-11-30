import urllib.request
import json

print("=== KUMESHEN'S LIVE BITCOIN PRICE TRACKER ===")
print("Fetching live price...\n")

try:
    # Get price from CoinGecko free API
    url = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd,zar"
    with urllib.request.urlopen(url) as response:
        data = json.loads(response.read())

    usd = data['bitcoin']['usd']
    zar = data['bitcoin']['zar']

    print(f"BITCOIN RIGHT NOW:")
    print(f"1 BTC = ${usd:,.2f} USD")
    print(f"1 BTC = R{zar:,.2f} ZAR")

    # Show what your holdings are worth
    btc = float(input("\nHow much BTC do you hold? Example 0.05: "))
    print(f"\nYour {btc} BTC is worth:")
    print(f"${btc * usd:,.2f} USD")
    print(f"R{btc * zar:,.2f} ZAR")

    if btc * zar >= 100000:
        print("\nYou are a 6-FIGURE holder in Rand!")
    elif btc * zar >= 10000:
        print("\nYou are a 5-FIGURE holder in Rand - keep stacking!")

except Exception as e:
    print("Could not fetch live price. Check your internet.")
    print(f"Error: {e}")