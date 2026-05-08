const db = require('../db');
const { acquireLock, releaseLock } = require('../utils/redis_lock');

class OrderService {
  async createOrder(orderData) {
    const { items, userId, idempotencyKey } = orderData;
    const lockKey = `lock:order:${idempotencyKey}`;

    const locked = await acquireLock(lockKey, 10000);
    if (!locked) {
      throw new Error('Order is currently being processed');
    }

    try {
      const existingOrder = await db('orders')
        .where({ idempotency_key: idempotencyKey })
        .first();

      if (existingOrder) {
        return { id: existingOrder.id, status: existingOrder.status, duplicate: true };
      }

      const productIds = items.map(i => i.productId);
      const products = await db('products')
        .whereIn('id', productIds)
        .forUpdate();

      const productMap = new Map(products.map(p => [p.id, p]));
      let totalAmount = 0;

      for (const item of items) {
        const product = productMap.get(item.productId);
        if (!product || product.stock < item.quantity) {
          throw new Error(`Insufficient stock for product ${item.productId}`);
        }
        totalAmount += product.price * item.quantity;
      }

      const result = await db.transaction(async (trx) => {
        const [order] = await trx('orders')
          .insert({
            user_id: userId,
            idempotency_key: idempotencyKey,
            total_amount: totalAmount,
            status: 'pending',
            created_at: new Date()
          })
          .returning(['id', 'status']);

        const orderItems = items.map(item => ({
          order_id: order.id,
          product_id: item.productId,
          quantity: item.quantity,
          price: productMap.get(item.productId).price
        }));

        await trx('order_items').insert(orderItems);

        await Promise.all(items.map(item => 
          trx('products')
            .where({ id: item.productId })
            .decrement('stock', item.quantity)
        ));

        return order;
      });

      return result;
    } finally {
      await releaseLock(lockKey);
    }
  }
}

module.exports = new OrderService();
