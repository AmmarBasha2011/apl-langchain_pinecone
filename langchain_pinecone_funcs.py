"""مولّد تلقائياً — مكتبة langchain_pinecone لـ APL.

مكتبة langchain_pinecone للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية langchain_pinecone، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LANGCHAIN_PINECONE_FUNCS = {
    "مكتبة_ريرانك_بينيكون_ريرانك": "langchain_pinecone.rerank.PineconeRerank",
    "مكتبة_ريرانك_بينيكون_ريرانك_اريرانك": "langchain_pinecone.rerank.PineconeRerank.arerank",
    "مكتبة_ريرانك_بينيكون_ريرانك_اكومبريس_دوكومينتس": "langchain_pinecone.rerank.PineconeRerank.acompress_documents",
    "مكتبة_ريرانك_بينيكون_ريرانك_اليست_سوبورتيد_موديلس": "langchain_pinecone.rerank.PineconeRerank.alist_supported_models",
    "مكتبة_ريرانك_بينيكون_ريرانك_ريرانك": "langchain_pinecone.rerank.PineconeRerank.rerank",
    "مكتبة_ريرانك_بينيكون_ريرانك_فاليدات_موديل_سوبورتيد": "langchain_pinecone.rerank.PineconeRerank.validate_model_supported",
    "مكتبة_ريرانك_بينيكون_ريرانك_قائمة_سوبورتيد_موديلس": "langchain_pinecone.rerank.PineconeRerank.list_supported_models",
    "مكتبة_ريرانك_بينيكون_ريرانك_كومبريس_دوكومينتس": "langchain_pinecone.rerank.PineconeRerank.compress_documents",
    "مكتبة_فيكتورستوريس_بينيكون": "langchain_pinecone.vectorstores.Pinecone",
    "مكتبة_فيكتورستوريس_بينيكون_فيكتور_ستور": "langchain_pinecone.vectorstores.PineconeVectorStore",
    "مكتبة_فيكتورستوريس_بينيكون_فيكتور_ستور_أضف_تيكستس": "langchain_pinecone.vectorstores.PineconeVectorStore.add_texts",
    "مكتبة_فيكتورستوريس_بينيكون_فيكتور_ستور_أقصى_مارجينال_ريليفانك_سيرتش": "langchain_pinecone.vectorstores.PineconeVectorStore.max_marginal_relevance_search",
    "مكتبة_فيكتورستوريس_بينيكون_فيكتور_ستور_أقصى_مارجينال_ريليفانك_سيرتش_حسب_فيكتور": "langchain_pinecone.vectorstores.PineconeVectorStore.max_marginal_relevance_search_by_vector",
    "مكتبة_فيكتورستوريس_بينيكون_فيكتور_ستور_احذف": "langchain_pinecone.vectorstores.PineconeVectorStore.delete",
    "مكتبة_فيكتورستوريس_بينيكون_فيكتور_ستور_اد_تيكستس": "langchain_pinecone.vectorstores.PineconeVectorStore.aadd_texts",
    "مكتبة_فيكتورستوريس_بينيكون_فيكتور_ستور_اديليت": "langchain_pinecone.vectorstores.PineconeVectorStore.adelete",
    "مكتبة_فيكتورستوريس_بينيكون_فيكتور_ستور_اسيميلاريتي_سيرتش": "langchain_pinecone.vectorstores.PineconeVectorStore.asimilarity_search",
    "مكتبة_فيكتورستوريس_بينيكون_فيكتور_ستور_اسيميلاريتي_سيرتش_حسب_فيكتور": "langchain_pinecone.vectorstores.PineconeVectorStore.asimilarity_search_by_vector",
    "مكتبة_فيكتورستوريس_بينيكون_فيكتور_ستور_اسيميلاريتي_سيرتش_حسب_فيكتور_ويث_سكور": "langchain_pinecone.vectorstores.PineconeVectorStore.asimilarity_search_by_vector_with_score",
    "مكتبة_فيكتورستوريس_بينيكون_فيكتور_ستور_اسيميلاريتي_سيرتش_ويث_سكور": "langchain_pinecone.vectorstores.PineconeVectorStore.asimilarity_search_with_score",
    "مكتبة_فيكتورستوريس_بينيكون_فيكتور_ستور_افروم_تيكستس": "langchain_pinecone.vectorstores.PineconeVectorStore.afrom_texts",
    "مكتبة_فيكتورستوريس_بينيكون_فيكتور_ستور_اكلوس": "langchain_pinecone.vectorstores.PineconeVectorStore.aclose",
    "مكتبة_فيكتورستوريس_بينيكون_فيكتور_ستور_اماكس_مارجينال_ريليفانك_سيرتش": "langchain_pinecone.vectorstores.PineconeVectorStore.amax_marginal_relevance_search",
    "مكتبة_فيكتورستوريس_بينيكون_فيكتور_ستور_اماكس_مارجينال_ريليفانك_سيرتش_حسب_فيكتور": "langchain_pinecone.vectorstores.PineconeVectorStore.amax_marginal_relevance_search_by_vector",
    "مكتبة_فيكتورستوريس_بينيكون_فيكتور_ستور_جلب_بينيكون_فهرس": "langchain_pinecone.vectorstores.PineconeVectorStore.get_pinecone_index",
    "مكتبة_فيكتورستوريس_بينيكون_فيكتور_ستور_سيميلاريتي_سيرتش": "langchain_pinecone.vectorstores.PineconeVectorStore.similarity_search",
    "مكتبة_فيكتورستوريس_بينيكون_فيكتور_ستور_سيميلاريتي_سيرتش_حسب_فيكتور": "langchain_pinecone.vectorstores.PineconeVectorStore.similarity_search_by_vector",
    "مكتبة_فيكتورستوريس_بينيكون_فيكتور_ستور_سيميلاريتي_سيرتش_حسب_فيكتور_ويث_سكور": "langchain_pinecone.vectorstores.PineconeVectorStore.similarity_search_by_vector_with_score",
    "مكتبة_فيكتورستوريس_بينيكون_فيكتور_ستور_سيميلاريتي_سيرتش_ويث_سكور": "langchain_pinecone.vectorstores.PineconeVectorStore.similarity_search_with_score",
    "مكتبة_فيكتورستوريس_بينيكون_فيكتور_ستور_فروم_تيكستس": "langchain_pinecone.vectorstores.PineconeVectorStore.from_texts",
    "مكتبة_فيكتورستوريس_بينيكون_فيكتور_ستور_فروم_يكسيستينج_فهرس": "langchain_pinecone.vectorstores.PineconeVectorStore.from_existing_index",
    "مكتبة_فيكتورستوريس_سبارس_بينيكون_سبارس_فيكتور_ستور": "langchain_pinecone.vectorstores_sparse.PineconeSparseVectorStore",
    "مكتبة_فيكتورستوريس_سبارس_بينيكون_سبارس_فيكتور_ستور_أضف_تيكستس": "langchain_pinecone.vectorstores_sparse.PineconeSparseVectorStore.add_texts",
    "مكتبة_فيكتورستوريس_سبارس_بينيكون_سبارس_فيكتور_ستور_أقصى_مارجينال_ريليفانك_سيرتش": "langchain_pinecone.vectorstores_sparse.PineconeSparseVectorStore.max_marginal_relevance_search",
    "مكتبة_فيكتورستوريس_سبارس_بينيكون_سبارس_فيكتور_ستور_أقصى_مارجينال_ريليفانك_سيرتش_حسب_فيكتور": "langchain_pinecone.vectorstores_sparse.PineconeSparseVectorStore.max_marginal_relevance_search_by_vector",
    "مكتبة_فيكتورستوريس_سبارس_بينيكون_سبارس_فيكتور_ستور_احذف": "langchain_pinecone.vectorstores_sparse.PineconeSparseVectorStore.delete",
    "مكتبة_فيكتورستوريس_سبارس_بينيكون_سبارس_فيكتور_ستور_اد_تيكستس": "langchain_pinecone.vectorstores_sparse.PineconeSparseVectorStore.aadd_texts",
    "مكتبة_فيكتورستوريس_سبارس_بينيكون_سبارس_فيكتور_ستور_اديليت": "langchain_pinecone.vectorstores_sparse.PineconeSparseVectorStore.adelete",
    "مكتبة_فيكتورستوريس_سبارس_بينيكون_سبارس_فيكتور_ستور_اسيميلاريتي_سيرتش": "langchain_pinecone.vectorstores_sparse.PineconeSparseVectorStore.asimilarity_search",
    "مكتبة_فيكتورستوريس_سبارس_بينيكون_سبارس_فيكتور_ستور_اسيميلاريتي_سيرتش_حسب_فيكتور_ويث_سكور": "langchain_pinecone.vectorstores_sparse.PineconeSparseVectorStore.asimilarity_search_by_vector_with_score",
    "مكتبة_فيكتورستوريس_سبارس_بينيكون_سبارس_فيكتور_ستور_اسيميلاريتي_سيرتش_ويث_سكور": "langchain_pinecone.vectorstores_sparse.PineconeSparseVectorStore.asimilarity_search_with_score",
    "مكتبة_فيكتورستوريس_سبارس_بينيكون_سبارس_فيكتور_ستور_اماكس_مارجينال_ريليفانك_سيرتش": "langchain_pinecone.vectorstores_sparse.PineconeSparseVectorStore.amax_marginal_relevance_search",
    "مكتبة_فيكتورستوريس_سبارس_بينيكون_سبارس_فيكتور_ستور_اماكس_مارجينال_ريليفانك_سيرتش_حسب_فيكتور": "langchain_pinecone.vectorstores_sparse.PineconeSparseVectorStore.amax_marginal_relevance_search_by_vector",
    "مكتبة_فيكتورستوريس_سبارس_بينيكون_سبارس_فيكتور_ستور_سيميلاريتي_سيرتش": "langchain_pinecone.vectorstores_sparse.PineconeSparseVectorStore.similarity_search",
    "مكتبة_فيكتورستوريس_سبارس_بينيكون_سبارس_فيكتور_ستور_سيميلاريتي_سيرتش_حسب_فيكتور_ويث_سكور": "langchain_pinecone.vectorstores_sparse.PineconeSparseVectorStore.similarity_search_by_vector_with_score",
    "مكتبة_فيكتورستوريس_سبارس_بينيكون_سبارس_فيكتور_ستور_سيميلاريتي_سيرتش_ويث_سكور": "langchain_pinecone.vectorstores_sparse.PineconeSparseVectorStore.similarity_search_with_score",
    "مكتبة_يمبيدينجس_بينيكون_سبارس_يمبيدينجس": "langchain_pinecone.embeddings.PineconeSparseEmbeddings",
    "مكتبة_يمبيدينجس_بينيكون_سبارس_يمبيدينجس_ايمبيد_دوكومينتس": "langchain_pinecone.embeddings.PineconeSparseEmbeddings.aembed_documents",
    "مكتبة_يمبيدينجس_بينيكون_سبارس_يمبيدينجس_ايمبيد_كويري": "langchain_pinecone.embeddings.PineconeSparseEmbeddings.aembed_query",
    "مكتبة_يمبيدينجس_بينيكون_سبارس_يمبيدينجس_ضبط_افتراضي_إعداد": "langchain_pinecone.embeddings.PineconeSparseEmbeddings.set_default_config",
    "مكتبة_يمبيدينجس_بينيكون_سبارس_يمبيدينجس_موديل_بوست_ينيت": "langchain_pinecone.embeddings.PineconeSparseEmbeddings.model_post_init",
    "مكتبة_يمبيدينجس_بينيكون_سبارس_يمبيدينجس_يمبيد_دوكومينتس": "langchain_pinecone.embeddings.PineconeSparseEmbeddings.embed_documents",
    "مكتبة_يمبيدينجس_بينيكون_سبارس_يمبيدينجس_يمبيد_كويري": "langchain_pinecone.embeddings.PineconeSparseEmbeddings.embed_query",
    "مكتبة_يمبيدينجس_بينيكون_يمبيدينجس": "langchain_pinecone.embeddings.PineconeEmbeddings",
    "مكتبة_يمبيدينجس_بينيكون_يمبيدينجس_اليست_سوبورتيد_موديلس": "langchain_pinecone.embeddings.PineconeEmbeddings.alist_supported_models",
    "مكتبة_يمبيدينجس_بينيكون_يمبيدينجس_ايمبيد_دوكومينتس": "langchain_pinecone.embeddings.PineconeEmbeddings.aembed_documents",
    "مكتبة_يمبيدينجس_بينيكون_يمبيدينجس_ايمبيد_كويري": "langchain_pinecone.embeddings.PineconeEmbeddings.aembed_query",
    "مكتبة_يمبيدينجس_بينيكون_يمبيدينجس_ضبط_افتراضي_إعداد": "langchain_pinecone.embeddings.PineconeEmbeddings.set_default_config",
    "مكتبة_يمبيدينجس_بينيكون_يمبيدينجس_فاليدات_موديل_سوبورتيد": "langchain_pinecone.embeddings.PineconeEmbeddings.validate_model_supported",
    "مكتبة_يمبيدينجس_بينيكون_يمبيدينجس_فاليدات_ينفيرونمينت": "langchain_pinecone.embeddings.PineconeEmbeddings.validate_environment",
    "مكتبة_يمبيدينجس_بينيكون_يمبيدينجس_قائمة_سوبورتيد_موديلس": "langchain_pinecone.embeddings.PineconeEmbeddings.list_supported_models",
    "مكتبة_يمبيدينجس_بينيكون_يمبيدينجس_موديل_بوست_ينيت": "langchain_pinecone.embeddings.PineconeEmbeddings.model_post_init",
    "مكتبة_يمبيدينجس_بينيكون_يمبيدينجس_يمبيد_دوكومينتس": "langchain_pinecone.embeddings.PineconeEmbeddings.embed_documents",
    "مكتبة_يمبيدينجس_بينيكون_يمبيدينجس_يمبيد_كويري": "langchain_pinecone.embeddings.PineconeEmbeddings.embed_query",
}

LANGCHAIN_PINECONE_CONSTS = {
    "مكتبة_فيكتورستوريس_TYPE_تشيكينج": "langchain_pinecone.vectorstores.TYPE_CHECKING",
    "مكتبة_فيكتورستوريس_سبارس_TYPE_تشيكينج": "langchain_pinecone.vectorstores_sparse.TYPE_CHECKING",
    "مكتبة_يمبيدينجس_افتراضي_BATCH_SIZE": "langchain_pinecone.embeddings.DEFAULT_BATCH_SIZE",
}

IMPORT_MODULES = ['langchain_pinecone', 'langchain_pinecone.embeddings', 'langchain_pinecone.rerank', 'langchain_pinecone.vectorstores', 'langchain_pinecone.vectorstores_sparse']
IMPORT_CHECK = r"(?<![\w.])(?:langchain_pinecone)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LANGCHAIN_PINECONE_HELP = [
    "# langchain_pinecone - مكتبة langchain_pinecone للغة APL",
]

_LANGCHAIN_PINECONE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _langchain_pinecone_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LANGCHAIN_PINECONE_CONSTS:
        return LANGCHAIN_PINECONE_CONSTS[word]
    if word in LANGCHAIN_PINECONE_FUNCS:
        return LANGCHAIN_PINECONE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LANGCHAIN_PINECONE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LANGCHAIN_PINECONE_TOKEN.sub(_langchain_pinecone_replace, text)
