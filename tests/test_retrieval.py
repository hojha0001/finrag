import pytest

def test_fusion_merges_lists():
    from retrieval.fusion import reciprocal_rank_fusion
    list1 = [{"content": "Apple revenue", "metadata": {}}, {"content": "Microsoft cloud", "metadata": {}}]
    list2 = [{"content": "Microsoft cloud", "metadata": {}}, {"content": "Google ads", "metadata": {}}]
    result = reciprocal_rank_fusion([list1, list2])
    assert len(result) >= 2
    # "Microsoft cloud" appears in both, should rank highest
    assert result[0]["content"] == "Microsoft cloud"
