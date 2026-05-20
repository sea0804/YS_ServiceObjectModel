from config.stages import get_stage

STAGE = get_stage()

class Endpoints:

    create_user = f"{STAGE}/users"
    users_list = f"{STAGE}/users"