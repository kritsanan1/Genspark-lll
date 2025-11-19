├── CITATION.cff
    ├── CODE_OF_CONDUCT.md
    ├── CODE_OWNERS.rst
    ├── CONTRIBUTING.md
    ├── Dockerfile
    ├── hubconf.py
    ├── LICENSE.txt
    ├── Makefile
    ├── MANIFEST.in
    ├── pyproject.toml
    ├── requirements.dev.txt
    ├── requirements.ja.txt
    ├── requirements.notebooks.txt
    ├── requirements.txt
    ├── run_bash_tests.sh
    ├── setup.cfg
    ├── setup.py
    ├── .cardboardlint.yml
    ├── .dockerignore
    ├── .pre-commit-config.yaml
    ├── .pylintrc
    ├── .readthedocs.yml
    ├── dockerfiles/
    │   └── Dockerfile.dev
    ├── docs/
    │   ├── README.md
    │   ├── Makefile
    │   ├── requirements.txt
    │   └── source/
    │       ├── conf.py
    │       ├── configuration.md
    │       ├── contributing.md
    │       ├── docker_images.md
    │       ├── faq.md
    │       ├── finetuning.md
    │       ├── formatting_your_dataset.md
    │       ├── implementing_a_new_language_frontend.md
    │       ├── implementing_a_new_model.md
    │       ├── index.md
    │       ├── inference.md
    │       ├── installation.md
    │       ├── make.bat
    │       ├── marytts.md
    │       ├── training_a_model.md
    │       ├── tts_datasets.md
    │       ├── tutorial_for_nervous_beginners.md
    │       ├── what_makes_a_good_dataset.md
    │       ├── _templates/
    │       │   └── page.html
    │       ├── main_classes/
    │       │   ├── audio_processor.md
    │       │   ├── dataset.md
    │       │   ├── gan.md
    │       │   ├── model_api.md
    │       │   ├── speaker_manager.md
    │       │   └── trainer_api.md
    │       └── models/
    │           ├── bark.md
    │           ├── forward_tts.md
    │           ├── glow_tts.md
    │           ├── overflow.md
    │           ├── tacotron1-2.md
    │           ├── tortoise.md
    │           ├── vits.md
    │           └── xtts.md
    ├── notebooks/
    │   ├── ExtractTTSpectrogram.ipynb
    │   ├── PlotUmapLibriTTS.ipynb
    │   ├── TestAttention.ipynb
    │   ├── Tortoise.ipynb
    │   ├── Tutorial_1_use-pretrained-TTS.ipynb
    │   ├── Tutorial_2_train_your_first_TTS_model.ipynb
    │   └── dataset_analysis/
    │       ├── README.md
    │       ├── analyze.py
    │       ├── AnalyzeDataset.ipynb
    │       ├── CheckDatasetSNR.ipynb
    │       ├── CheckSpectrograms.ipynb
    │       └── PhonemeCoverage.ipynb
    ├── recipes/
    │   ├── README.md
    │   ├── bel-alex73/
    │   │   ├── README.md
    │   │   ├── choose_speaker.ipynb
    │   │   ├── docker-prepare-start.sh
    │   │   ├── dump_config.py
    │   │   ├── train_glowtts.py
    │   │   ├── train_hifigan.py
    │   │   └── docker-prepare/
    │   │       ├── Dockerfile
    │   │       └── runtime.sh
    │   ├── blizzard2013/
    │   │   ├── README.md
    │   │   ├── tacotron1-Capacitron/
    │   │   │   └── train_capacitron_t1.py
    │   │   └── tacotron2-Capacitron/
    │   │       └── train_capacitron_t2.py
    │   ├── kokoro/
    │   │   └── tacotron2-DDC/
    │   │       ├── run.sh
    │   │       └── tacotron2-DDC.json
    │   ├── ljspeech/
    │   │   ├── README.md
    │   │   ├── download_ljspeech.sh
    │   │   ├── align_tts/
    │   │   │   └── train_aligntts.py
    │   │   ├── delightful_tts/
    │   │   │   └── train_delightful_tts.py
    │   │   ├── fast_pitch/
    │   │   │   └── train_fast_pitch.py
    │   │   ├── fast_speech/
    │   │   │   └── train_fast_speech.py
    │   │   ├── fastspeech2/
    │   │   │   └── train_fastspeech2.py
    │   │   ├── glow_tts/
    │   │   │   └── train_glowtts.py
    │   │   ├── hifigan/
    │   │   │   └── train_hifigan.py
    │   │   ├── multiband_melgan/
    │   │   │   └── train_multiband_melgan.py
    │   │   ├── neuralhmm_tts/
    │   │   │   └── train_neuralhmmtts.py
    │   │   ├── overflow/
    │   │   │   ├── lj_parameters.pt
    │   │   │   └── train_overflow.py
    │   │   ├── speedy_speech/
    │   │   │   └── train_speedy_speech.py
    │   │   ├── tacotron2-Capacitron/
    │   │   │   └── train_capacitron_t2.py
    │   │   ├── tacotron2-DCA/
    │   │   │   └── train_tacotron_dca.py
    │   │   ├── tacotron2-DDC/
    │   │   │   └── train_tacotron_ddc.py
    │   │   ├── univnet/
    │   │   │   └── train.py
    │   │   ├── vits_tts/
    │   │   │   └── train_vits.py
    │   │   ├── wavegrad/
    │   │   │   └── train_wavegrad.py
    │   │   ├── wavernn/
    │   │   │   └── train_wavernn.py
    │   │   ├── xtts_v1/
    │   │   │   └── train_gpt_xtts.py
    │   │   └── xtts_v2/
    │   │       └── train_gpt_xtts.py
    │   ├── multilingual/
    │   │   ├── cml_yourtts/
    │   │   │   └── train_yourtts.py
    │   │   └── vits_tts/
    │   │       ├── train_vits_tts.py
    │   │       └── train_vits_tts_phonemes.py
    │   ├── thorsten_DE/
    │   │   ├── README.md
    │   │   ├── download_thorsten_DE.sh
    │   │   ├── align_tts/
    │   │   │   └── train_aligntts.py
    │   │   ├── glow_tts/
    │   │   │   └── train_glowtts.py
    │   │   ├── hifigan/
    │   │   │   └── train_hifigan.py
    │   │   ├── multiband_melgan/
    │   │   │   └── train_multiband_melgan.py
    │   │   ├── speedy_speech/
    │   │   │   └── train_speedy_speech.py
    │   │   ├── tacotron2-DDC/
    │   │   │   └── train_tacotron_ddc.py
    │   │   ├── univnet/
    │   │   │   └── train_univnet.py
    │   │   ├── vits_tts/
    │   │   │   └── train_vits.py
    │   │   ├── wavegrad/
    │   │   │   └── train_wavegrad.py
    │   │   └── wavernn/
    │   │       └── train_wavernn.py
    │   └── vctk/
    │       ├── download_vctk.sh
    │       ├── delightful_tts/
    │       │   └── train_delightful_tts.py
    │       ├── fast_pitch/
    │       │   └── train_fast_pitch.py
    │       ├── fast_speech/
    │       │   └── train_fast_speech.py
    │       ├── glow_tts/
    │       │   └── train_glow_tts.py
    │       ├── resnet_speaker_encoder/
    │       │   └── train_encoder.py
    │       ├── speedy_speech/
    │       │   └── train_speedy_speech.py
    │       ├── tacotron-DDC/
    │       │   └── train_tacotron-DDC.py
    │       ├── tacotron2/
    │       │   └── train_tacotron2.py
    │       ├── tacotron2-DDC/
    │       │   └── train_tacotron2-ddc.py
    │       ├── vits/
    │       │   └── train_vits.py
    │       └── yourtts/
    │           └── train_yourtts.py
    ├── scripts/
    │   └── sync_readme.py
    ├── tests/
    │   ├── __init__.py
    │   ├── aux_tests/
    │   │   ├── __init__.py
    │   │   ├── test_audio_processor.py
    │   │   ├── test_embedding_manager.py
    │   │   ├── test_extract_tts_spectrograms.py
    │   │   ├── test_find_unique_phonemes.py
    │   │   ├── test_numpy_transforms.py
    │   │   ├── test_readme.py
    │   │   ├── test_speaker_encoder.py
    │   │   ├── test_speaker_encoder_train.py
    │   │   ├── test_speaker_manager.py
    │   │   └── test_stft_torch.py
    │   ├── bash_tests/
    │   │   ├── test_compute_statistics.sh
    │   │   └── test_demo_server.sh
    │   ├── data/
    │   │   └── ljspeech/
    │   │       ├── metadata.csv
    │   │       ├── metadata_flac.csv
    │   │       ├── metadata_mp3.csv
    │   │       ├── metadata_wav.csv
    │   │       ├── f0_cache/
    │   │       │   └── pitch_stats.npy
    │   │       └── wavs/
    │   │           ├── LJ001-0002.npy
    │   │           ├── LJ001-0008.npy
    │   │           └── LJ001-0013.npy
    │   ├── data_tests/
    │   │   ├── __init__.py
    │   │   ├── test_dataset_formatters.py
    │   │   ├── test_loader.py
    │   │   └── test_samplers.py
    │   ├── inference_tests/
    │   │   ├── __init__.py
    │   │   ├── test_synthesize.py
    │   │   └── test_synthesizer.py
    │   ├── inputs/
    │   │   ├── common_voice.tsv
    │   │   ├── dummy_model_config.json
    │   │   ├── language_ids.json
    │   │   ├── scale_stats.npy
    │   │   ├── server_config.json
    │   │   ├── test_align_tts.json
    │   │   ├── test_config.json
    │   │   ├── test_glow_tts.json
    │   │   ├── test_speaker_encoder_config.json
    │   │   ├── test_speedy_speech.json
    │   │   ├── test_tacotron2_config.json
    │   │   ├── test_tacotron_bd_config.json
    │   │   ├── test_tacotron_config.json
    │   │   ├── test_vocoder_audio_config.json
    │   │   ├── test_vocoder_multiband_melgan_config.json
    │   │   ├── test_vocoder_wavegrad.json
    │   │   └── test_vocoder_wavernn_config.json
    │   ├── text_tests/
    │   │   ├── __init__.py
    │   │   ├── test_belarusian_phonemizer.py
    │   │   ├── test_characters.py
    │   │   ├── test_japanese_phonemizer.py
    │   │   ├── test_korean_phonemizer.py
    │   │   ├── test_phonemizer.py
    │   │   ├── test_punctuation.py
    │   │   ├── test_text_cleaners.py
    │   │   └── test_tokenizer.py
    │   ├── tts_tests/
    │   │   ├── __init__.py
    │   │   ├── test_helpers.py
    │   │   ├── test_losses.py
    │   │   ├── test_neuralhmm_tts_train.py
    │   │   ├── test_overflow.py
    │   │   ├── test_overflow_train.py
    │   │   ├── test_speedy_speech_train.py
    │   │   ├── test_tacotron2_d-vectors_train.py
    │   │   ├── test_tacotron2_model.py
    │   │   ├── test_tacotron2_speaker_emb_train.py
    │   │   ├── test_tacotron2_train.py
    │   │   ├── test_tacotron_layers.py
    │   │   ├── test_tacotron_model.py
    │   │   ├── test_tacotron_train.py
    │   │   ├── test_vits.py
    │   │   ├── test_vits_d-vectors_train.py
    │   │   ├── test_vits_multilingual_speaker_emb_train.py
    │   │   ├── test_vits_multilingual_train-d_vectors.py
    │   │   ├── test_vits_speaker_emb_train.py
    │   │   └── test_vits_train.py
    │   ├── tts_tests2/
    │   │   ├── __init__.py
    │   │   ├── test_align_tts_train.py
    │   │   ├── test_delightful_tts_d-vectors_train.py
    │   │   ├── test_delightful_tts_emb_spk.py
    │   │   ├── test_delightful_tts_layers.py
    │   │   ├── test_delightful_tts_train.py
    │   │   ├── test_fast_pitch_speaker_emb_train.py
    │   │   ├── test_fast_pitch_train.py
    │   │   ├── test_fastspeech_2_speaker_emb_train.py
    │   │   ├── test_fastspeech_2_train.py
    │   │   ├── test_feed_forward_layers.py
    │   │   ├── test_forward_tts.py
    │   │   ├── test_glow_tts.py
    │   │   ├── test_glow_tts_d-vectors_train.py
    │   │   ├── test_glow_tts_speaker_emb_train.py
    │   │   └── test_glow_tts_train.py
    │   ├── vc_tests/
    │   │   ├── __init__.py
    │   │   └── test_freevc.py
    │   ├── vocoder_tests/
    │   │   ├── __init__.py
    │   │   ├── test_fullband_melgan_train.py
    │   │   ├── test_hifigan_train.py
    │   │   ├── test_melgan_train.py
    │   │   ├── test_multiband_melgan_train.py
    │   │   ├── test_parallel_wavegan_train.py
    │   │   ├── test_vocoder_gan_datasets.py
    │   │   ├── test_vocoder_losses.py
    │   │   ├── test_vocoder_melgan_discriminator.py
    │   │   ├── test_vocoder_melgan_generator.py
    │   │   ├── test_vocoder_parallel_wavegan_discriminator.py
    │   │   ├── test_vocoder_parallel_wavegan_generator.py
    │   │   ├── test_vocoder_pqmf.py
    │   │   ├── test_vocoder_rwd.py
    │   │   ├── test_vocoder_wavernn.py
    │   │   ├── test_vocoder_wavernn_datasets.py
    │   │   ├── test_wavegrad.py
    │   │   ├── test_wavegrad_layers.py
    │   │   ├── test_wavegrad_train.py
    │   │   └── test_wavernn_train.py
    │   ├── xtts_tests/
    │   │   ├── test_xtts_gpt_train.py
    │   │   └── test_xtts_v2-0_gpt_train.py
    │   └── zoo_tests/
    │       ├── __init__.py
    │       └── test_models.py
    ├── TTS/
    │   ├── __init__.py
    │   ├── api.py
    │   ├── model.py
    │   ├── VERSION
    │   ├── .models.json
    │   ├── config/
    │   │   ├── __init__.py
    │   │   └── shared_configs.py
    │   ├── demos/
    │   │   └── xtts_ft_demo/
    │   │       ├── requirements.txt
    │   │       ├── xtts_demo.py
    │   │       └── utils/
    │   │           ├── formatter.py
    │   │           └── gpt_train.py
    │   ├── encoder/
    │   │   ├── README.md
    │   │   ├── __init__.py
    │   │   ├── dataset.py
    │   │   ├── losses.py
    │   │   ├── requirements.txt
    │   │   ├── configs/
    │   │   │   ├── base_encoder_config.py
    │   │   │   ├── emotion_encoder_config.py
    │   │   │   └── speaker_encoder_config.py
    │   │   ├── models/
    │   │   │   ├── base_encoder.py
    │   │   │   ├── lstm.py
    │   │   │   └── resnet.py
    │   │   └── utils/
    │   │       ├── __init__.py
    │   │       ├── generic_utils.py
    │   │       ├── prepare_voxceleb.py
    │   │       ├── training.py
    │   │       └── visual.py
    │   ├── server/
    │   │   ├── README.md
    │   │   ├── __init__.py
    │   │   ├── conf.json
    │   │   ├── server.py
    │   │   └── templates/
    │   │       ├── details.html
    │   │       └── index.html
    │   ├── tts/
    │   │   ├── __init__.py
    │   │   ├── configs/
    │   │   │   ├── __init__.py
    │   │   │   ├── align_tts_config.py
    │   │   │   ├── bark_config.py
    │   │   │   ├── delightful_tts_config.py
    │   │   │   ├── fast_pitch_config.py
    │   │   │   ├── fast_speech_config.py
    │   │   │   ├── fastspeech2_config.py
    │   │   │   ├── glow_tts_config.py
    │   │   │   ├── neuralhmm_tts_config.py
    │   │   │   ├── overflow_config.py
    │   │   │   ├── shared_configs.py
    │   │   │   ├── speedy_speech_config.py
    │   │   │   ├── tacotron2_config.py
    │   │   │   ├── tacotron_config.py
    │   │   │   ├── tortoise_config.py
    │   │   │   ├── vits_config.py
    │   │   │   └── xtts_config.py
    │   │   ├── datasets/
    │   │   │   ├── __init__.py
    │   │   │   ├── dataset.py
    │   │   │   └── formatters.py
    │   │   ├── layers/
    │   │   │   ├── __init__.py
    │   │   │   ├── losses.py
    │   │   │   ├── align_tts/
    │   │   │   │   ├── __init__.py
    │   │   │   │   ├── duration_predictor.py
    │   │   │   │   └── mdn.py
    │   │   │   ├── bark/
    │   │   │   │   ├── __init__.py
    │   │   │   │   ├── inference_funcs.py
    │   │   │   │   ├── load_model.py
    │   │   │   │   ├── model.py
    │   │   │   │   ├── model_fine.py
    │   │   │   │   └── hubert/
    │   │   │   │       ├── __init__.py
    │   │   │   │       ├── hubert_manager.py
    │   │   │   │       ├── kmeans_hubert.py
    │   │   │   │       └── tokenizer.py
    │   │   │   ├── delightful_tts/
    │   │   │   │   ├── __init__.py
    │   │   │   │   ├── acoustic_model.py
    │   │   │   │   ├── conformer.py
    │   │   │   │   ├── conv_layers.py
    │   │   │   │   ├── encoders.py
    │   │   │   │   ├── energy_adaptor.py
    │   │   │   │   ├── kernel_predictor.py
    │   │   │   │   ├── networks.py
    │   │   │   │   ├── phoneme_prosody_predictor.py
    │   │   │   │   ├── pitch_adaptor.py
    │   │   │   │   └── variance_predictor.py
    │   │   │   ├── feed_forward/
    │   │   │   │   ├── __init__.py
    │   │   │   │   ├── decoder.py
    │   │   │   │   ├── duration_predictor.py
    │   │   │   │   └── encoder.py
    │   │   │   ├── generic/
    │   │   │   │   ├── __init__.py
    │   │   │   │   ├── aligner.py
    │   │   │   │   ├── gated_conv.py
    │   │   │   │   ├── normalization.py
    │   │   │   │   ├── pos_encoding.py
    │   │   │   │   ├── res_conv_bn.py
    │   │   │   │   ├── time_depth_sep_conv.py
    │   │   │   │   ├── transformer.py
    │   │   │   │   └── wavenet.py
    │   │   │   ├── glow_tts/
    │   │   │   │   ├── __init__.py
    │   │   │   │   ├── decoder.py
    │   │   │   │   ├── duration_predictor.py
    │   │   │   │   ├── encoder.py
    │   │   │   │   ├── glow.py
    │   │   │   │   └── transformer.py
    │   │   │   ├── overflow/
    │   │   │   │   ├── __init__.py
    │   │   │   │   ├── common_layers.py
    │   │   │   │   ├── decoder.py
    │   │   │   │   ├── neural_hmm.py
    │   │   │   │   └── plotting_utils.py
    │   │   │   ├── tacotron/
    │   │   │   │   ├── __init__.py
    │   │   │   │   ├── attentions.py
    │   │   │   │   ├── capacitron_layers.py
    │   │   │   │   ├── common_layers.py
    │   │   │   │   ├── gst_layers.py
    │   │   │   │   ├── tacotron.py
    │   │   │   │   └── tacotron2.py
    │   │   │   ├── tortoise/
    │   │   │   │   ├── arch_utils.py
    │   │   │   │   ├── audio_utils.py
    │   │   │   │   ├── autoregressive.py
    │   │   │   │   ├── classifier.py
    │   │   │   │   ├── clvp.py
    │   │   │   │   ├── diffusion.py
    │   │   │   │   ├── diffusion_decoder.py
    │   │   │   │   ├── random_latent_generator.py
    │   │   │   │   ├── tokenizer.py
    │   │   │   │   ├── transformer.py
    │   │   │   │   ├── utils.py
    │   │   │   │   ├── vocoder.py
    │   │   │   │   ├── wav2vec_alignment.py
    │   │   │   │   └── xtransformers.py
    │   │   │   ├── vits/
    │   │   │   │   ├── discriminator.py
    │   │   │   │   ├── networks.py
    │   │   │   │   ├── stochastic_duration_predictor.py
    │   │   │   │   └── transforms.py
    │   │   │   └── xtts/
    │   │   │       ├── dvae.py
    │   │   │       ├── gpt.py
    │   │   │       ├── gpt_inference.py
    │   │   │       ├── hifigan_decoder.py
    │   │   │       ├── latent_encoder.py
    │   │   │       ├── perceiver_encoder.py
    │   │   │       ├── stream_generator.py
    │   │   │       ├── tokenizer.py
    │   │   │       ├── xtts_manager.py
    │   │   │       └── trainer/
    │   │   │           ├── dataset.py
    │   │   │           └── gpt_trainer.py
    │   │   ├── models/
    │   │   │   ├── __init__.py
    │   │   │   ├── align_tts.py
    │   │   │   ├── bark.py
    │   │   │   ├── base_tacotron.py
    │   │   │   ├── base_tts.py
    │   │   │   ├── forward_tts.py
    │   │   │   ├── glow_tts.py
    │   │   │   ├── neuralhmm_tts.py
    │   │   │   ├── overflow.py
    │   │   │   ├── tacotron.py
    │   │   │   ├── tacotron2.py
    │   │   │   ├── tortoise.py
    │   │   │   └── xtts.py
    │   │   └── utils/
    │   │       ├── __init__.py
    │   │       ├── data.py
    │   │       ├── fairseq.py
    │   │       ├── helpers.py
    │   │       ├── languages.py
    │   │       ├── managers.py
    │   │       ├── measures.py
    │   │       ├── speakers.py
    │   │       ├── ssim.py
    │   │       ├── synthesis.py
    │   │       ├── visual.py
    │   │       ├── assets/
    │   │       │   └── tortoise/
    │   │       │       └── tokenizer.json
    │   │       ├── monotonic_align/
    │   │       │   ├── __init__.py
    │   │       │   ├── core.pyx
    │   │       │   └── setup.py
    │   │       └── text/
    │   │           ├── __init__.py
    │   │           ├── characters.py
    │   │           ├── cleaners.py
    │   │           ├── cmudict.py
    │   │           ├── punctuation.py
    │   │           ├── tokenizer.py
    │   │           ├── bangla/
    │   │           │   ├── __init__.py
    │   │           │   └── phonemizer.py
    │   │           ├── belarusian/
    │   │           │   ├── __init__.py
    │   │           │   └── phonemizer.py
    │   │           ├── chinese_mandarin/
    │   │           │   ├── __init__.py
    │   │           │   ├── numbers.py
    │   │           │   ├── phonemizer.py
    │   │           │   └── pinyinToPhonemes.py
    │   │           ├── english/
    │   │           │   ├── __init__.py
    │   │           │   ├── abbreviations.py
    │   │           │   ├── number_norm.py
    │   │           │   └── time_norm.py
    │   │           ├── french/
    │   │           │   ├── __init__.py
    │   │           │   └── abbreviations.py
    │   │           ├── japanese/
    │   │           │   ├── __init__.py
    │   │           │   └── phonemizer.py
    │   │           ├── korean/
    │   │           │   ├── __init__.py
    │   │           │   ├── ko_dictionary.py
    │   │           │   ├── korean.py
    │   │           │   └── phonemizer.py
    │   │           └── phonemizers/
    │   │               ├── __init__.py
    │   │               ├── bangla_phonemizer.py
    │   │               ├── base.py
    │   │               ├── belarusian_phonemizer.py
    │   │               ├── espeak_wrapper.py
    │   │               ├── gruut_wrapper.py
    │   │               ├── ja_jp_phonemizer.py
    │   │               ├── ko_kr_phonemizer.py
    │   │               ├── multi_phonemizer.py
    │   │               └── zh_cn_phonemizer.py
    │   ├── utils/
    │   │   ├── __init__.py
    │   │   ├── callbacks.py
    │   │   ├── capacitron_optimizer.py
    │   │   ├── distribute.py
    │   │   ├── download.py
    │   │   ├── downloaders.py
    │   │   ├── generic_utils.py
    │   │   ├── io.py
    │   │   ├── manage.py
    │   │   ├── radam.py
    │   │   ├── samplers.py
    │   │   ├── synthesizer.py
    │   │   ├── training.py
    │   │   ├── vad.py
    │   │   └── audio/
    │   │       ├── __init__.py
    │   │       ├── numpy_transforms.py
    │   │       ├── processor.py
    │   │       └── torch_transforms.py
    │   ├── vc/
    │   │   ├── configs/
    │   │   │   ├── __init__.py
    │   │   │   ├── freevc_config.py
    │   │   │   └── shared_configs.py
    │   │   ├── models/
    │   │   │   ├── __init__.py
    │   │   │   ├── base_vc.py
    │   │   │   └── freevc.py
    │   │   └── modules/
    │   │       ├── __init__.py
    │   │       └── freevc/
    │   │           ├── __init__.py
    │   │           ├── commons.py
    │   │           ├── mel_processing.py
    │   │           ├── modules.py
    │   │           ├── speaker_encoder/
    │   │           │   ├── __init__.py
    │   │           │   ├── audio.py
    │   │           │   ├── hparams.py
    │   │           │   └── speaker_encoder.py
    │   │           └── wavlm/
    │   │               ├── __init__.py
    │   │               ├── config.json
    │   │               ├── modules.py
    │   │               └── wavlm.py
    │   └── vocoder/
    │       ├── README.md
    │       ├── __init__.py
    │       ├── configs/
    │       │   ├── __init__.py
    │       │   ├── fullband_melgan_config.py
    │       │   ├── hifigan_config.py
    │       │   ├── melgan_config.py
    │       │   ├── multiband_melgan_config.py
    │       │   ├── parallel_wavegan_config.py
    │       │   ├── shared_configs.py
    │       │   ├── univnet_config.py
    │       │   ├── wavegrad_config.py
    │       │   └── wavernn_config.py
    │       ├── datasets/
    │       │   ├── __init__.py
    │       │   ├── gan_dataset.py
    │       │   ├── preprocess.py
    │       │   ├── wavegrad_dataset.py
    │       │   └── wavernn_dataset.py
    │       ├── layers/
    │       │   ├── __init__.py
    │       │   ├── hifigan.py
    │       │   ├── losses.py
    │       │   ├── lvc_block.py
    │       │   ├── melgan.py
    │       │   ├── parallel_wavegan.py
    │       │   ├── pqmf.py
    │       │   ├── qmf.dat
    │       │   ├── upsample.py
    │       │   └── wavegrad.py
    │       ├── models/
    │       │   ├── __init__.py
    │       │   ├── base_vocoder.py
    │       │   ├── fullband_melgan_generator.py
    │       │   ├── gan.py
    │       │   ├── hifigan_discriminator.py
    │       │   ├── hifigan_generator.py
    │       │   ├── melgan_discriminator.py
    │       │   ├── melgan_generator.py
    │       │   ├── melgan_multiscale_discriminator.py
    │       │   ├── multiband_melgan_generator.py
    │       │   ├── parallel_wavegan_discriminator.py
    │       │   ├── parallel_wavegan_generator.py
    │       │   ├── random_window_discriminator.py
    │       │   ├── univnet_discriminator.py
    │       │   ├── univnet_generator.py
    │       │   ├── wavegrad.py
    │       │   └── wavernn.py
    │       └── utils/
    │           ├── __init__.py
    │           ├── distribution.py
    │           └── generic_utils.py
    └── .github/
        ├── PR_TEMPLATE.md
        ├── stale.yml
        ├── ISSUE_TEMPLATE/
        │   ├── bug_report.yaml
        │   ├── config.yml
        │   └── feature_request.md
        └── workflows/
            ├── aux_tests.yml
            ├── data_tests.yml
            ├── docker.yaml
            ├── inference_tests.yml
            ├── pypi-release.yml
            ├── style_check.yml
            ├── text_tests.yml
            ├── tts_tests.yml
            ├── tts_tests2.yml
            ├── vocoder_tests.yml
            ├── xtts_tests.yml
            ├── zoo_tests0.yml
            ├── zoo_tests1.yml
            └── zoo_tests2.yml