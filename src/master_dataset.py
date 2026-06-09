import pandas as pd

from src.feature_engineering import (
    get_renewals_next_90_days,
    build_usage_features,
    build_ticket_features,
    build_nps_features
)

from src.csm_features import (
    build_csm_features
)


def build_master_dataset(
    accounts,
    usage,
    tickets,
    nps,
    notes
):

    renewals = get_renewals_next_90_days(
        accounts
    )

    usage_features = build_usage_features(
        usage
    )

    ticket_features = build_ticket_features(
        tickets
    )

    nps_features = build_nps_features(
        nps
    )

    csm_features = build_csm_features(
        notes,
        accounts
    )

    master = renewals.merge(
        usage_features,
        on="account_id",
        how="left"
    )

    master = master.merge(
        ticket_features,
        on="account_id",
        how="left"
    )

    master = master.merge(
        nps_features,
        on="account_id",
        how="left"
    )

    master = master.merge(
        csm_features,
        on="account_id",
        how="left"
    )

    return master