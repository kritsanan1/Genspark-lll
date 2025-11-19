├── CHANGELOG.md
    ├── CITATION.cff
    ├── CODE_OF_CONDUCT.md
    ├── codemeta.json
    ├── CONTRIBUTING.md
    ├── docker-compose.yml
    ├── docker_requirements.txt
    ├── Dockerfile
    ├── INTHEWILD.md
    ├── LICENSE
    ├── Makefile
    ├── MANIFEST.in
    ├── pyproject.toml
    ├── README_TH.md
    ├── release.md
    ├── requirements.txt
    ├── SECURITY.md
    ├── setup.cfg
    ├── setup.py
    ├── tokenization-benchmark.md
    ├── tox.ini
    ├── .editorconfig
    ├── .pep8speaks.yml
    ├── .python-version
    ├── .pyup.yml
    ├── build_tools/
    │   └── github/
    │       └── check_build_trigger.sh
    ├── docs/
    │   ├── build_docs.sh
    │   ├── clean_directory.sh
    │   ├── conf.py
    │   ├── index.rst
    │   ├── Makefile
    │   ├── _static/
    │   │   └── style.css
    │   ├── api/
    │   │   ├── ancient.rst
    │   │   ├── augment.rst
    │   │   ├── benchmarks.rst
    │   │   ├── chat.rst
    │   │   ├── classify.rst
    │   │   ├── coref.rst
    │   │   ├── corpus.rst
    │   │   ├── el.rst
    │   │   ├── generate.rst
    │   │   ├── khavee.rst
    │   │   ├── lm.rst
    │   │   ├── morpheme.rst
    │   │   ├── parse.rst
    │   │   ├── phayathaibert.rst
    │   │   ├── soundex.rst
    │   │   ├── spell.rst
    │   │   ├── summarize.rst
    │   │   ├── tag.rst
    │   │   ├── tokenize.rst
    │   │   ├── tools.rst
    │   │   ├── translate.rst
    │   │   ├── transliterate.rst
    │   │   ├── ulmfit.rst
    │   │   ├── util.rst
    │   │   ├── wangchanberta.rst
    │   │   ├── word_vector.rst
    │   │   └── wsd.rst
    │   └── notes/
    │       ├── command_line.rst
    │       ├── FAQ.rst
    │       ├── getting_started.rst
    │       ├── installation.rst
    │       └── license.rst
    ├── examples/
    │   └── khavee.py
    ├── notebooks/
    │   ├── clean_dict.ipynb
    │   ├── convert_thai2rom_to_onnx.ipynb
    │   ├── create_words.ipynb
    │   ├── test_aksonhan.ipynb
    │   ├── test_chat.ipynb
    │   ├── test_el.ipynb
    │   ├── test_gzip_classify.ipynb
    │   ├── test_tcc.ipynb
    │   ├── test_wangchanglm.ipynb
    │   ├── test_wsd.ipynb
    │   └── word_detokenize.ipynb
    ├── pythainlp/
    │   ├── __init__.py
    │   ├── __main__.py
    │   ├── ancient/
    │   │   ├── __init__.py
    │   │   ├── aksonhan.py
    │   │   └── currency.py
    │   ├── augment/
    │   │   ├── __init__.py
    │   │   ├── wordnet.py
    │   │   ├── lm/
    │   │   │   ├── __init__.py
    │   │   │   ├── fasttext.py
    │   │   │   ├── phayathaibert.py
    │   │   │   └── wangchanberta.py
    │   │   └── word2vec/
    │   │       ├── __init__.py
    │   │       ├── bpemb_wv.py
    │   │       ├── core.py
    │   │       ├── ltw2v.py
    │   │       └── thai2fit.py
    │   ├── benchmarks/
    │   │   ├── __init__.py
    │   │   └── word_tokenization.py
    │   ├── chat/
    │   │   ├── __init__.py
    │   │   └── core.py
    │   ├── classify/
    │   │   ├── __init__.py
    │   │   └── param_free.py
    │   ├── cli/
    │   │   ├── __init__.py
    │   │   ├── benchmark.py
    │   │   ├── data.py
    │   │   ├── misspell.py
    │   │   ├── soundex.py
    │   │   ├── tag.py
    │   │   └── tokenize.py
    │   ├── coref/
    │   │   ├── __init__.py
    │   │   ├── _fastcoref.py
    │   │   ├── core.py
    │   │   └── han_coref.py
    │   ├── corpus/
    │   │   ├── __init__.py
    │   │   ├── blackboard-cls_v1.0.crfsuite
    │   │   ├── common.py
    │   │   ├── core.py
    │   │   ├── corpus_license.md
    │   │   ├── countries_th.txt
    │   │   ├── default_db.json
    │   │   ├── icu.py
    │   │   ├── negations_th.txt
    │   │   ├── oscar.py
    │   │   ├── stopwords_th.txt
    │   │   ├── th_en_translit.py
    │   │   ├── thai2rom_loader_onnx.json
    │   │   ├── thailand_provinces_th.csv
    │   │   ├── tnc.py
    │   │   ├── ttc.py
    │   │   ├── util.py
    │   │   ├── volubilis.py
    │   │   ├── wikipedia.py
    │   │   └── wordnet.py
    │   ├── el/
    │   │   ├── __init__.py
    │   │   ├── _multiel.py
    │   │   └── core.py
    │   ├── generate/
    │   │   ├── __init__.py
    │   │   ├── core.py
    │   │   ├── thai2fit.py
    │   │   └── wangchanglm.py
    │   ├── khavee/
    │   │   ├── __init__.py
    │   │   └── core.py
    │   ├── lm/
    │   │   ├── __init__.py
    │   │   └── text_util.py
    │   ├── morpheme/
    │   │   ├── __init__.py
    │   │   ├── thaiwordcheck.py
    │   │   └── word_formation.py
    │   ├── parse/
    │   │   ├── __init__.py
    │   │   ├── core.py
    │   │   ├── esupar_engine.py
    │   │   ├── spacy_thai_engine.py
    │   │   ├── transformers_ud.py
    │   │   └── ud_goeswith.py
    │   ├── phayathaibert/
    │   │   ├── __init__.py
    │   │   └── core.py
    │   ├── soundex/
    │   │   ├── __init__.py
    │   │   ├── core.py
    │   │   ├── lk82.py
    │   │   ├── metasound.py
    │   │   ├── prayut_and_somchaip.py
    │   │   ├── sound.py
    │   │   └── udom83.py
    │   ├── spell/
    │   │   ├── __init__.py
    │   │   ├── core.py
    │   │   ├── phunspell.py
    │   │   ├── pn.py
    │   │   ├── symspellpy.py
    │   │   ├── tltk.py
    │   │   ├── wanchanberta_thai_grammarly.py
    │   │   └── words_spelling_correction.py
    │   ├── summarize/
    │   │   ├── __init__.py
    │   │   ├── core.py
    │   │   ├── freq.py
    │   │   ├── keybert.py
    │   │   └── mt5.py
    │   ├── tag/
    │   │   ├── __init__.py
    │   │   ├── _tag_perceptron.py
    │   │   ├── blackboard.py
    │   │   ├── chunk.py
    │   │   ├── crfchunk.py
    │   │   ├── locations.py
    │   │   ├── named_entity.py
    │   │   ├── orchid.py
    │   │   ├── perceptron.py
    │   │   ├── pos_tag.py
    │   │   ├── thai_nner.py
    │   │   ├── thainer.py
    │   │   ├── tltk.py
    │   │   ├── unigram.py
    │   │   └── wangchanberta_onnx.py
    │   ├── tokenize/
    │   │   ├── __init__.py
    │   │   ├── _utils.py
    │   │   ├── attacut.py
    │   │   ├── budoux.py
    │   │   ├── core.py
    │   │   ├── crfcut.py
    │   │   ├── deepcut.py
    │   │   ├── etcc.py
    │   │   ├── han_solo.py
    │   │   ├── longest.py
    │   │   ├── multi_cut.py
    │   │   ├── nercut.py
    │   │   ├── newmm.py
    │   │   ├── nlpo3.py
    │   │   ├── oskut.py
    │   │   ├── pyicu.py
    │   │   ├── sefr_cut.py
    │   │   ├── ssg.py
    │   │   ├── tcc.py
    │   │   ├── tcc_p.py
    │   │   ├── thaisumcut.py
    │   │   ├── tltk.py
    │   │   └── wtsplit.py
    │   ├── tools/
    │   │   ├── __init__.py
    │   │   ├── core.py
    │   │   ├── misspell.py
    │   │   └── path.py
    │   ├── translate/
    │   │   ├── __init__.py
    │   │   ├── core.py
    │   │   ├── en_th.py
    │   │   ├── small100.py
    │   │   ├── th_fr.py
    │   │   ├── tokenization_small100.py
    │   │   ├── word2word_translate.py
    │   │   └── zh_th.py
    │   ├── transliterate/
    │   │   ├── __init__.py
    │   │   ├── core.py
    │   │   ├── ipa.py
    │   │   ├── iso_11940.py
    │   │   ├── lookup.py
    │   │   ├── pyicu.py
    │   │   ├── royin.py
    │   │   ├── spoonerism.py
    │   │   ├── thai2rom.py
    │   │   ├── thai2rom_onnx.py
    │   │   ├── thaig2p.py
    │   │   ├── thaig2p_v2.py
    │   │   ├── tltk.py
    │   │   ├── umt5_thaig2p.py
    │   │   ├── w2p.py
    │   │   └── wunsen.py
    │   ├── ulmfit/
    │   │   ├── __init__.py
    │   │   ├── core.py
    │   │   ├── preprocess.py
    │   │   └── tokenizer.py
    │   ├── util/
    │   │   ├── __init__.py
    │   │   ├── abbreviation.py
    │   │   ├── collate.py
    │   │   ├── date.py
    │   │   ├── digitconv.py
    │   │   ├── encoding.py
    │   │   ├── keyboard.py
    │   │   ├── keywords.py
    │   │   ├── lcs.py
    │   │   ├── morse.py
    │   │   ├── normalize.py
    │   │   ├── numtoword.py
    │   │   ├── phoneme.py
    │   │   ├── pronounce.py
    │   │   ├── remove_trailing_repeat_consonants.py
    │   │   ├── spell_words.py
    │   │   ├── strftime.py
    │   │   ├── syllable.py
    │   │   ├── thai.py
    │   │   ├── thai_lunar_date.py
    │   │   ├── thaiwordcheck.py
    │   │   ├── time.py
    │   │   ├── trie.py
    │   │   └── wordtonum.py
    │   ├── wangchanberta/
    │   │   ├── __init__.py
    │   │   └── core.py
    │   ├── word_vector/
    │   │   ├── __init__.py
    │   │   └── core.py
    │   └── wsd/
    │       ├── __init__.py
    │       └── core.py
    ├── tests/
    │   ├── README.md
    │   ├── __init__.py
    │   ├── compact/
    │   │   ├── __init__.py
    │   │   ├── test_cli.py
    │   │   ├── testc_parse.py
    │   │   ├── testc_tokenize.py
    │   │   ├── testc_tools.py
    │   │   ├── testc_transliterate.py
    │   │   └── testc_util.py
    │   ├── core/
    │   │   ├── __init__.py
    │   │   ├── test_ancient.py
    │   │   ├── test_cli.py
    │   │   ├── test_corpus.py
    │   │   ├── test_generate.py
    │   │   ├── test_khavee.py
    │   │   ├── test_lm.py
    │   │   ├── test_morpheme.py
    │   │   ├── test_soundex.py
    │   │   ├── test_spell.py
    │   │   ├── test_tag.py
    │   │   ├── test_tokenize.py
    │   │   ├── test_tools.py
    │   │   ├── test_transliterate.py
    │   │   └── test_util.py
    │   ├── data/
    │   │   ├── eval-details-input.json
    │   │   ├── eval-input.yml
    │   │   ├── input.txt
    │   │   ├── sentences.yml
    │   │   ├── test.txt
    │   │   ├── text-misspelled-r0.05-seed1.txt
    │   │   └── text.txt
    │   └── extra/
    │       ├── __init__.py
    │       ├── testx_augment.py
    │       ├── testx_benchmarks.py
    │       ├── testx_classify.py
    │       ├── testx_cli.py
    │       ├── testx_coref.py
    │       ├── testx_corpus.py
    │       ├── testx_el.py
    │       ├── testx_generate.py
    │       ├── testx_parse.py
    │       ├── testx_soundex.py
    │       ├── testx_spell.py
    │       ├── testx_summarize.py
    │       ├── testx_tag.py
    │       ├── testx_tokenize.py
    │       ├── testx_translate.py
    │       ├── testx_transliterate.py
    │       ├── testx_ulmfit.py
    │       ├── testx_util.py
    │       ├── testx_wangchanberta.py
    │       ├── testx_word_vector.py
    │       └── testx_wsd.py
    └── .github/
        ├── dependabot.yml
        ├── pull_request_template.md
        ├── ISSUE_TEMPLATE/
        │   ├── config.yml
        │   ├── feature_request.md
        │   └── issue_report.yml
        └── workflows/
            ├── codeql-analysis.yml
            ├── deploy-docs.yml
            ├── greetings.yml
            ├── lint.yml
            ├── pypi-publish.yml
            ├── pypi-test.yml
            ├── stale.yml
            └── unittest.yml