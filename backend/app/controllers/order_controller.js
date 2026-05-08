const OrderService = require('../services/order_service');

class OrderController {
  async create(req, res) {
    const idempotencyKey = req.headers['x-idempotency-key'];
    
    if (!idempotencyKey) {
      return res.status(400).json({ error: 'Idempotency key is required' });
    }

    try {
      const result = await OrderService.createOrder({
        ...req.body,
        idempotencyKey
      });
      
      res.status(201).json(result);
    } catch (error) {
      const statusCode = error.message.includes('stock') ? 409 : 400;
      res.status(statusCode).json({ error: error.message });
    }
  }
}

module.exports = new OrderController();
