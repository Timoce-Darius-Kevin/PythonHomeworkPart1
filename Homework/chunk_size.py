def split_into_chunks(payload: list, chunk_size: int) -> list:
    '''
    Splits the input list into chunks of a specified size.
    params:
        payload (list): The list to split.
        chunk_size (int): The size of each chunk.
    returns:
        list: A list of chunks.
    '''
    return [payload[i: i+ chunk_size] for i in range(0, len(payload), chunk_size)]