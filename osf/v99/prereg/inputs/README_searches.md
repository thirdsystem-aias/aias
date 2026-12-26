# Where the searches come from

`prereg/searches_v0_99.csv` holds 384 US searches from the Shopping Queries Dataset of Amazon (github.com/amazon-science/esci-data, files `shopping_queries_dataset_examples.parquet`, SHA-256 `4a735b693b4a424a6fc67f5be6e4c811495c488bbf66d02a602d308b2744263a`, and `shopping_queries_dataset_sources.csv`, SHA-256 `a5fed8ecc016443de40bf3c63098f0e3f23bbe4daa4236f1c38b8c3184778c50`), downloaded on December 25, 2026.

- **License:** Apache License 2.0, in `LICENSE_Apache-2.0.txt`. Notice of the source: `NOTICE_esci-data.txt`.
- **What was changed:** 384 searches were picked. Their words weren't changed. The columns `category`, `place` and `kind` were added here, and `query_id` is Amazon's number of the search. In the questions, a full stop or a comma at the end of a search is dropped and a fixed sentence follows.
- **Paper:** Reddy, C. K., Màrquez, L., Valero, F., Rao, N., Zaragoza, H., Bandyopadhyay, S., Biswas, A., Xing, A., & Subbian, K. (2022). Shopping queries dataset: A large-scale ESCI benchmark for improving product search. arXiv:2206.06588.
- **Personal data:** the file holds no user number. A program looked in the 775 usable searches for addresses, web links, long numbers and family words, and an AI read all of them. None names or describes a person that anybody could find. The other searches that were read are listed by number only, without their text.

Amazon had no part in this study and doesn't endorse it.
