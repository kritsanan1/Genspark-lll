================================================
# -*- coding: utf-8 -*-
# SPDX-FileCopyrightText: 2016-2025 PyThaiNLP Project
# SPDX-FileType: SOURCE
# SPDX-License-Identifier: Apache-2.0
try:
    from tltk.nlp import g2p, th2ipa, th2roman
except ImportError:
    raise ImportError("Not found tltk! Please install tltk by pip install tltk")