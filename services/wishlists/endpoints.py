from config.stages import get_stage

STAGE = get_stage()

class Endpoints:

    # get_wishlist_by_uuid = lambda self, uuid: f"{STAGE}/users/{uuid}/wishlist"

    def get_wishlist_by_uuid(self, uuid):
        return f"{STAGE}/users/{uuid}/wishlist"