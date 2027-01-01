#!/usr/bin/env python3
"""Update the topics of a school document."""


def update_topics(mongo_collection, name, topics):
    """Set the topics of every school that has the given name."""
    mongo_collection.update_many({"name": name}, {"$set": {"topics": topics}})
