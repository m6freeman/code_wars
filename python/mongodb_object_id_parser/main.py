from datetime import datetime
import re


class Mongo(object):

    @classmethod
    def is_valid(cls, object_id):
        return isinstance(object_id, str) and \
            bool(re.match(r'^[0-9a-f]{24}', object_id))

    @classmethod
    def get_timestamp(cls, object_id):
        return cls.is_valid(object_id) and \
            datetime.fromtimestamp(int(object_id[:8], 16))


if __name__ == "__main__":
    object_id = "52fefe6cb0091856db00030e"
    print('\nIs Valid: ')
    print(Mongo.is_valid(object_id))
    print('\nTimestamp: ')
    print(Mongo.get_timestamp(object_id))
