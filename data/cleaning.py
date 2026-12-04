import re
import pandas as pd


class DataCleaner:

    # ============================================================
    # EXISTING CLEANING METHODS
    # ============================================================

    def remove_duplicates(self, df):
        return df.drop_duplicates()

    def remove_missing_rows(self, df):
        return df.dropna()

    def fill_missing(self, df, value=0):
        return df.fillna(value)

    def trim_spaces(self, df):
        new_df = df.copy()

        for column in new_df.select_dtypes(include="object"):
            new_df[column] = (
                new_df[column]
                .astype(str)
                .str.strip()
            )

        return new_df

    def rename_columns(self, df):
        new_df = df.copy()

        new_df.columns = (
            new_df.columns
            .str.strip()
            .str.replace(" ", "_", regex=False)
        )

        return new_df

    def lowercase_columns(self, df):
        new_df = df.copy()

        new_df.columns = (
            new_df.columns.str.lower()
        )

        return new_df

    # ============================================================
    # CLEANING MODULE V2
    # ISSUE DETECTION
    # ============================================================

    def detect_missing_values(self, df):
        """
        Detect actual missing values in the dataset.
        """

        result = {}

        if df is None or df.empty:
            return result

        total_missing = int(
            df.isna().sum().sum()
        )

        columns = {}

        for column in df.columns:
            missing_count = int(
                df[column].isna().sum()
            )

            if missing_count > 0:
                columns[column] = missing_count

        result["total"] = total_missing
        result["columns"] = columns

        return result

    # ------------------------------------------------------------

    def detect_missing_markers(self, df):
        """
        Detect common values that may represent missing data.

        Examples:
        N/A
        NA
        NULL
        null
        None
        -
        ?
        Unknown
        """

        markers = {
            "",
            "na",
            "n/a",
            "nan",
            "null",
            "none",
            "-",
            "?",
            "unknown",
            "not available",
            "not applicable",
        }

        result = {}

        if df is None or df.empty:
            return result

        for column in df.select_dtypes(
            include=["object", "string"]
        ).columns:

            counts = {}

            values = (
                df[column]
                .dropna()
                .astype(str)
                .str.strip()
                .str.lower()
            )

            for value in values:
                if value in markers:
                    counts[value] = (
                        counts.get(value, 0) + 1
                    )

            if counts:
                result[column] = counts

        return result

    # ------------------------------------------------------------

    def detect_duplicates(self, df):
        """
        Detect exact duplicate rows.
        """

        if df is None or df.empty:
            return {
                "duplicate_rows": 0,
                "duplicate_percentage": 0.0,
            }

        duplicate_rows = int(
            df.duplicated().sum()
        )

        total_rows = len(df)

        percentage = (
            duplicate_rows / total_rows * 100
            if total_rows > 0
            else 0
        )

        return {
            "duplicate_rows": duplicate_rows,
            "duplicate_percentage": round(
                percentage,
                2
            ),
        }

    # ------------------------------------------------------------

    def detect_empty_columns(self, df):
        """
        Detect columns containing no usable values.
        """

        if df is None or df.empty:
            return []

        empty_columns = []

        for column in df.columns:

            non_missing = (
                df[column].notna().sum()
            )

            if non_missing == 0:
                empty_columns.append(column)

        return empty_columns

    # ------------------------------------------------------------

    def detect_constant_columns(self, df):
        """
        Detect columns containing only one unique value.
        """

        if df is None or df.empty:
            return []

        constant_columns = []

        for column in df.columns:

            unique_count = (
                df[column]
                .dropna()
                .nunique()
            )

            if unique_count <= 1:
                constant_columns.append(column)

        return constant_columns

    # ------------------------------------------------------------

    def detect_whitespace_issues(self, df):
        """
        Detect text values containing unnecessary
        leading or trailing whitespace.
        """

        result = {}

        if df is None or df.empty:
            return result

        for column in df.select_dtypes(
            include=["object", "string"]
        ).columns:

            values = df[column].dropna()

            issue_count = 0

            for value in values:

                text = str(value)

                if text != text.strip():
                    issue_count += 1

            if issue_count > 0:
                result[column] = issue_count

        return result

    def suggest_category_standardization(self, df):
        """
        Detect categorical/text variations that may represent
        the same value and generate standardization suggestions.

        This method DOES NOT modify the dataset.
        """

        result = {}

        if df is None or df.empty:
            return result

        text_columns = df.select_dtypes(
            include=["object", "string", "category"]
        ).columns

        for column in text_columns:

            values = (
                df[column]
                .dropna()
                .astype(str)
                .str.strip()
            )

            if values.empty:
                continue

            # Count original values
            value_counts = (
                values.value_counts()
            )

            # Map lowercase representation to
            # the different values found
            groups = {}

            for value in value_counts.index:

                normalized = (
                    value.lower()
                )

                groups.setdefault(
                    normalized,
                    []
                ).append(value)

            suggestions = []

            for normalized, variants in groups.items():

                # Only create a suggestion when
                # multiple representations exist.
                if len(variants) <= 1:
                    continue

                # Choose the most frequent representation
                standard_value = max(
                    variants,
                    key=lambda value:
                    value_counts[value]
                )

                for variant in variants:

                    if variant == standard_value:
                        continue

                    suggestions.append({
                        "from": variant,
                        "to": standard_value,
                        "count": int(
                            value_counts[variant]
                        ),
                        "reason": (
                            "Different capitalization "
                            "or formatting of the "
                            "same text value."
                        )
                    })

            if suggestions:
                result[column] = suggestions

        return result


    def suggest_semantic_category_mappings(self, df):
        """
        Suggest common semantic mappings for categorical values.

        Examples:
            M -> Male
            F -> Female
            Y -> Yes
            N -> No

        This method DOES NOT modify the dataset.
        """

        result = {}

        if df is None or df.empty:
            return result

        # Common, high-confidence mappings only.
        semantic_groups = {
            "gender": {
                "m": "Male",
                "f": "Female",
            },
            "yes_no": {
                "y": "Yes",
                "n": "No",
            },
            "boolean": {
                "true": True,
                "false": False,
            },
        }

        text_columns = df.select_dtypes(
            include=["object", "string", "category"]
        ).columns

        for column in text_columns:

            values = (
                df[column]
                .dropna()
                .astype(str)
                .str.strip()
            )

            if values.empty:
                continue

            column_name = str(column).lower()

            suggestions = []

            for value in values.unique():

                normalized = value.lower()

                # Gender-related columns
                if any(
                    word in column_name
                    for word in [
                        "gender",
                        "sex"
                    ]
                ):
                    if normalized in semantic_groups["gender"]:
                        suggestions.append({
                            "from": value,
                            "to": semantic_groups[
                                "gender"
                            ][normalized],
                            "count": int(
                                (values == value).sum()
                            ),
                            "reason": (
                                "Common gender "
                                "abbreviation."
                            )
                        })

                # Yes/No columns
                elif any(
                    word in column_name
                    for word in [
                        "status",
                        "active",
                        "approved",
                        "verified",
                        "available",
                        "response",
                        "answer"
                    ]
                ):
                    if normalized in semantic_groups[
                        "yes_no"
                    ]:
                        suggestions.append({
                            "from": value,
                            "to": semantic_groups[
                                "yes_no"
                            ][normalized],
                            "count": int(
                                (values == value).sum()
                            ),
                            "reason": (
                                "Common Yes/No "
                                "abbreviation."
                            )
                        })

            if suggestions:
                result[column] = suggestions

        return result


    def detect_potential_duplicates(self, df):
        """
        Detect potentially duplicated records without
        modifying or deleting any rows.

        Exact duplicates are reported separately from
        potential duplicates.
        """

        result = {
            "exact_duplicates": [],
            "potential_duplicates": [],
        }

        if df is None or df.empty:
            return result

        # Identify exact duplicate rows.
        duplicate_mask = df.duplicated(keep=False)

        for index in df.index[duplicate_mask]:
            result["exact_duplicates"].append({
                "row_index": int(
                    df.index.get_loc(index)
                ),
                "values": df.loc[index].to_dict(),
            })

        # Identify potential duplicates using
        # repeated values in likely identifier columns.
        identifier_keywords = [
            "email",
            "phone",
            "mobile",
            "customer_id",
            "client_id",
            "employee_id",
            "account_id",
        ]

        identifier_columns = [
            column
            for column in df.columns
            if any(
                keyword in str(column).lower()
                for keyword in identifier_keywords
            )
        ]

        for column in identifier_columns:

            normalized = (
                df[column]
                .astype("string")
                .str.strip()
                .str.lower()
            )

            # Exclude empty values because they do not
            # establish that two records are the same.
            valid_mask = (
                normalized.notna()
                & normalized.ne("")
            )

            repeated = normalized[
                valid_mask
            ].duplicated(keep=False)

            repeated_values = normalized[
                valid_mask
            ][repeated].unique()

            for value in repeated_values:

                positions = [
                    int(position)
                    for position, current_value
                    in enumerate(normalized.tolist())
                    if (
                        pd.notna(current_value)
                        and current_value == value
                    )
                ]

                # Exact duplicate rows have already
                # been reported separately.
                if len(positions) > 1:

                    result[
                        "potential_duplicates"
                    ].append({
                        "column": column,
                        "matching_value": str(value),
                        "row_indices": positions,
                        "reason": (
                            "Repeated identifier value; "
                            "review these records before "
                            "merging or deleting anything."
                        ),
                    })

        return result

    def detect_similar_names(
        self,
        df,
        threshold=0.85
        ):
        """
        Identify potentially similar names for review.

        Detects formatting differences and likely spelling
        variations. Does not modify the original dataframe.

        threshold:
            Similarity threshold from 0.0 to 1.0.
            Higher values require closer matches.
        """

        from difflib import SequenceMatcher

        result = {}

        if df is None or df.empty:
            return result

        if not 0 <= threshold <= 1:
            raise ValueError(
                "Threshold must be between 0 and 1."
            )

        # Only inspect columns whose names suggest
        # they contain people's or organizations' names.
        name_keywords = [
            "name",
            "customer",
            "client",
            "employee",
            "supplier",
            "vendor",
            "person",
            "contact",
        ]

        name_columns = [
            column
            for column in df.columns
            if any(
                keyword in str(column).lower()
                for keyword in name_keywords
            )
        ]

        for column in name_columns:

            values = df[column]

            # Keep original row positions and values.
            records = []

            for position, value in enumerate(values):

                if pd.isna(value):
                    continue

                original = str(value)

                # Normalize case and whitespace for comparison.
                normalized = " ".join(
                    original.casefold().split()
                )

                if not normalized:
                    continue

                records.append({
                    "position": position,
                    "original": original,
                    "normalized": normalized,
                })

            suggestions = []
            seen_pairs = set()

            for i in range(len(records)):

                for j in range(i + 1, len(records)):

                    first = records[i]
                    second = records[j]

                    # Ignore identical normalized names.
                    # These can be investigated separately
                    # through duplicate detection.
                    if (
                        first["normalized"]
                        == second["normalized"]
                    ):
                        continue

                    similarity = SequenceMatcher(
                        None,
                        first["normalized"],
                        second["normalized"],
                    ).ratio()

                    if similarity >= threshold:

                        pair = (
                            first["position"],
                            second["position"],
                        )

                        if pair in seen_pairs:
                            continue

                        seen_pairs.add(pair)

                        suggestions.append({
                            "row_indices": list(pair),
                            "first_value": first["original"],
                            "second_value": second["original"],
                            "similarity": round(
                                similarity,
                                3
                            ),
                            "reason": (
                                "Names are similar; "
                                "review before deciding "
                                "whether they represent "
                                "the same entity."
                            ),
                        })

            if suggestions:
                result[column] = suggestions

        return result

    def review_invalid_values(self, df):
        """
        Flag potentially invalid numeric values for review.

        This method does not modify the dataframe.

        Checks:
        - Negative ages and quantities
        - Negative prices and revenue
        - Percentages outside 0-100
        - Suspiciously high ages

        These are review rules, not universal truths.
        """

        result = {}

        if df is None or df.empty:
            return result

        # Column keywords and the review rules associated
        # with those types of fields.
        rules = {
            "age": {
                "negative": True,
                "maximum": 120,
            },
            "quantity": {
                "negative": True,
            },
            "price": {
                "negative": True,
            },
            "revenue": {
                "negative": True,
            },
            "amount": {
                "negative": True,
            },
            "salary": {
                "negative": True,
            },
            "discount": {
                "percentage": True,
            },
            "percentage": {
                "percentage": True,
            },
            "rate": {
                "percentage": True,
            },
        }

        for column in df.columns:

            column_name = str(column).lower()

            matching_rules = {}

            for keyword, rule in rules.items():
                if keyword in column_name:
                    matching_rules.update(rule)

            if not matching_rules:
                continue

            numeric_values = pd.to_numeric(
                df[column].astype("string").str.replace(
                    ",",
                    "",
                    regex=False
                ).str.replace(
                    "₦",
                    "",
                    regex=False
                ).str.replace(
                    "$",
                    "",
                    regex=False
                ).str.replace(
                    "£",
                    "",
                    regex=False
                ).str.replace(
                    "€",
                    "",
                    regex=False
                ),
                errors="coerce"
            )

            issues = []

            for position, value in enumerate(numeric_values):

                if pd.isna(value):
                    continue

                reasons = []

                if (
                    matching_rules.get("negative")
                    and value < 0
                ):
                    reasons.append(
                        "Negative value; verify whether "
                        "this is allowed."
                    )

                maximum = matching_rules.get("maximum")

                if maximum is not None and value > maximum:
                    reasons.append(
                        f"Value exceeds the review threshold "
                        f"of {maximum}."
                    )

                if matching_rules.get("percentage"):

                    if value < 0 or value > 100:
                        reasons.append(
                            "Percentage is outside the "
                            "0-100 range."
                        )

                if reasons:
                    issues.append({
                        "row_index": position,
                        "original_value": df[column].iloc[
                            position
                        ],
                        "numeric_value": float(value),
                        "reasons": reasons,
                    })

            if issues:
                result[column] = issues

        return result

    def apply_category_standardization(
        self,
        df,
        suggestions
    ):
        """
        Apply only user-approved category mappings.

        Example:

        {
            "Gender": [
                {
                    "from": "male",
                    "to": "Male"
                }
            ]
        }

        Returns a new dataframe.
        """

        if df is None:
            return None

        new_df = df.copy()

        if not suggestions:
            return new_df

        for column, mappings in suggestions.items():

            if column not in new_df.columns:
                continue

            for mapping in mappings:

                old_value = mapping.get(
                    "from"
                )

                new_value = mapping.get(
                    "to"
                )

                if old_value is None:
                    continue

                if new_value is None:
                    continue

                new_df[column] = (
                    new_df[column].replace(
                        old_value,
                        new_value
                    )
                )

        return new_df

    # ------------------------------------------------------------

    def detect_text_case_inconsistency(self, df):
        """
        Detect columns where values differ only by
        capitalization.

        Example:

        Lagos
        lagos
        LAGOS
        """

        result = {}

        if df is None or df.empty:
            return result

        for column in df.select_dtypes(
            include=["object", "string"]
        ).columns:

            values = (
                df[column]
                .dropna()
                .astype(str)
                .str.strip()
            )

            normalized = (
                values.str.lower()
            )

            groups = {}

            for original, normal in zip(
                values,
                normalized
            ):
                groups.setdefault(
                    normal,
                    set()
                ).add(original)

            inconsistent_groups = {}

            for normal, variants in groups.items():

                if len(variants) > 1:
                    inconsistent_groups[
                        normal
                    ] = sorted(
                        list(variants)
                    )

            if inconsistent_groups:
                result[column] = (
                    inconsistent_groups
                )

        return result

    # ------------------------------------------------------------

    def detect_numeric_stored_as_text(self, df):
        """
        Detect object/string columns that appear
        to contain numeric values stored as text.
        """

        result = {}

        if df is None or df.empty:
            return result

        for column in df.select_dtypes(
            include=["object", "string"]
        ).columns:

            values = (
                df[column]
                .dropna()
                .astype(str)
                .str.strip()
            )

            if values.empty:
                continue

            cleaned_values = (
                values
                .str.replace(",", "", regex=False)
                .str.replace("₦", "", regex=False)
                .str.replace("$", "", regex=False)
                .str.replace("€", "", regex=False)
                .str.replace("£", "", regex=False)
                .str.replace("%", "", regex=False)
                .str.strip()
            )

            converted = pd.to_numeric(
                cleaned_values,
                errors="coerce"
            )

            valid_ratio = (
                converted.notna().mean()
            )

            if valid_ratio >= 0.80:
                result[column] = {
                    "valid_numeric_ratio": float(
                        round(valid_ratio * 100, 2)
                    ),
                    "sample_values": values.head(
                        5
                    ).tolist(),
                }

        return result

    def detect_date_columns(self, df):
        """
        Detect text columns that are likely to contain dates.

        Only columns with date-related names are checked.
        This avoids trying to parse ordinary text columns
        such as Customer, Gender, City, etc.
        """

        result = {}

        if df is None or df.empty:
            return result

        date_keywords = [
            "date",
            "dob",
            "birth",
            "created",
            "updated",
            "modified",
            "timestamp",
            "time",
            "day",
            "month",
            "year",
        ]

        for column in df.select_dtypes(
            include=["object", "string"]
        ).columns:

            column_name = str(column).strip().lower()

            # Only inspect columns whose names suggest dates/time
            if not any(
                keyword in column_name
                for keyword in date_keywords
            ):
                continue

            values = df[column].dropna()

            if values.empty:
                continue

            converted = pd.to_datetime(
                values,
                errors="coerce",
                dayfirst=True,
                format="mixed"
            )

            valid_ratio = converted.notna().mean()

            if valid_ratio >= 0.80:
                result[column] = {
                    "valid_date_ratio": float(
                        round(valid_ratio * 100, 2)
                    )
                }

        return result
    
    # ------------------------------------------------------------

    def detect_invalid_numeric_values(self, df):
        """
        Detect obviously invalid negative values in
        columns that normally contain non-negative data.

        This is intentionally conservative.
        """

        result = {}

        if df is None or df.empty:
            return result

        numeric_columns = df.select_dtypes(
            include="number"
        ).columns

        keywords = [
            "age",
            "quantity",
            "count",
            "amount",
            "price",
            "revenue",
            "sales",
            "income",
            "profit",
            "salary",
            "population",
            "score",
        ]

        for column in numeric_columns:

            column_name = str(
                column
            ).lower()

            if not any(
                keyword in column_name
                for keyword in keywords
            ):
                continue

            negative_count = int(
                (df[column] < 0).sum()
            )

            if negative_count > 0:
                result[column] = {
                    "negative_values": negative_count
                }

        return result

    # ------------------------------------------------------------

    def detect_outliers(self, df):
        """
        Detect potential numeric outliers using
        the IQR method.

        No values are removed.
        """

        result = {}

        if df is None or df.empty:
            return result

        numeric_columns = df.select_dtypes(
            include="number"
        ).columns

        for column in numeric_columns:

            series = (
                df[column]
                .dropna()
            )

            if len(series) < 5:
                continue

            q1 = series.quantile(0.25)
            q3 = series.quantile(0.75)

            iqr = q3 - q1

            if iqr == 0:
                continue

            lower_bound = (
                q1 - 1.5 * iqr
            )

            upper_bound = (
                q3 + 1.5 * iqr
            )

            outlier_count = int(
                (
                    (series < lower_bound)
                    |
                    (series > upper_bound)
                ).sum()
            )

            if outlier_count > 0:
                result[column] = {
                    "outliers": int(outlier_count),
                    "lower_bound": float(
                        round(lower_bound, 2)
                    ),
                    "upper_bound": float(
                        round(upper_bound, 2)
                    ),
                }

        return result

    # ============================================================
    # COMPLETE DATASET SCAN
    # ============================================================

    def inspect_dataset(self, df):
        """
        Scan the dataset for common data-cleaning
        and data-quality issues.

        IMPORTANT:
        This method DOES NOT modify the dataset.
        """

        if df is None:
            return {
                "status": "error",
                "message": "No dataset provided."
            }

        if df.empty:
            return {
                "status": "error",
                "message": "Dataset is empty."
            }

        # Identify empty and constant columns efficiently.
        # These checks do not modify the original dataset.

        missing_counts = df.isna().sum()

        empty_columns = missing_counts[
            missing_counts == len(df)
        ].index.tolist()

        # A constant column has one or fewer distinct
        # non-missing values.
        distinct_counts = df.nunique(dropna=True)

        constant_columns = distinct_counts[
            distinct_counts <= 1
        ].index.tolist()

        # Keep the existing report structure.
        report = {
            "status": "success",
            "rows": len(df),
            "columns": len(df.columns),

            "missing_values":
                self.detect_missing_values(df),

            "missing_markers":
                self.detect_missing_markers(df),

            "duplicates":
                self.detect_duplicates(df),

            "empty_columns":
                empty_columns,

            "constant_columns":
                constant_columns,

            "whitespace_issues":
                self.detect_whitespace_issues(df),

            "text_case_inconsistency":
                self.detect_text_case_inconsistency(df),

            "numeric_stored_as_text":
                self.detect_numeric_stored_as_text(df),

            "date_columns":
                self.detect_date_columns(df),

            "invalid_numeric_values":
                self.detect_invalid_numeric_values(df),

            "outliers":
                self.detect_outliers(df),
        }

        return report



    # ============================================================
    # PHASE 2 — SAFE AUTOMATIC CLEANING
    # ============================================================

    def standardize_missing_markers(self, df):
        """
        Convert common textual representations of missing data
        into actual pandas NaN values.
        """

        new_df = df.copy()

        missing_markers = [
            "",
            "NA",
            "N/A",
            "na",
            "n/a",
            "NULL",
            "null",
            "None",
            "none",
            "?",
            "-",
            "Unknown",
            "unknown",
            "Not Available",
            "not available",
            "Not Applicable",
            "not applicable",
        ]

        changes = 0

        for column in new_df.select_dtypes(
            include=["object", "string"]
        ).columns:

            before = new_df[column].isna().sum()

            new_df[column] = new_df[column].replace(
                missing_markers,
                pd.NA
            )

            after = new_df[column].isna().sum()

            changes += int(after - before)

        return new_df, changes

    # ------------------------------------------------------------

    def clean_text_spaces(self, df):
        """
        Remove leading/trailing whitespace from text columns
        and collapse repeated internal spaces.
        """

        new_df = df.copy()
        changes = 0

        for column in new_df.select_dtypes(
            include=["object", "string"]
        ).columns:

            original = new_df[column].copy()

            new_df[column] = (
                new_df[column]
                .astype("string")
                .str.strip()
                .str.replace(
                    r"\s+",
                    " ",
                    regex=True
                )
            )

            changed = (
                original.astype("string")
                != new_df[column]
            )

            changes += int(
                changed.fillna(False).sum()
            )

        return new_df, changes

    # ------------------------------------------------------------

    def clean_column_names(self, df):
        """
        Standardize column names into a consistent format.

        Example:

        'Customer Name' -> 'customer_name'
        ' Order Date '  -> 'order_date'
        """

        new_df = df.copy()

        original_columns = list(
            new_df.columns
        )

        cleaned_columns = []

        for column in new_df.columns:

            name = str(column).strip()

            name = name.lower()

            name = name.replace(
                " ",
                "_"
            )

            name = name.replace(
                "-",
                "_"
            )

            name = "".join(
                character
                for character in name
                if character.isalnum()
                or character == "_"
            )

            name = "_".join(
                part
                for part in name.split("_")
                if part
            )

            cleaned_columns.append(name)

        # Handle duplicate column names
        seen = {}

        final_columns = []

        for column in cleaned_columns:

            if column not in seen:
                seen[column] = 0
                final_columns.append(column)

            else:
                seen[column] += 1

                final_columns.append(
                    f"{column}_{seen[column]}"
                )

        new_df.columns = final_columns

        changed = sum(
            1
            for old, new in zip(
                original_columns,
                final_columns
            )
            if str(old) != str(new)
        )

        return new_df, changed

    # ------------------------------------------------------------

    def convert_numeric_text(self, df):
        """
        Convert text columns that are clearly numeric
        into numeric columns.

        Handles common symbols such as:

        ₦
        $
        €
        £
        %
        commas
        """

        new_df = df.copy()

        converted_columns = []

        for column in new_df.select_dtypes(
            include=["object", "string"]
        ).columns:

            values = new_df[column]

            non_missing = values.dropna()

            if non_missing.empty:
                continue

            cleaned = (
                non_missing
                .astype(str)
                .str.strip()
                .str.replace(
                    ",",
                    "",
                    regex=False
                )
                .str.replace(
                    "₦",
                    "",
                    regex=False
                )
                .str.replace(
                    "$",
                    "",
                    regex=False
                )
                .str.replace(
                    "€",
                    "",
                    regex=False
                )
                .str.replace(
                    "£",
                    "",
                    regex=False
                )
                .str.replace(
                    "%",
                    "",
                    regex=False
                )
                .str.strip()
            )

            converted = pd.to_numeric(
                cleaned,
                errors="coerce"
            )

            valid_ratio = (
                converted.notna().mean()
            )

            if valid_ratio >= 0.80:

                full_cleaned = (
                    values
                    .astype("string")
                    .str.strip()
                    .str.replace(
                        ",",
                        "",
                        regex=False
                    )
                    .str.replace(
                        "₦",
                        "",
                        regex=False
                    )
                    .str.replace(
                        "$",
                        "",
                        regex=False
                    )
                    .str.replace(
                        "€",
                        "",
                        regex=False
                    )
                    .str.replace(
                        "£",
                        "",
                        regex=False
                    )
                    .str.replace(
                        "%",
                        "",
                        regex=False
                    )
                    .str.strip()
                )

                new_df[column] = pd.to_numeric(
                    full_cleaned,
                    errors="coerce"
                )

                converted_columns.append(
                    column
                )

        return new_df, converted_columns

    # ------------------------------------------------------------

    def convert_date_columns(self, df):
        """
        Convert columns that were detected as date columns.
        """

        new_df = df.copy()

        detected = self.detect_date_columns(
            new_df
        )

        converted_columns = []

        for column in detected:

            new_df[column] = pd.to_datetime(
                new_df[column],
                errors="coerce",
                dayfirst=True,
                format="mixed"
            )

            converted_columns.append(
                column
            )

        return new_df, converted_columns

    # ------------------------------------------------------------

    def remove_exact_duplicates(self, df):
        """
        Remove only exact duplicate rows.
        """

        before = len(df)

        new_df = df.drop_duplicates()

        removed = before - len(new_df)

        return new_df, int(removed)

    # ============================================================
    # SAFE AUTOMATIC CLEANING PIPELINE
    # ============================================================

    def auto_clean(self, df):
        """
        Apply only safe automatic cleaning operations.

        This method does NOT:
        - remove outliers
        - change suspicious values
        - fill missing values
        - standardize ambiguous categories
        - remove potential duplicates
        """

        if df is None:
            return None, {
                "status": "error",
                "message": "No dataset provided."
            }

        if df.empty:
            return df.copy(), {
                "status": "error",
                "message": "Dataset is empty."
            }

        new_df = df.copy()

        report = {
            "status": "success",
            "original_rows": int(len(df)),
            "original_columns": int(len(df.columns)),
            "missing_markers_converted": 0,
            "spaces_cleaned": 0,
            "column_names_changed": 0,
            "numeric_columns_converted": [],
            "date_columns_converted": [],
            "duplicates_removed": 0,
        }

        # --------------------------------------------------------
        # 1. Standardize missing-value markers
        # --------------------------------------------------------

        new_df, changes = (
            self.standardize_missing_markers(
                new_df
            )
        )

        report[
            "missing_markers_converted"
        ] = int(changes)

        # --------------------------------------------------------
        # 2. Clean text spaces
        # --------------------------------------------------------

        new_df, changes = (
            self.clean_text_spaces(
                new_df
            )
        )

        report[
            "spaces_cleaned"
        ] = int(changes)

        # --------------------------------------------------------
        # 3. Standardize column names
        # --------------------------------------------------------

        new_df, changes = (
            self.clean_column_names(
                new_df
            )
        )

        report[
            "column_names_changed"
        ] = int(changes)

        # --------------------------------------------------------
        # 4. Convert obvious numeric columns
        # --------------------------------------------------------

        new_df, converted = (
            self.convert_numeric_text(
                new_df
            )
        )

        report[
            "numeric_columns_converted"
        ] = converted

        # --------------------------------------------------------
        # 5. Convert obvious date columns
        # --------------------------------------------------------

        new_df, converted = (
            self.convert_date_columns(
                new_df
            )
        )

        report[
            "date_columns_converted"
        ] = converted

        # --------------------------------------------------------
        # 6. Remove exact duplicates
        # --------------------------------------------------------

        new_df, removed = (
            self.remove_exact_duplicates(
                new_df
            )
        )

        report[
            "duplicates_removed"
        ] = int(removed)

        # --------------------------------------------------------
        # Final information
        # --------------------------------------------------------

        report[
            "final_rows"
        ] = int(len(new_df))

        report[
            "final_columns"
        ] = int(len(new_df.columns))

        report[
            "rows_removed"
        ] = int(
            len(df) - len(new_df)
        )

        report[
            "missing_values_before"
        ] = int(
            df.isna().sum().sum()
        )

        report[
            "missing_values_after"
        ] = int(
            new_df.isna().sum().sum()
        )

        return new_df, report

    # ============================================================
    # EXISTING COMPLETE CLEANING
    # ============================================================

    def clean_dataset(self, df):

        report = {}

        # --------------------------------
        # Original dataset information
        # --------------------------------

        original_rows = len(df)

        duplicate_rows = int(
            df.duplicated().sum()
        )

        missing_before = int(
            df.isna().sum().sum()
        )

        # --------------------------------
        # Trim spaces
        # --------------------------------

        cleaned_df = self.trim_spaces(df)

        # --------------------------------
        # Remove duplicate rows
        # --------------------------------

        cleaned_df = self.remove_duplicates(
            cleaned_df
        )

        # --------------------------------
        # Remove rows containing missing values
        # --------------------------------

        cleaned_df = self.remove_missing_rows(
            cleaned_df
        )

        # --------------------------------
        # Check missing values after cleaning
        # --------------------------------

        missing_after = int(
            cleaned_df.isna().sum().sum()
        )

        # --------------------------------
        # Cleaning report
        # --------------------------------

        report["original_rows"] = (
            original_rows
        )

        report["duplicates_removed"] = (
            duplicate_rows
        )

        report["missing_before"] = (
            missing_before
        )

        report["missing_after"] = (
            missing_after
        )

        report["final_rows"] = (
            len(cleaned_df)
        )

        return cleaned_df, report

    def fix_cell_value(
        self,
        df,
        row_position,
        column,
        new_value
    ):
        """
        Fix a selected cell without modifying the original
        dataframe. Convert the new value to the column's
        appropriate data type before assignment.
        """

        import pandas as pd
        from pandas.api.types import (
            is_integer_dtype,
            is_float_dtype,
            is_bool_dtype,
            is_datetime64_any_dtype,
        )

        if df is None:
            raise ValueError("No dataset was provided.")

        if column not in df.columns:
            raise ValueError(
                f"Column '{column}' does not exist."
            )

        if (
            not isinstance(row_position, int)
            or isinstance(row_position, bool)
        ):
            raise ValueError(
                "Row position must be an integer."
            )

        if not 0 <= row_position < len(df):
            raise ValueError(
                "Selected row is out of range."
            )

        cleaned_df = df.copy(deep=True)

        column_position = cleaned_df.columns.get_loc(column)
        column_data = cleaned_df[column]

        # Convert the entered value to the column's data type.
        try:
            if pd.isna(new_value) or (
                isinstance(new_value, str)
                and not new_value.strip()
            ):
                converted_value = pd.NA

            elif is_bool_dtype(column_data.dtype):
                value = str(new_value).strip().casefold()

                if value in {"true", "1", "yes"}:
                    converted_value = True
                elif value in {"false", "0", "no"}:
                    converted_value = False
                else:
                    raise ValueError(
                        "Enter True or False for this column."
                    )

            elif is_integer_dtype(column_data.dtype):
                numeric_value = pd.to_numeric(
                    new_value,
                    errors="raise"
                )

                if pd.isna(numeric_value):
                    converted_value = pd.NA
                elif float(numeric_value).is_integer():
                    converted_value = int(numeric_value)
                else:
                    raise ValueError(
                        "Enter a whole number for this column."
                    )

            elif is_float_dtype(column_data.dtype):
                converted_value = pd.to_numeric(
                    new_value,
                    errors="raise"
                )

            elif is_datetime64_any_dtype(column_data.dtype):
                converted_value = pd.to_datetime(
                    new_value,
                    errors="raise",
                    dayfirst=True
                )

            else:
                converted_value = str(new_value)

            # Assign the converted value by position.
            cleaned_df.iloc[
                row_position,
                column_position
            ] = converted_value

        except (ValueError, TypeError, OverflowError) as exc:
            raise ValueError(
                f"Invalid value '{new_value}' for column "
                f"'{column}' (type: {column_data.dtype}). "
                f"Please enter a compatible value. Details: {exc}"
            ) from exc

        return cleaned_df
    
    def remove_negative_signs(self, df, column):
        """Convert all negative numeric values in a column to positive values."""
        import pandas as pd
        from pandas.api.types import is_numeric_dtype

        if df is None:
            raise ValueError("No dataset was provided.")

        if column not in df.columns:
            raise ValueError(f"Column '{column}' does not exist.")

        if not is_numeric_dtype(df[column].dtype):
            raise ValueError(
                f"Column '{column}' is not numeric. "
                "Convert it to numeric data before proceeding."
            )

        cleaned_df = df.copy(deep=True)

        # Identify every negative value in the selected column.
        negative_mask = cleaned_df[column].lt(0).fillna(False)
        changed_count = int(negative_mask.sum())

        # Convert all negative values to their absolute values.
        cleaned_df[column] = cleaned_df[column].abs()

        return cleaned_df, changed_count
    
    def replace_cell_with_missing(
        self,
        df,
        row_position,
        column
    ):
        """
        Replace a selected cell with a missing value.
        Preserve the rest of the row and dataset.
        """

        if df is None:
            raise ValueError("No dataset was provided.")

        if column not in df.columns:
            raise ValueError(
                f"Column '{column}' does not exist."
            )

        if (
            not isinstance(row_position, int)
            or isinstance(row_position, bool)
        ):
            raise ValueError(
                "Row position must be an integer."
            )

        if not 0 <= row_position < len(df):
            raise ValueError(
                "Selected row is out of range."
            )

        cleaned_df = df.copy()

        column_position = cleaned_df.columns.get_loc(column)

        cleaned_df.iloc[
            row_position,
            column_position
        ] = pd.NA

        return cleaned_df

    def remove_selected_rows(self, df, row_positions):
        """
        Remove selected rows by zero-based row position.

        Returns:
            cleaned_df, report

        The original dataframe is not modified.
        """

        if df is None:
            raise ValueError("No dataset was provided.")

        if row_positions is None:
            row_positions = []

        positions = set()

        for position in row_positions:

            if (
                not isinstance(position, int)
                or isinstance(position, bool)
            ):
                raise ValueError(
                    "Row positions must be integers."
                )

            if not 0 <= position < len(df):
                raise ValueError(
                    f"Row position {position} is out of range."
                )

            positions.add(position)

        original_rows = len(df)

        # Convert positional selections to index labels.
        keep_mask = [
            position not in positions
            for position in range(len(df))
        ]

        cleaned_df = df.iloc[keep_mask].copy()

        report = {
            "rows_removed": original_rows - len(cleaned_df),
            "original_rows": original_rows,
            "final_rows": len(cleaned_df),
        }

        return cleaned_df, report