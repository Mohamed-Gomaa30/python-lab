from unit_of_work import SqlUnitOfWork, UnitOfWork
from functools import lru_cache 

@lru_cache
def get_uow() -> UnitOfWork: 
    return SqlUnitOfWork()