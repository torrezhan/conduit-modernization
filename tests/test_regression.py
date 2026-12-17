# coding: utf-8
"""Regression tests added during the modernization (see docs/REPORT.md).

They cover behaviour that the legacy suite did not exercise and that is easy to
break silently during a major dependency upgrade (webargs/Flask-JWT-Extended/
SQLAlchemy 2.0 behaviour changes).
"""
import jwt as pyjwt
from flask import url_for


def _login(testapp, user):
    resp = testapp.post_json(url_for('user.login_user'), {'user': {
        'email': user.email, 'password': 'myprecious'}})
    return str(resp.json['user']['token'])


def _auth(token):
    return {'Authorization': 'Token {}'.format(token)}


def _make_article(testapp, token, title, tags=('python',)):
    return testapp.post_json(url_for('articles.make_article'), {'article': {
        'title': title, 'description': 'd', 'body': 'b', 'tagList': list(tags)}},
        headers=_auth(token))


class TestQueryParameters:
    """webargs >= 6 no longer reads the query string by default."""

    def test_filter_articles_by_tag(self, testapp, user):
        token = _login(testapp, user.get())
        _make_article(testapp, token, 'First', tags=('flask',))
        _make_article(testapp, token, 'Second', tags=('django',))

        resp = testapp.get(url_for('articles.get_articles', tag='flask'))

        assert [a['title'] for a in resp.json['articles']] == ['First']

    def test_limit_and_offset(self, testapp, user):
        token = _login(testapp, user.get())
        for i in range(3):
            _make_article(testapp, token, 'Article {}'.format(i))

        resp = testapp.get(url_for('articles.get_articles', limit=1, offset=1))

        assert len(resp.json['articles']) == 1


class TestFavorites:
    def test_user_can_favorite_more_than_one_article(self, testapp, user):
        """Legacy bug: is_favourite() ignored which article was meant."""
        token = _login(testapp, user.get())
        slugs = [_make_article(testapp, token, 'Fav {}'.format(i)).json['article']['slug']
                 for i in range(2)]

        for slug in slugs:
            resp = testapp.post(url_for('articles.favorite_an_article', slug=slug),
                                headers=_auth(token))
            assert resp.json['article']['favorited']
            assert resp.json['article']['favoritesCount'] == 1

    def test_unfavorite_only_affects_target_article(self, testapp, user):
        token = _login(testapp, user.get())
        slugs = [_make_article(testapp, token, 'Fav {}'.format(i)).json['article']['slug']
                 for i in range(2)]
        for slug in slugs:
            testapp.post(url_for('articles.favorite_an_article', slug=slug),
                         headers=_auth(token))

        testapp.delete(url_for('articles.unfavorite_an_article', slug=slugs[0]),
                       headers=_auth(token))

        remaining = testapp.get(url_for('articles.get_article', slug=slugs[1]),
                                headers=_auth(token))
        assert remaining.json['article']['favoritesCount'] == 1


class TestSecurity:
    def test_protected_endpoint_requires_token(self, testapp):
        resp = testapp.get(url_for('user.get_user'), expect_errors=True)
        assert resp.status_code == 401

    def test_garbage_token_is_rejected(self, testapp):
        resp = testapp.get(url_for('user.get_user'), headers=_auth('not-a-jwt'),
                           expect_errors=True)
        assert resp.status_code in (401, 422)

    def test_jwt_subject_is_a_string(self, testapp, user):
        """PyJWT >= 2.10 rejects non-string 'sub' claims."""
        token = _login(testapp, user.get())
        claims = pyjwt.decode(token, options={'verify_signature': False})
        assert isinstance(claims['sub'], str)

    def test_cors_header_for_allowed_origin(self, testapp):
        resp = testapp.get(url_for('articles.get_tags'),
                           headers={'Origin': 'http://localhost:4100'})
        assert resp.headers.get('Access-Control-Allow-Origin') == 'http://localhost:4100'

    def test_cors_header_absent_for_unknown_origin(self, testapp):
        resp = testapp.get(url_for('articles.get_tags'),
                           headers={'Origin': 'http://evil.example'})
        assert 'Access-Control-Allow-Origin' not in resp.headers


class TestMissingObjects:
    def test_delete_missing_article_returns_404_not_500(self, testapp, user):
        token = _login(testapp, user.get())
        resp = testapp.delete(url_for('articles.delete_article', slug='nope'),
                              headers=_auth(token), expect_errors=True)
        assert resp.status_code == 404

    def test_cannot_delete_someone_elses_article(self, testapp, user):
        owner_token = _login(testapp, user.get())
        slug = _make_article(testapp, owner_token, 'Mine').json['article']['slug']
        other_token = _login(testapp, user.get())

        resp = testapp.delete(url_for('articles.delete_article', slug=slug),
                              headers=_auth(other_token), expect_errors=True)

        assert resp.status_code == 404
        assert testapp.get(url_for('articles.get_article', slug=slug)).status_code == 200

    def test_delete_missing_comment_returns_404_not_500(self, testapp, user):
        token = _login(testapp, user.get())
        slug = _make_article(testapp, token, 'Has comments').json['article']['slug']
        resp = testapp.delete(url_for('articles.delete_comment_on_article', slug=slug, cid=999),
                              headers=_auth(token), expect_errors=True)
        assert resp.status_code == 404
