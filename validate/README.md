# validate

`validate_eval.py`: separately implemented check of results/eval. It does not import compare_mt or the study code; BLEU is reimplemented from the compare-mt 0.2.10 corpus definition. Usage: `validate_eval.py [eval_dir] [output.json]`. It also plants 9 corruptions and confirms each is rejected.
