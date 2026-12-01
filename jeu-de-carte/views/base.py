"""Base view."""


class Views:
    """Define a facade for active and passive views."""

    def __init__(self, active_view, views):
        self.active_view = active_view
        self.views = views

    def prompt_for_player(self):
        return self.active_view.prompt_for_player()

    def show_player_hand(self, name, hand):
        for view in self.views:
            view.show_player_hand(name, hand)

    def prompt_for_flip_cards(self):
        return self.active_view.prompt_for_flip_cards()

    def show_winner(self, name):
        for view in self.views:
            view.show_winner(name)

    def prompt_for_new_game(self):
        return self.active_view.prompt_for_new_game()
