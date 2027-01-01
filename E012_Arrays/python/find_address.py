from array import array
from ctypes import c_longlong

candles = array("q", [37, 5, 12, 8, 21])
start, places = candles.buffer_info()
size = candles.itemsize
print("start:", start, " size:", size)

index = 3
address = start + index * size
print("address:", address)
print("we find:", c_longlong.from_address(address).value)
print("Python says:", candles[index])
