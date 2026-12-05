"""مولّد تلقائياً — مكتبة trie لـ APL.

مكتبة trie للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية trie، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TRIE_FUNCS = {
    "تري_برانتشيس_تشيك_يف_برانتش_يكسيست": "trie.branches.check_if_branch_exist",
    "تري_برانتشيس_جلب_برانتش": "trie.branches.get_branch",
    "تري_برانتشيس_جلب_تري_نوديس": "trie.branches.get_trie_nodes",
    "تري_برانتشيس_جلب_ويتنيس_فور_مفتاح_بريفيكس": "trie.branches.get_witness_for_key_prefix",
    "تري_برانتشيس_يف_برانتش_فاليد": "trie.branches.if_branch_valid",
    "تري_بيناري_بيناري_تري": "trie.binary.BinaryTrie",
    "تري_بيناري_بيناري_تري_احذف": "trie.binary.BinaryTrie.delete",
    "تري_بيناري_بيناري_تري_احذف_سوبتري": "trie.binary.BinaryTrie.delete_subtrie",
    "تري_بيناري_بيناري_تري_جلب": "trie.binary.BinaryTrie.get",
    "تري_بيناري_بيناري_تري_ضبط": "trie.binary.BinaryTrie.set",
    "تري_بيناري_بيناري_تري_يكسيستس": "trie.binary.BinaryTrie.exists",
    "تري_تكرار_نود_مكرر": "trie.iter.NodeIterator",
    "تري_تكرار_نود_مكرر_التالي": "trie.iter.NodeIterator.next",
    "تري_تكرار_نود_مكرر_عناصر": "trie.iter.NodeIterator.items",
    "تري_تكرار_نود_مكرر_قيم": "trie.iter.NodeIterator.values",
    "تري_تكرار_نود_مكرر_مفاتيح": "trie.iter.NodeIterator.keys",
    "تري_تكرار_نود_مكرر_نوديس": "trie.iter.NodeIterator.nodes",
    "تري_تيبينج_جينيريك_مرتب_ضبط": "trie.typing.GenericSortedSet",
    "تري_تيبينج_جينيريك_مرتب_ضبط_احذف": "trie.typing.GenericSortedSet.remove",
    "تري_تيبينج_جينيريك_مرتب_ضبط_انسخ": "trie.typing.GenericSortedSet.copy",
    "تري_تيبينج_جينيريك_مرتب_ضبط_تنصيف": "trie.typing.GenericSortedSet.bisect",
    "تري_تيبينج_جينيريك_مرتب_ضبط_حدّث": "trie.typing.GenericSortedSet.update",
    "تري_تيبينج_نود_نوع": "trie.typing.NodeType",
    "تري_تيبينج_نيبل": "trie.typing.Nibble",
    "تري_تيبينج_نيبليس": "trie.typing.Nibbles",
    "تري_تيبينج_هيكساري_تري_نود": "trie.typing.HexaryTrieNode",
    "تري_سمت_سبارس_ميركل_بروف": "trie.smt.SparseMerkleProof",
    "تري_سمت_سبارس_ميركل_بروف_حدّث": "trie.smt.SparseMerkleProof.update",
    "تري_سمت_سبارس_ميركل_تري": "trie.smt.SparseMerkleTree",
    "تري_سمت_سبارس_ميركل_تري_احذف": "trie.smt.SparseMerkleTree.delete",
    "تري_سمت_سبارس_ميركل_تري_برانتش": "trie.smt.SparseMerkleTree.branch",
    "تري_سمت_سبارس_ميركل_تري_جلب": "trie.smt.SparseMerkleTree.get",
    "تري_سمت_سبارس_ميركل_تري_ضبط": "trie.smt.SparseMerkleTree.set",
    "تري_سمت_سبارس_ميركل_تري_فروم_دب": "trie.smt.SparseMerkleTree.from_db",
    "تري_سمت_سبارس_ميركل_تري_يكسيستس": "trie.smt.SparseMerkleTree.exists",
    "تري_سمت_كالك_روت": "trie.smt.calc_root",
    "تري_فاليداتيون_فاليدات_طول": "trie.validation.validate_length",
    "تري_فاليداتيون_فاليدات_هل_بايتات": "trie.validation.validate_is_bytes",
    "تري_فاليداتيون_فاليدات_هل_بين_نود": "trie.validation.validate_is_bin_node",
    "تري_فاليداتيون_فاليدات_هل_نود": "trie.validation.validate_is_node",
    "تري_فوج_تري_فرونتير_ذاكرة_مؤقتة": "trie.fog.TrieFrontierCache",
    "تري_فوج_تري_فرونتير_ذاكرة_مؤقتة_أضف": "trie.fog.TrieFrontierCache.add",
    "تري_فوج_تري_فرونتير_ذاكرة_مؤقتة_احذف": "trie.fog.TrieFrontierCache.delete",
    "تري_فوج_تري_فرونتير_ذاكرة_مؤقتة_جلب": "trie.fog.TrieFrontierCache.get",
    "تري_فوج_هيكساري_تري_فوج": "trie.fog.HexaryTrieFog",
    "تري_فوج_هيكساري_تري_فوج_ديسيرياليز": "trie.fog.HexaryTrieFog.deserialize",
    "تري_فوج_هيكساري_تري_فوج_سيرياليز": "trie.fog.HexaryTrieFog.serialize",
    "تري_فوج_هيكساري_تري_فوج_مارك_كل_كومبليت": "trie.fog.HexaryTrieFog.mark_all_complete",
    "تري_فوج_هيكساري_تري_فوج_نيريست_ونكنون": "trie.fog.HexaryTrieFog.nearest_unknown",
    "تري_فوج_هيكساري_تري_فوج_نيريست_يمين": "trie.fog.HexaryTrieFog.nearest_right",
    "تري_فوج_هيكساري_تري_فوج_يكسبلور": "trie.fog.HexaryTrieFog.explore",
    "تري_هيكساري_برون_بيندينج": "trie.hexary.prune_pending",
    "تري_هيكساري_توبليفي": "trie.hexary.tuplify",
    "تري_هيكساري_ليستيفي": "trie.hexary.listify",
    "تري_هيكساري_هيكساري_تري": "trie.hexary.HexaryTrie",
    "تري_هيكساري_هيكساري_تري_احذف": "trie.hexary.HexaryTrie.delete",
    "تري_هيكساري_هيكساري_تري_ترافيرس": "trie.hexary.HexaryTrie.traverse",
    "تري_هيكساري_هيكساري_تري_ترافيرس_فروم": "trie.hexary.HexaryTrie.traverse_from",
    "تري_هيكساري_هيكساري_تري_جلب": "trie.hexary.HexaryTrie.get",
    "تري_هيكساري_هيكساري_تري_جلب_بروف": "trie.hexary.HexaryTrie.get_proof",
    "تري_هيكساري_هيكساري_تري_جلب_فروم_بروف": "trie.hexary.HexaryTrie.get_from_proof",
    "تري_هيكساري_هيكساري_تري_جلب_نود": "trie.hexary.HexaryTrie.get_node",
    "تري_هيكساري_هيكساري_تري_ريجينيرات_ريف_عدد": "trie.hexary.HexaryTrie.regenerate_ref_count",
    "تري_هيكساري_هيكساري_تري_سكواش_تشانجيس": "trie.hexary.HexaryTrie.squash_changes",
    "تري_هيكساري_هيكساري_تري_ضبط": "trie.hexary.HexaryTrie.set",
    "تري_هيكساري_هيكساري_تري_عند_روت": "trie.hexary.HexaryTrie.at_root",
    "تري_هيكساري_هيكساري_تري_يكسيستس": "trie.hexary.HexaryTrie.exists",
    "تري_وتيلس_بيناريس_ديكود_إلى_بين_كيباث": "trie.utils.binaries.decode_to_bin_keypath",
    "تري_وتيلس_بيناريس_ديكود_فروم_بين": "trie.utils.binaries.decode_from_bin",
    "تري_وتيلس_بيناريس_ينكود_إلى_بين": "trie.utils.binaries.encode_to_bin",
    "تري_وتيلس_بيناريس_ينكود_فروم_بين_كيباث": "trie.utils.binaries.encode_from_bin_keypath",
    "تري_وتيلس_دب_سكراتش_DB": "trie.utils.db.ScratchDB",
    "تري_وتيلس_دب_سكراتش_DB_انسخ": "trie.utils.db.ScratchDB.copy",
    "تري_وتيلس_دب_سكراتش_DB_باتش_كوميت": "trie.utils.db.ScratchDB.batch_commit",
    "تري_وتيلس_نوديس_استهلك_كومون_بريفيكس": "trie.utils.nodes.consume_common_prefix",
    "تري_وتيلس_نوديس_انوتات_نود": "trie.utils.nodes.annotate_node",
    "تري_وتيلس_نوديس_بارس_نود": "trie.utils.nodes.parse_node",
    "تري_وتيلس_نوديس_جلب_كومون_بريفيكس_طول": "trie.utils.nodes.get_common_prefix_length",
    "تري_وتيلس_نوديس_جلب_نود_نوع": "trie.utils.nodes.get_node_type",
    "تري_وتيلس_نوديس_ديكود_نود": "trie.utils.nodes.decode_node",
    "تري_وتيلس_نوديس_كومبوت_ليف_مفتاح": "trie.utils.nodes.compute_leaf_key",
    "تري_وتيلس_نوديس_كومبوت_يكستينسيون_مفتاح": "trie.utils.nodes.compute_extension_key",
    "تري_وتيلس_نوديس_مفتاح_ستارتس_ويث": "trie.utils.nodes.key_starts_with",
    "تري_وتيلس_نوديس_هل_برانتش_نود": "trie.utils.nodes.is_branch_node",
    "تري_وتيلس_نوديس_هل_بلانك_نود": "trie.utils.nodes.is_blank_node",
    "تري_وتيلس_نوديس_هل_ليف_نود": "trie.utils.nodes.is_leaf_node",
    "تري_وتيلس_نوديس_هل_يكستينسيون_نود": "trie.utils.nodes.is_extension_node",
    "تري_وتيلس_نوديس_يكستراكت_مفتاح": "trie.utils.nodes.extract_key",
    "تري_وتيلس_نوديس_ينكود_برانتش_نود": "trie.utils.nodes.encode_branch_node",
    "تري_وتيلس_نوديس_ينكود_كف_نود": "trie.utils.nodes.encode_kv_node",
    "تري_وتيلس_نوديس_ينكود_ليف_نود": "trie.utils.nodes.encode_leaf_node",
    "تري_وتيلس_نيبليس_أضف_نيبليس_تيرميناتور": "trie.utils.nibbles.add_nibbles_terminator",
    "تري_وتيلس_نيبليس_احذف_نيبليس_تيرميناتور": "trie.utils.nibbles.remove_nibbles_terminator",
    "تري_وتيلس_نيبليس_بايتات_إلى_نيبليس": "trie.utils.nibbles.bytes_to_nibbles",
    "تري_وتيلس_نيبليس_ديكود_نيبليس": "trie.utils.nibbles.decode_nibbles",
    "تري_وتيلس_نيبليس_نيبليس_إلى_بايتات": "trie.utils.nibbles.nibbles_to_bytes",
    "تري_وتيلس_نيبليس_هل_نيبليس_تيرميناتيد": "trie.utils.nibbles.is_nibbles_terminated",
    "تري_وتيلس_نيبليس_ينكود_نيبليس": "trie.utils.nibbles.encode_nibbles",
    "تري_يكسيبتيونس_باد_تري_بروف": "trie.exceptions.BadTrieProof",
    "تري_يكسيبتيونس_بيرفيكت_فيسيبيليتي": "trie.exceptions.PerfectVisibility",
    "تري_يكسيبتيونس_ترافيرسيد_بارتيال_مسار": "trie.exceptions.TraversedPartialPath",
    "تري_يكسيبتيونس_تزامن_ريكويست_الريدي_بروسيسيد": "trie.exceptions.SyncRequestAlreadyProcessed",
    "تري_يكسيبتيونس_فاليداتيون_خطأ": "trie.exceptions.ValidationError",
    "تري_يكسيبتيونس_فول_ديريكتيونال_فيسيبيليتي": "trie.exceptions.FullDirectionalVisibility",
    "تري_يكسيبتيونس_ميسينج_ترافيرسال_نود": "trie.exceptions.MissingTraversalNode",
    "تري_يكسيبتيونس_ميسينج_تري_نود": "trie.exceptions.MissingTrieNode",
    "تري_يكسيبتيونس_نود_وفيريد_خطأ": "trie.exceptions.NodeOverrideError",
    "تري_يكسيبتيونس_ينفاليد_مفتاح_خطأ": "trie.exceptions.InvalidKeyError",
    "تري_يكسيبتيونس_ينفاليد_نود": "trie.exceptions.InvalidNode",
    "تري_يكسيبتيونس_ينفاليد_نيبليس": "trie.exceptions.InvalidNibbles",
}

TRIE_CONSTS = {
    "تري_برانتشيس_BLANK_HASH": "trie.branches.BLANK_HASH",
    "تري_برانتشيس_BYTE_0": "trie.branches.BYTE_0",
    "تري_برانتشيس_KV_TYPE": "trie.branches.KV_TYPE",
    "تري_برانتشيس_LEAF_TYPE": "trie.branches.LEAF_TYPE",
    "تري_برانتشيس_برانتش_TYPE": "trie.branches.BRANCH_TYPE",
    "تري_بيناري_BLANK_HASH": "trie.binary.BLANK_HASH",
    "تري_بيناري_BYTE_0": "trie.binary.BYTE_0",
    "تري_بيناري_BYTE_1": "trie.binary.BYTE_1",
    "تري_بيناري_KV_TYPE": "trie.binary.KV_TYPE",
    "تري_بيناري_LEAF_TYPE": "trie.binary.LEAF_TYPE",
    "تري_بيناري_برانتش_TYPE": "trie.binary.BRANCH_TYPE",
    "تري_تيبينج_NODE_TYPE_BLANK": "trie.typing.NODE_TYPE_BLANK",
    "تري_تيبينج_NODE_TYPE_LEAF": "trie.typing.NODE_TYPE_LEAF",
    "تري_تيبينج_NODE_TYPE_برانتش": "trie.typing.NODE_TYPE_BRANCH",
    "تري_تيبينج_NODE_TYPE_يكستينسيون": "trie.typing.NODE_TYPE_EXTENSION",
    "تري_تيبينج_نود_نوع_BLANK": "trie.typing.NodeType.BLANK",
    "تري_تيبينج_نود_نوع_LEAF": "trie.typing.NodeType.LEAF",
    "تري_تيبينج_نود_نوع_برانتش": "trie.typing.NodeType.BRANCH",
    "تري_تيبينج_نود_نوع_يكستينسيون": "trie.typing.NodeType.EXTENSION",
    "تري_سمت_BLANK_NODE": "trie.smt.BLANK_NODE",
    "تري_فاليداتيون_BLANK_HASH": "trie.validation.BLANK_HASH",
    "تري_فاليداتيون_BLANK_NODE": "trie.validation.BLANK_NODE",
    "تري_كونستانتس_BLANK_HASH": "trie.constants.BLANK_HASH",
    "تري_كونستانتس_BLANK_NODE": "trie.constants.BLANK_NODE",
    "تري_كونستانتس_BLANK_NODE_HASH": "trie.constants.BLANK_NODE_HASH",
    "تري_كونستانتس_BYTE_0": "trie.constants.BYTE_0",
    "تري_كونستانتس_BYTE_1": "trie.constants.BYTE_1",
    "تري_كونستانتس_HP_FLAG_0": "trie.constants.HP_FLAG_0",
    "تري_كونستانتس_HP_FLAG_2": "trie.constants.HP_FLAG_2",
    "تري_كونستانتس_KV_TYPE": "trie.constants.KV_TYPE",
    "تري_كونستانتس_KV_TYPE_بريفيكس": "trie.constants.KV_TYPE_PREFIX",
    "تري_كونستانتس_LEAF_TYPE": "trie.constants.LEAF_TYPE",
    "تري_كونستانتس_LEAF_TYPE_بريفيكس": "trie.constants.LEAF_TYPE_PREFIX",
    "تري_كونستانتس_NODE_TYPE_BLANK": "trie.constants.NODE_TYPE_BLANK",
    "تري_كونستانتس_NODE_TYPE_LEAF": "trie.constants.NODE_TYPE_LEAF",
    "تري_كونستانتس_NODE_TYPE_برانتش": "trie.constants.NODE_TYPE_BRANCH",
    "تري_كونستانتس_NODE_TYPE_يكستينسيون": "trie.constants.NODE_TYPE_EXTENSION",
    "تري_كونستانتس_برانتش_TYPE": "trie.constants.BRANCH_TYPE",
    "تري_كونستانتس_برانتش_TYPE_بريفيكس": "trie.constants.BRANCH_TYPE_PREFIX",
    "تري_كونستانتس_بريفيكس_00": "trie.constants.PREFIX_00",
    "تري_كونستانتس_بريفيكس_100000": "trie.constants.PREFIX_100000",
    "تري_كونستانتس_نيبل_تيرميناتور": "trie.constants.NIBBLE_TERMINATOR",
    "تري_هيكساري_BLANK_NODE": "trie.hexary.BLANK_NODE",
    "تري_هيكساري_BLANK_NODE_HASH": "trie.hexary.BLANK_NODE_HASH",
    "تري_هيكساري_NODE_TYPE_BLANK": "trie.hexary.NODE_TYPE_BLANK",
    "تري_هيكساري_NODE_TYPE_LEAF": "trie.hexary.NODE_TYPE_LEAF",
    "تري_هيكساري_NODE_TYPE_برانتش": "trie.hexary.NODE_TYPE_BRANCH",
    "تري_هيكساري_NODE_TYPE_يكستينسيون": "trie.hexary.NODE_TYPE_EXTENSION",
    "تري_هيكساري_هيكساري_تري_BLANK_NODE": "trie.hexary.HexaryTrie.BLANK_NODE",
    "تري_هيكساري_هيكساري_تري_BLANK_NODE_HASH": "trie.hexary.HexaryTrie.BLANK_NODE_HASH",
    "تري_وتيلس_بيناريس_بريفيكس_00": "trie.utils.binaries.PREFIX_00",
    "تري_وتيلس_بيناريس_بريفيكس_100000": "trie.utils.binaries.PREFIX_100000",
    "تري_وتيلس_نوديس_BLANK_NODE": "trie.utils.nodes.BLANK_NODE",
    "تري_وتيلس_نوديس_KV_TYPE": "trie.utils.nodes.KV_TYPE",
    "تري_وتيلس_نوديس_KV_TYPE_بريفيكس": "trie.utils.nodes.KV_TYPE_PREFIX",
    "تري_وتيلس_نوديس_LEAF_TYPE": "trie.utils.nodes.LEAF_TYPE",
    "تري_وتيلس_نوديس_LEAF_TYPE_بريفيكس": "trie.utils.nodes.LEAF_TYPE_PREFIX",
    "تري_وتيلس_نوديس_NODE_TYPE_BLANK": "trie.utils.nodes.NODE_TYPE_BLANK",
    "تري_وتيلس_نوديس_NODE_TYPE_LEAF": "trie.utils.nodes.NODE_TYPE_LEAF",
    "تري_وتيلس_نوديس_NODE_TYPE_برانتش": "trie.utils.nodes.NODE_TYPE_BRANCH",
    "تري_وتيلس_نوديس_NODE_TYPE_يكستينسيون": "trie.utils.nodes.NODE_TYPE_EXTENSION",
    "تري_وتيلس_نوديس_برانتش_TYPE": "trie.utils.nodes.BRANCH_TYPE",
    "تري_وتيلس_نوديس_برانتش_TYPE_بريفيكس": "trie.utils.nodes.BRANCH_TYPE_PREFIX",
    "تري_وتيلس_نيبليس_HP_FLAG_0": "trie.utils.nibbles.HP_FLAG_0",
    "تري_وتيلس_نيبليس_HP_FLAG_2": "trie.utils.nibbles.HP_FLAG_2",
    "تري_وتيلس_نيبليس_نيبل_تيرميناتور": "trie.utils.nibbles.NIBBLE_TERMINATOR",
    "تري_يكسيبتيونس_NODE_TYPE_LEAF": "trie.exceptions.NODE_TYPE_LEAF",
    "تري_يكسيبتيونس_NODE_TYPE_يكستينسيون": "trie.exceptions.NODE_TYPE_EXTENSION",
}

IMPORT_MODULES = ['trie', 'trie.binary', 'trie.branches', 'trie.constants', 'trie.exceptions', 'trie.fog', 'trie.hexary', 'trie.iter', 'trie.smt', 'trie.typing', 'trie.utils.binaries', 'trie.utils.db', 'trie.utils.nibbles', 'trie.utils.nodes', 'trie.validation']
IMPORT_CHECK = r"(?<![\w.])(?:trie)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TRIE_HELP = [
    "# trie - مكتبة trie للغة APL",
]

_TRIE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _trie_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TRIE_CONSTS:
        return TRIE_CONSTS[word]
    if word in TRIE_FUNCS:
        return TRIE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TRIE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TRIE_TOKEN.sub(_trie_replace, text)
