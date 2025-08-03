class Singleton:
    __instance = None

    @classmethod
    async def initialize(cls, *args, **kwargs):
        cls.__instance = cls(*args, **kwargs)

    @classmethod
    def instance(cls, *args, **kwargs):
        if cls.__instance is None:
            cls.initialize(*args, **kwargs)

        return cls.__instance
