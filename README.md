# مكتبة trie للغة APL

مكتبة trie للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `trie`.

## التثبيت

```
عمار مكتبة تحميل trie
```

أو من داخل مشروعك:

```apl
استورد trie
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `trie`، فلازم تكون متسطبة:

```
pip install trie
```

## الكلمات اللي بتضيفها

**178 عنصراً عربياً** (الدوال: 110، الثوابت: 68).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تري_برانتشيس_تشيك_يف_برانتش_يكسيست` | `trie.branches.check_if_branch_exist` | دالة |
| `تري_برانتشيس_جلب_برانتش` | `trie.branches.get_branch` | دالة |
| `تري_برانتشيس_جلب_تري_نوديس` | `trie.branches.get_trie_nodes` | دالة |
| `تري_برانتشيس_جلب_ويتنيس_فور_مفتاح_بريفيكس` | `trie.branches.get_witness_for_key_prefix` | دالة |
| `تري_برانتشيس_يف_برانتش_فاليد` | `trie.branches.if_branch_valid` | دالة |
| `تري_بيناري_بيناري_تري` | `trie.binary.BinaryTrie` | دالة |
| `تري_بيناري_بيناري_تري_احذف` | `trie.binary.BinaryTrie.delete` | دالة |
| `تري_بيناري_بيناري_تري_احذف_سوبتري` | `trie.binary.BinaryTrie.delete_subtrie` | دالة |
| `تري_بيناري_بيناري_تري_جلب` | `trie.binary.BinaryTrie.get` | دالة |
| `تري_بيناري_بيناري_تري_ضبط` | `trie.binary.BinaryTrie.set` | دالة |
| `تري_بيناري_بيناري_تري_يكسيستس` | `trie.binary.BinaryTrie.exists` | دالة |
| `تري_تكرار_نود_مكرر` | `trie.iter.NodeIterator` | دالة |
| `تري_تكرار_نود_مكرر_التالي` | `trie.iter.NodeIterator.next` | دالة |
| `تري_تكرار_نود_مكرر_عناصر` | `trie.iter.NodeIterator.items` | دالة |
| `تري_تكرار_نود_مكرر_قيم` | `trie.iter.NodeIterator.values` | دالة |
| `تري_تكرار_نود_مكرر_مفاتيح` | `trie.iter.NodeIterator.keys` | دالة |
| `تري_تكرار_نود_مكرر_نوديس` | `trie.iter.NodeIterator.nodes` | دالة |
| `تري_تيبينج_جينيريك_مرتب_ضبط` | `trie.typing.GenericSortedSet` | دالة |
| `تري_تيبينج_جينيريك_مرتب_ضبط_احذف` | `trie.typing.GenericSortedSet.remove` | دالة |
| `تري_تيبينج_جينيريك_مرتب_ضبط_انسخ` | `trie.typing.GenericSortedSet.copy` | دالة |
| `تري_تيبينج_جينيريك_مرتب_ضبط_تنصيف` | `trie.typing.GenericSortedSet.bisect` | دالة |
| `تري_تيبينج_جينيريك_مرتب_ضبط_حدّث` | `trie.typing.GenericSortedSet.update` | دالة |
| `تري_تيبينج_نود_نوع` | `trie.typing.NodeType` | دالة |
| `تري_تيبينج_نيبل` | `trie.typing.Nibble` | دالة |
| `تري_تيبينج_نيبليس` | `trie.typing.Nibbles` | دالة |
| `تري_تيبينج_هيكساري_تري_نود` | `trie.typing.HexaryTrieNode` | دالة |
| `تري_سمت_سبارس_ميركل_بروف` | `trie.smt.SparseMerkleProof` | دالة |
| `تري_سمت_سبارس_ميركل_بروف_حدّث` | `trie.smt.SparseMerkleProof.update` | دالة |
| `تري_سمت_سبارس_ميركل_تري` | `trie.smt.SparseMerkleTree` | دالة |
| `تري_سمت_سبارس_ميركل_تري_احذف` | `trie.smt.SparseMerkleTree.delete` | دالة |
| `تري_سمت_سبارس_ميركل_تري_برانتش` | `trie.smt.SparseMerkleTree.branch` | دالة |
| `تري_سمت_سبارس_ميركل_تري_جلب` | `trie.smt.SparseMerkleTree.get` | دالة |
| `تري_سمت_سبارس_ميركل_تري_ضبط` | `trie.smt.SparseMerkleTree.set` | دالة |
| `تري_سمت_سبارس_ميركل_تري_فروم_دب` | `trie.smt.SparseMerkleTree.from_db` | دالة |
| `تري_سمت_سبارس_ميركل_تري_يكسيستس` | `trie.smt.SparseMerkleTree.exists` | دالة |
| `تري_سمت_كالك_روت` | `trie.smt.calc_root` | دالة |
| `تري_فاليداتيون_فاليدات_طول` | `trie.validation.validate_length` | دالة |
| `تري_فاليداتيون_فاليدات_هل_بايتات` | `trie.validation.validate_is_bytes` | دالة |
| `تري_فاليداتيون_فاليدات_هل_بين_نود` | `trie.validation.validate_is_bin_node` | دالة |
| `تري_فاليداتيون_فاليدات_هل_نود` | `trie.validation.validate_is_node` | دالة |
| `تري_فوج_تري_فرونتير_ذاكرة_مؤقتة` | `trie.fog.TrieFrontierCache` | دالة |
| `تري_فوج_تري_فرونتير_ذاكرة_مؤقتة_أضف` | `trie.fog.TrieFrontierCache.add` | دالة |
| `تري_فوج_تري_فرونتير_ذاكرة_مؤقتة_احذف` | `trie.fog.TrieFrontierCache.delete` | دالة |
| `تري_فوج_تري_فرونتير_ذاكرة_مؤقتة_جلب` | `trie.fog.TrieFrontierCache.get` | دالة |
| `تري_فوج_هيكساري_تري_فوج` | `trie.fog.HexaryTrieFog` | دالة |
| `تري_فوج_هيكساري_تري_فوج_ديسيرياليز` | `trie.fog.HexaryTrieFog.deserialize` | دالة |
| `تري_فوج_هيكساري_تري_فوج_سيرياليز` | `trie.fog.HexaryTrieFog.serialize` | دالة |
| `تري_فوج_هيكساري_تري_فوج_مارك_كل_كومبليت` | `trie.fog.HexaryTrieFog.mark_all_complete` | دالة |
| `تري_فوج_هيكساري_تري_فوج_نيريست_ونكنون` | `trie.fog.HexaryTrieFog.nearest_unknown` | دالة |
| `تري_فوج_هيكساري_تري_فوج_نيريست_يمين` | `trie.fog.HexaryTrieFog.nearest_right` | دالة |
| `تري_فوج_هيكساري_تري_فوج_يكسبلور` | `trie.fog.HexaryTrieFog.explore` | دالة |
| `تري_هيكساري_برون_بيندينج` | `trie.hexary.prune_pending` | دالة |
| `تري_هيكساري_توبليفي` | `trie.hexary.tuplify` | دالة |
| `تري_هيكساري_ليستيفي` | `trie.hexary.listify` | دالة |
| `تري_هيكساري_هيكساري_تري` | `trie.hexary.HexaryTrie` | دالة |
| `تري_هيكساري_هيكساري_تري_احذف` | `trie.hexary.HexaryTrie.delete` | دالة |
| `تري_هيكساري_هيكساري_تري_ترافيرس` | `trie.hexary.HexaryTrie.traverse` | دالة |
| `تري_هيكساري_هيكساري_تري_ترافيرس_فروم` | `trie.hexary.HexaryTrie.traverse_from` | دالة |
| `تري_هيكساري_هيكساري_تري_جلب` | `trie.hexary.HexaryTrie.get` | دالة |
| `تري_هيكساري_هيكساري_تري_جلب_بروف` | `trie.hexary.HexaryTrie.get_proof` | دالة |
| `تري_هيكساري_هيكساري_تري_جلب_فروم_بروف` | `trie.hexary.HexaryTrie.get_from_proof` | دالة |
| `تري_هيكساري_هيكساري_تري_جلب_نود` | `trie.hexary.HexaryTrie.get_node` | دالة |
| `تري_هيكساري_هيكساري_تري_ريجينيرات_ريف_عدد` | `trie.hexary.HexaryTrie.regenerate_ref_count` | دالة |
| `تري_هيكساري_هيكساري_تري_سكواش_تشانجيس` | `trie.hexary.HexaryTrie.squash_changes` | دالة |
| `تري_هيكساري_هيكساري_تري_ضبط` | `trie.hexary.HexaryTrie.set` | دالة |
| `تري_هيكساري_هيكساري_تري_عند_روت` | `trie.hexary.HexaryTrie.at_root` | دالة |
| `تري_هيكساري_هيكساري_تري_يكسيستس` | `trie.hexary.HexaryTrie.exists` | دالة |
| `تري_وتيلس_بيناريس_ديكود_إلى_بين_كيباث` | `trie.utils.binaries.decode_to_bin_keypath` | دالة |
| `تري_وتيلس_بيناريس_ديكود_فروم_بين` | `trie.utils.binaries.decode_from_bin` | دالة |
| `تري_وتيلس_بيناريس_ينكود_إلى_بين` | `trie.utils.binaries.encode_to_bin` | دالة |
| `تري_وتيلس_بيناريس_ينكود_فروم_بين_كيباث` | `trie.utils.binaries.encode_from_bin_keypath` | دالة |
| `تري_وتيلس_دب_سكراتش_DB` | `trie.utils.db.ScratchDB` | دالة |
| `تري_وتيلس_دب_سكراتش_DB_انسخ` | `trie.utils.db.ScratchDB.copy` | دالة |
| `تري_وتيلس_دب_سكراتش_DB_باتش_كوميت` | `trie.utils.db.ScratchDB.batch_commit` | دالة |
| `تري_وتيلس_نوديس_استهلك_كومون_بريفيكس` | `trie.utils.nodes.consume_common_prefix` | دالة |
| `تري_وتيلس_نوديس_انوتات_نود` | `trie.utils.nodes.annotate_node` | دالة |
| `تري_وتيلس_نوديس_بارس_نود` | `trie.utils.nodes.parse_node` | دالة |
| `تري_وتيلس_نوديس_جلب_كومون_بريفيكس_طول` | `trie.utils.nodes.get_common_prefix_length` | دالة |
| `تري_وتيلس_نوديس_جلب_نود_نوع` | `trie.utils.nodes.get_node_type` | دالة |
| `تري_وتيلس_نوديس_ديكود_نود` | `trie.utils.nodes.decode_node` | دالة |
| `تري_وتيلس_نوديس_كومبوت_ليف_مفتاح` | `trie.utils.nodes.compute_leaf_key` | دالة |
| `تري_وتيلس_نوديس_كومبوت_يكستينسيون_مفتاح` | `trie.utils.nodes.compute_extension_key` | دالة |
| `تري_وتيلس_نوديس_مفتاح_ستارتس_ويث` | `trie.utils.nodes.key_starts_with` | دالة |
| `تري_وتيلس_نوديس_هل_برانتش_نود` | `trie.utils.nodes.is_branch_node` | دالة |
| `تري_وتيلس_نوديس_هل_بلانك_نود` | `trie.utils.nodes.is_blank_node` | دالة |
| `تري_وتيلس_نوديس_هل_ليف_نود` | `trie.utils.nodes.is_leaf_node` | دالة |
| `تري_وتيلس_نوديس_هل_يكستينسيون_نود` | `trie.utils.nodes.is_extension_node` | دالة |
| `تري_وتيلس_نوديس_يكستراكت_مفتاح` | `trie.utils.nodes.extract_key` | دالة |
| `تري_وتيلس_نوديس_ينكود_برانتش_نود` | `trie.utils.nodes.encode_branch_node` | دالة |
| `تري_وتيلس_نوديس_ينكود_كف_نود` | `trie.utils.nodes.encode_kv_node` | دالة |
| `تري_وتيلس_نوديس_ينكود_ليف_نود` | `trie.utils.nodes.encode_leaf_node` | دالة |
| `تري_وتيلس_نيبليس_أضف_نيبليس_تيرميناتور` | `trie.utils.nibbles.add_nibbles_terminator` | دالة |
| `تري_وتيلس_نيبليس_احذف_نيبليس_تيرميناتور` | `trie.utils.nibbles.remove_nibbles_terminator` | دالة |
| `تري_وتيلس_نيبليس_بايتات_إلى_نيبليس` | `trie.utils.nibbles.bytes_to_nibbles` | دالة |
| `تري_وتيلس_نيبليس_ديكود_نيبليس` | `trie.utils.nibbles.decode_nibbles` | دالة |
| `تري_وتيلس_نيبليس_نيبليس_إلى_بايتات` | `trie.utils.nibbles.nibbles_to_bytes` | دالة |
| `تري_وتيلس_نيبليس_هل_نيبليس_تيرميناتيد` | `trie.utils.nibbles.is_nibbles_terminated` | دالة |
| `تري_وتيلس_نيبليس_ينكود_نيبليس` | `trie.utils.nibbles.encode_nibbles` | دالة |
| `تري_يكسيبتيونس_باد_تري_بروف` | `trie.exceptions.BadTrieProof` | دالة |
| `تري_يكسيبتيونس_بيرفيكت_فيسيبيليتي` | `trie.exceptions.PerfectVisibility` | دالة |
| `تري_يكسيبتيونس_ترافيرسيد_بارتيال_مسار` | `trie.exceptions.TraversedPartialPath` | دالة |
| `تري_يكسيبتيونس_تزامن_ريكويست_الريدي_بروسيسيد` | `trie.exceptions.SyncRequestAlreadyProcessed` | دالة |
| `تري_يكسيبتيونس_فاليداتيون_خطأ` | `trie.exceptions.ValidationError` | دالة |
| `تري_يكسيبتيونس_فول_ديريكتيونال_فيسيبيليتي` | `trie.exceptions.FullDirectionalVisibility` | دالة |
| `تري_يكسيبتيونس_ميسينج_ترافيرسال_نود` | `trie.exceptions.MissingTraversalNode` | دالة |
| `تري_يكسيبتيونس_ميسينج_تري_نود` | `trie.exceptions.MissingTrieNode` | دالة |
| `تري_يكسيبتيونس_نود_وفيريد_خطأ` | `trie.exceptions.NodeOverrideError` | دالة |
| `تري_يكسيبتيونس_ينفاليد_مفتاح_خطأ` | `trie.exceptions.InvalidKeyError` | دالة |
| `تري_يكسيبتيونس_ينفاليد_نود` | `trie.exceptions.InvalidNode` | دالة |
| `تري_يكسيبتيونس_ينفاليد_نيبليس` | `trie.exceptions.InvalidNibbles` | دالة |
| `تري_برانتشيس_BLANK_HASH` | `trie.branches.BLANK_HASH` | ثابت |
| `تري_برانتشيس_BYTE_0` | `trie.branches.BYTE_0` | ثابت |
| `تري_برانتشيس_KV_TYPE` | `trie.branches.KV_TYPE` | ثابت |
| `تري_برانتشيس_LEAF_TYPE` | `trie.branches.LEAF_TYPE` | ثابت |
| `تري_برانتشيس_برانتش_TYPE` | `trie.branches.BRANCH_TYPE` | ثابت |
| `تري_بيناري_BLANK_HASH` | `trie.binary.BLANK_HASH` | ثابت |
| `تري_بيناري_BYTE_0` | `trie.binary.BYTE_0` | ثابت |
| `تري_بيناري_BYTE_1` | `trie.binary.BYTE_1` | ثابت |
| `تري_بيناري_KV_TYPE` | `trie.binary.KV_TYPE` | ثابت |
| `تري_بيناري_LEAF_TYPE` | `trie.binary.LEAF_TYPE` | ثابت |
| `تري_بيناري_برانتش_TYPE` | `trie.binary.BRANCH_TYPE` | ثابت |
| `تري_تيبينج_NODE_TYPE_BLANK` | `trie.typing.NODE_TYPE_BLANK` | ثابت |
| `تري_تيبينج_NODE_TYPE_LEAF` | `trie.typing.NODE_TYPE_LEAF` | ثابت |
| `تري_تيبينج_NODE_TYPE_برانتش` | `trie.typing.NODE_TYPE_BRANCH` | ثابت |
| `تري_تيبينج_NODE_TYPE_يكستينسيون` | `trie.typing.NODE_TYPE_EXTENSION` | ثابت |
| `تري_تيبينج_نود_نوع_BLANK` | `trie.typing.NodeType.BLANK` | ثابت |
| `تري_تيبينج_نود_نوع_LEAF` | `trie.typing.NodeType.LEAF` | ثابت |
| `تري_تيبينج_نود_نوع_برانتش` | `trie.typing.NodeType.BRANCH` | ثابت |
| `تري_تيبينج_نود_نوع_يكستينسيون` | `trie.typing.NodeType.EXTENSION` | ثابت |
| `تري_سمت_BLANK_NODE` | `trie.smt.BLANK_NODE` | ثابت |
| `تري_فاليداتيون_BLANK_HASH` | `trie.validation.BLANK_HASH` | ثابت |
| `تري_فاليداتيون_BLANK_NODE` | `trie.validation.BLANK_NODE` | ثابت |
| `تري_كونستانتس_BLANK_HASH` | `trie.constants.BLANK_HASH` | ثابت |
| `تري_كونستانتس_BLANK_NODE` | `trie.constants.BLANK_NODE` | ثابت |
| `تري_كونستانتس_BLANK_NODE_HASH` | `trie.constants.BLANK_NODE_HASH` | ثابت |
| `تري_كونستانتس_BYTE_0` | `trie.constants.BYTE_0` | ثابت |
| `تري_كونستانتس_BYTE_1` | `trie.constants.BYTE_1` | ثابت |
| `تري_كونستانتس_HP_FLAG_0` | `trie.constants.HP_FLAG_0` | ثابت |
| `تري_كونستانتس_HP_FLAG_2` | `trie.constants.HP_FLAG_2` | ثابت |
| `تري_كونستانتس_KV_TYPE` | `trie.constants.KV_TYPE` | ثابت |
| `تري_كونستانتس_KV_TYPE_بريفيكس` | `trie.constants.KV_TYPE_PREFIX` | ثابت |
| `تري_كونستانتس_LEAF_TYPE` | `trie.constants.LEAF_TYPE` | ثابت |
| `تري_كونستانتس_LEAF_TYPE_بريفيكس` | `trie.constants.LEAF_TYPE_PREFIX` | ثابت |
| `تري_كونستانتس_NODE_TYPE_BLANK` | `trie.constants.NODE_TYPE_BLANK` | ثابت |
| `تري_كونستانتس_NODE_TYPE_LEAF` | `trie.constants.NODE_TYPE_LEAF` | ثابت |
| `تري_كونستانتس_NODE_TYPE_برانتش` | `trie.constants.NODE_TYPE_BRANCH` | ثابت |
| `تري_كونستانتس_NODE_TYPE_يكستينسيون` | `trie.constants.NODE_TYPE_EXTENSION` | ثابت |
| `تري_كونستانتس_برانتش_TYPE` | `trie.constants.BRANCH_TYPE` | ثابت |
| `تري_كونستانتس_برانتش_TYPE_بريفيكس` | `trie.constants.BRANCH_TYPE_PREFIX` | ثابت |
| `تري_كونستانتس_بريفيكس_00` | `trie.constants.PREFIX_00` | ثابت |
| `تري_كونستانتس_بريفيكس_100000` | `trie.constants.PREFIX_100000` | ثابت |
| `تري_كونستانتس_نيبل_تيرميناتور` | `trie.constants.NIBBLE_TERMINATOR` | ثابت |
| `تري_هيكساري_BLANK_NODE` | `trie.hexary.BLANK_NODE` | ثابت |
| `تري_هيكساري_BLANK_NODE_HASH` | `trie.hexary.BLANK_NODE_HASH` | ثابت |
| `تري_هيكساري_NODE_TYPE_BLANK` | `trie.hexary.NODE_TYPE_BLANK` | ثابت |
| `تري_هيكساري_NODE_TYPE_LEAF` | `trie.hexary.NODE_TYPE_LEAF` | ثابت |
| `تري_هيكساري_NODE_TYPE_برانتش` | `trie.hexary.NODE_TYPE_BRANCH` | ثابت |
| `تري_هيكساري_NODE_TYPE_يكستينسيون` | `trie.hexary.NODE_TYPE_EXTENSION` | ثابت |
| `تري_هيكساري_هيكساري_تري_BLANK_NODE` | `trie.hexary.HexaryTrie.BLANK_NODE` | ثابت |
| `تري_هيكساري_هيكساري_تري_BLANK_NODE_HASH` | `trie.hexary.HexaryTrie.BLANK_NODE_HASH` | ثابت |
| `تري_وتيلس_بيناريس_بريفيكس_00` | `trie.utils.binaries.PREFIX_00` | ثابت |
| `تري_وتيلس_بيناريس_بريفيكس_100000` | `trie.utils.binaries.PREFIX_100000` | ثابت |
| `تري_وتيلس_نوديس_BLANK_NODE` | `trie.utils.nodes.BLANK_NODE` | ثابت |
| `تري_وتيلس_نوديس_KV_TYPE` | `trie.utils.nodes.KV_TYPE` | ثابت |
| `تري_وتيلس_نوديس_KV_TYPE_بريفيكس` | `trie.utils.nodes.KV_TYPE_PREFIX` | ثابت |
| `تري_وتيلس_نوديس_LEAF_TYPE` | `trie.utils.nodes.LEAF_TYPE` | ثابت |
| `تري_وتيلس_نوديس_LEAF_TYPE_بريفيكس` | `trie.utils.nodes.LEAF_TYPE_PREFIX` | ثابت |
| `تري_وتيلس_نوديس_NODE_TYPE_BLANK` | `trie.utils.nodes.NODE_TYPE_BLANK` | ثابت |
| `تري_وتيلس_نوديس_NODE_TYPE_LEAF` | `trie.utils.nodes.NODE_TYPE_LEAF` | ثابت |
| `تري_وتيلس_نوديس_NODE_TYPE_برانتش` | `trie.utils.nodes.NODE_TYPE_BRANCH` | ثابت |
| `تري_وتيلس_نوديس_NODE_TYPE_يكستينسيون` | `trie.utils.nodes.NODE_TYPE_EXTENSION` | ثابت |
| `تري_وتيلس_نوديس_برانتش_TYPE` | `trie.utils.nodes.BRANCH_TYPE` | ثابت |
| `تري_وتيلس_نوديس_برانتش_TYPE_بريفيكس` | `trie.utils.nodes.BRANCH_TYPE_PREFIX` | ثابت |
| `تري_وتيلس_نيبليس_HP_FLAG_0` | `trie.utils.nibbles.HP_FLAG_0` | ثابت |
| `تري_وتيلس_نيبليس_HP_FLAG_2` | `trie.utils.nibbles.HP_FLAG_2` | ثابت |
| `تري_وتيلس_نيبليس_نيبل_تيرميناتور` | `trie.utils.nibbles.NIBBLE_TERMINATOR` | ثابت |
| `تري_يكسيبتيونس_NODE_TYPE_LEAF` | `trie.exceptions.NODE_TYPE_LEAF` | ثابت |
| `تري_يكسيبتيونس_NODE_TYPE_يكستينسيون` | `trie.exceptions.NODE_TYPE_EXTENSION` | ثابت |
