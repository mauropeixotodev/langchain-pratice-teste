# Importar os models aqui registra cada tabela no Base.metadata.
# Uma classe só é registrada quando o Python executa o arquivo dela. Sem estes
# imports, o Alembic não enxerga as tabelas e o ForeignKey("users.id") pode
# falhar por não encontrar a tabela "users".
# Ao criar um model novo, adicione o import dele aqui.
from .conversations import Conversation
from .messages import Message
from .responses import Response
from .tool_executions import ToolExecution
from .users import User

# Nomes públicos do pacote; também evita o aviso de import não usado.
__all__ = ["Conversation", "Message", "Response", "ToolExecution", "User"]
