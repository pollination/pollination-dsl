from pollination_dsl.alias import InputAlias
from pollination_dsl.dag.inputs import IntegerInput
from queenbee.io.common import ItemType


def test_local_default():
    inp = IntegerInput(
        default=10,
        default_local=20
    )
    inp_qb = inp.to_queenbee('test_input')
    assert inp_qb.default == 10
    assert inp_qb.annotations['__default_local__'] == 20


def test_input_alias_defaults():
    list_alias = InputAlias.list(
        name='measures',
        items_type=ItemType.Generic,
        default=[],
        optional=True,
        platform=['grasshopper'],
    )
    assert list_alias.default == []
    assert list_alias.to_queenbee().default == []

    dict_alias = InputAlias.dict(
        name='metadata',
        default={'a': 1},
        platform=['grasshopper'],
    )
    assert dict_alias.default == {'a': 1}
    assert dict_alias.to_queenbee().default == {'a': 1}

    str_alias = InputAlias.str(
        name='label',
        default=42,
        platform=['grasshopper'],
    )
    assert str_alias.default == '42'
    assert str_alias.to_queenbee().default == '42'

    int_alias = InputAlias.int(name='count', default=5, platform=['grasshopper'])
    assert int_alias.default == 5
    assert int_alias.to_queenbee().default == 5

    float_alias = InputAlias.float(name='ratio', default=0.5, platform=['grasshopper'])
    assert float_alias.default == 0.5
    assert float_alias.to_queenbee().default == 0.5

    bool_alias = InputAlias.bool(name='flag', default=True, platform=['grasshopper'])
    assert bool_alias.default is True
    assert bool_alias.to_queenbee().default is True
