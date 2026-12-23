import copy
import pickle

import pytest

from wxflow import AttrDict

TEST_VAL = [1, 2, 3]
TEST_DICT = {'a': {'b': {'c': TEST_VAL}}}


def test_set_one_level_item():
    some_dict = {'a': TEST_VAL}
    prop = AttrDict()
    prop['a'] = TEST_VAL
    assert prop == some_dict


def test_missing():
    prop = AttrDict(TEST_DICT)
    with pytest.raises(KeyError):
        prop['b']


@pytest.mark.parametrize('duplicate', [
    copy.copy,
    AttrDict.copy,
    copy.deepcopy,
    lambda prop: pickle.loads(pickle.dumps(prop)),
], ids=['copy.copy', 'AttrDict.copy', 'deepcopy', 'pickle'])
@pytest.mark.parametrize('frozen', [False, True])
def test_missing_after_duplication(duplicate, frozen):
    """
    A missing key must be reported by name, also for copies that
    were created without calling AttrDict.__init__
    """
    prop = AttrDict(TEST_DICT)
    prop.freeze(frozen)
    other = duplicate(prop)
    assert other == TEST_DICT
    with pytest.raises(KeyError, match='missing_key'):
        other['missing_key']
    with pytest.raises(KeyError, match='missing_key'):
        other.missing_key
