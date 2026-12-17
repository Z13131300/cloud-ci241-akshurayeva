def total_price(price, quantity, discount=0):
  if price < 0 or quantity <0:
    raise ValueError("Negative values are not allowed")
  if not 0 <= discount <= 100:
    raise ValueError("Discount must be 0...100")
  amount = price * quantity
  return round(amount * (1-discount / 100), 2)

if __name__ == " __main__":
  print(total_price(100, 3, 10))
