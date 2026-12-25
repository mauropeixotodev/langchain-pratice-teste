class UserNotFoundError(Exception):
    pass


class ConversationNotFoundError(Exception):
    pass


class ParentMessageNotFoundError(Exception):
    pass


class MessageNotFoundError(Exception):
    pass


class EmailAlreadyExistsError(Exception):
    pass


class ConversationCreatingError(Exception):
    pass
