# very simple metaprogramming helpers
def jawdat_add_to_dict_method(cls):
    # dynamically add a to_dict method to a class
    def to_dict(self):
        return {k: getattr(self, k) for k in getattr(self, "__annotations__", {}).keys()}
    cls.jawdat_to_dict = to_dict
    return cls

def jawdat_register_mode_registry(registry: dict, mode_name: str, mode_class):
    # add mode class to registry at runtime
    registry[mode_name.lower()] = mode_class
