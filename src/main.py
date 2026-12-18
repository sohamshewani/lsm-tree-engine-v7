if __name__ == '__main__':
    import lsm_tree
    import wal
    import bloom_filter
    import log

    print('LSMTree Engine Running...')
    lsm_tree_instance = lsm_tree.LSMTree()
    lsm_tree_instance.put('key1', 'value1')
    lsm_tree_instance.put('key2', 'value2')
    lsm_tree_instance.put('key3', 'value3')
    lsm_tree_instance.put_batch([('key4', 'value4'), ('key5', 'value5')])
    print(lsm_tree_instance.get('key1'))
    print(lsm_tree_instance.get('key2'))
    print(lsm_tree_instance.get('key3'))
    print(lsm_tree_instance.get('key4'))
    print(lsm_tree_instance.get('key5'))
    lsm_tree_instance.delete('key1')
    lsm_tree_instance.delete_batch(['key2', 'key3'])
    print(lsm_tree_instance.get('key1'))
    print(lsm_tree_instance.get('key2'))
    print(lsm_tree_instance.get('key3'))
    print(lsm_tree_instance.get('key4'))
    print(lsm_tree_instance.get('key5'))