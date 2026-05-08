const Redis = require('ioredis');
const redis = new Redis(process.env.REDIS_URL);

async function acquireLock(key, ttl = 5000) {
  const result = await redis.set(key, 'locked', 'PX', ttl, 'NX');
  return result === 'OK';
}

async function releaseLock(key) {
  await redis.del(key);
}

module.exports = { acquireLock, releaseLock };
