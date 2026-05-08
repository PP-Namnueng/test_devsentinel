const OrderService = require('../services/order_service');

class OrderController {
  async create(req, res) {
    try {
      const orderId = await OrderService.createOrder(req.body);
      res.status(201).json({ id: orderId });
    } catch (error) {
      res.status(400).json({ error: error.message });
    }
  }
}

module.exports = new OrderController();
