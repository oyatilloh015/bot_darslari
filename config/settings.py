from environs import Env
env = Env()
env.read_env()
token = env.str("TOKEN")
PROVIDER_TOKEN= env.str("PROVIDER_TOKEN")
ADMINS = env.list("ADMINS")