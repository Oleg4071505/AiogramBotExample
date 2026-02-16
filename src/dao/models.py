from src.dao.base import BaseDAO
from src.dao.database.models import User


class UserDAO(BaseDAO[User]):
    model = User