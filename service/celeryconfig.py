from service.config import CONFIG

broker_url = CONFIG.REDIS_URL
result_backend = CONFIG.REDIS_URL
worker_pool = 'solo'
