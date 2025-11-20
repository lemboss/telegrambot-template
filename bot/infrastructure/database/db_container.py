class Container:

    def __init__(self, session,
                 user_service,
                 user_repo,
                 user_model,
                 user_contest_service,
                 user_contest_repo,
                 user_contest_model,
                 rutube_moderation_repo,
                 rutube_moderation_model
                 ) -> None:
        self._session = session
        self._user_service = user_service
        self._user_repo = user_repo
        self._user_model = user_model
        

    @property
    def session(self):
        return self._session
    
    @property
    def user_service(self):
        return self._user_service(
            self._user_repo(
                self._session,
                self._user_model
            )
        )