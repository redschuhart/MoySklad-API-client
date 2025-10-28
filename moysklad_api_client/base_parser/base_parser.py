from functools import cached_property
from typing import Any

class BaseParser:
    def __init__(self, data: dict):
        self._data = data

    def _get(self, *keys, safe=True)->Any:
        curr = self._data
        for key in keys:
            try:
                curr = curr[key]
            except (KeyError, TypeError):
                if safe:
                    return None
                raise KeyError(f"Response does not contain required field '{key}'")
        return curr

    def safe_get(self, *keys)->Any:
        return self._get(*keys, safe=True)

    def get_required(self, *keys)->Any:
        return self._get(*keys, safe=False)
    

    @cached_property
    def data(self)->dict:
        return self._data
    
    
class BaseEntityParser(BaseParser):
    def __init__(self, data: dict):
        super().__init__(data)
    
    @cached_property
    def meta(self):return self.get_required('meta')
    
    @cached_property
    def type(self):return self.meta.get_required('type')
    
    @cached_property
    def id(self): return self.get_required('id')
    
    @cached_property
    def name(self): return self.get_required('name')

    @cached_property
    def external_code(self): return self.get_required('externalCode')

