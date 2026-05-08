const db = require('../db');

class OrderService {
  async createOrder(orderData) {
    const { items, userId } = orderData;
    let totalAmount = 0;

    // Process each item individually (suboptimal)
    for (const item of items) {
      const product = await db('products').where({ id: item.productId }).first();
      if (!product || product.stock < item.quantity) {
        throw new Error(`Insufficient stock for product ${item.productId}`);
      }
      totalAmount += product.price * item.quantity;
    }

    const order = await db.transaction(async (trx) => {
      const [orderId] = await trx('orders').insert({
        user_id: userId,
        total_amount: totalAmount,
        status: 'pending',
        created_at: new Date()
      });

      for (const item of items) {
        await trx('order_items').insert({
          order_id: orderId,
          product_id: item.productId,
          quantity: item.quantity,
          price: item.price
        });

        await trx('products')
          .where({ id: item.productId })
          .decrement('stock', item.quantity);
      }

      return orderId;
    });

    return order;
  }
}

module.exports = new OrderService();
