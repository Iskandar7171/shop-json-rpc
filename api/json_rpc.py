from modernrpc.server import RpcServer
from category.models import Category
from category.serializers import CategorySerializer
server = RpcServer()

@server.register_procedure
def categoriya() -> list:
    category = category.objects.all()
    data = CategorySerializer(category,many = True).data
    return data