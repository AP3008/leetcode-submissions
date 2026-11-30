class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n 
        self.discount = discount
        self.billCounter = 0 
        self.items = { id : price for id, price in zip(products, prices) } 

    def getBill(self, product: list[int], amount: list[int]) -> float:
        # we increment bill counter first because that is the iteration we are on.
        self.billCounter += 1
        priceOff = 0
        total = 0
        if self.billCounter == self.n:
            self.billCounter = 0 
            priceOff = self.discount 
        for p, a in zip(product, amount):
            total += self.items[p] * a
        return total * ((100-priceOff)/100)



# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)