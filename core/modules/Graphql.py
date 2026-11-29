"""
Module that responsible for graphql integration with mobile app
"""

import graphene


class Book_data(graphene.ObjectType):
    book_name = graphene.String(name=graphene.String(default_value="1984"))


class Query(graphene.ObjectType):
    user = graphene.Field(Book_data)

    def resolve_book_data(self, info, name):
        return f'{name}'
