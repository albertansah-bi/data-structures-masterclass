for guests in [3, 6, 12]:
    candles = 0
    for guest in range(guests):
        for candle in range(3):
            candles = candles + 1
    print(guests, "guests:", candles, "candles")
