# -*- coding: utf-8 -*-
"""Test configs."""
import pytest

from conduit.app import create_app
from conduit.settings import DEV_SECRET, DevConfig, ProdConfig


def test_production_config(monkeypatch):
    """Production config."""
    monkeypatch.setattr(ProdConfig, 'SECRET_KEY', 'x' * 40)
    app = create_app(ProdConfig)
    assert app.config['ENV'] == 'prod'
    assert not app.config['DEBUG']


def test_dev_config():
    """Development config."""
    app = create_app(DevConfig)
    assert app.config['ENV'] == 'dev'
    assert app.config['DEBUG']


def test_production_rejects_default_secret(monkeypatch):
    monkeypatch.setattr(ProdConfig, 'SECRET_KEY', DEV_SECRET)
    with pytest.raises(RuntimeError):
        create_app(ProdConfig)


def test_production_rejects_short_secret(monkeypatch):
    monkeypatch.setattr(ProdConfig, 'SECRET_KEY', 'short')
    with pytest.raises(RuntimeError):
        create_app(ProdConfig)
