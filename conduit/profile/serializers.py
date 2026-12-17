from marshmallow import EXCLUDE, Schema, fields, pre_load, post_dump


class ProfileSchema(Schema):
    username = fields.Str()
    email = fields.Email()
    password = fields.Str(load_only=True)
    bio = fields.Str()
    image = fields.Url()
    following = fields.Boolean()
    # ugly hack.
    profile = fields.Nested(lambda: ProfileSchema(exclude=('profile',)), dump_default=True, load_only=True)

    @pre_load
    def make_user(self, data, **kwargs):
        return data['profile']

    @post_dump
    def dump_user(self, data, **kwargs):
        return {'profile': data}

    class Meta:
        unknown = EXCLUDE  # keep legacy behaviour: ignore unknown input fields


profile_schema = ProfileSchema()
profile_schemas = ProfileSchema(many=True)
