from flask import Flask, request

app, orders = Flask(__name__), []

@app.post('/addOrders')
def add():
    return orders.insert(0, request.json) or {'status': 'added'}

@app.get('/showOrders')
def show():
    return orders
if __name__ == '__main__':
    app.run()
