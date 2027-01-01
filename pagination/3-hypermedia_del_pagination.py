#!/usr/bin/env python3
"""Deletion-resilient hypermedia pagination."""
import csv
from typing import Any, Dict, List


class Server:
    """Server class to paginate a database of popular baby names."""
    DATA_FILE = "Popular_Baby_Names.csv"

    def __init__(self):
        """Initialize the server with empty dataset caches."""
        self.__dataset = None
        self.__indexed_dataset = None

    def dataset(self) -> List[List]:
        """Return the cached dataset, without the header row."""
        if self.__dataset is None:
            with open(self.DATA_FILE) as f:
                reader = csv.reader(f)
                dataset = [row for row in reader]
            self.__dataset = dataset[1:]

        return self.__dataset

    def indexed_dataset(self) -> Dict[int, List]:
        """Return the dataset indexed by sorting position, from 0."""
        if self.__indexed_dataset is None:
            dataset = self.dataset()
            self.__indexed_dataset = {
                i: dataset[i] for i in range(len(dataset))
            }
        return self.__indexed_dataset

    def get_hyper_index(self, index: int = None,
                        page_size: int = 10) -> Dict[str, Any]:
        """Return a page starting at index, skipping any deleted rows."""
        indexed = self.indexed_dataset()
        index = 0 if index is None else index
        assert isinstance(index, int) and 0 <= index <= max(indexed)
        assert isinstance(page_size, int) and page_size > 0

        # One extra key tells us where the next page starts.
        keys = []
        for key in range(index, max(indexed) + 1):
            if key in indexed:
                keys.append(key)
            if len(keys) > page_size:
                break

        data = [indexed[key] for key in keys[:page_size]]
        return {
            "index": index,
            "data": data,
            "page_size": len(data),
            "next_index": keys[page_size] if len(keys) > page_size else None,
        }
