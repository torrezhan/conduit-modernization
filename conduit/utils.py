# -*- coding: utf-8 -*-
"""Helper utilities and decorators."""
from conduit.user.models import User  # noqa


def jwt_identity(_jwt_header, jwt_data):
    """Load the user from the JWT subject claim."""
    return User.get_by_id(jwt_data['sub'])


def identity_loader(user):
    """JWT subject must be a string (PyJWT >= 2.10)."""
    return str(user.id)
