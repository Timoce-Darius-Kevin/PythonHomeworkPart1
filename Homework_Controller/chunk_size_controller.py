from ..Homework.chunk_size import split_into_chunks

def chunk_size_controller() -> None:
    payload = [1, 7, 2, 3, 4, 5, 7]
    chunk_size = 3
    print(split_into_chunks(payload, chunk_size))