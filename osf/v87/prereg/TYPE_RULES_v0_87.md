# How to label the types of v0.87 (for the separate reviewer)

Do this **first**. Don't open `types_v0_87.csv`, `make_types_v0_87.py`, any answer, any situation's wording, or anything on v1.37 before you finish.

1. Take `brands_blank_v0_87.csv`: 271 brands in 13 categories.
2. Give each brand the type a shopper would see: what it sells, to whom, at what price step. Use brand names and public facts.
3. Aim at three to five types a category, with at least three brands each.
4. A brand that fits no type, or whose type has fewer than three brands, gets its own type name and `in_test` = 0. The rest get 1.
5. Save as `types_second_v0_87.csv`, same columns and same order, and commit it before you open the first set.
