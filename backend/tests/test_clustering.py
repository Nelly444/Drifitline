from collections import Counter
from datetime import date, timedelta

from sklearn.cluster import DBSCAN
from sklearn.preprocessing import StandardScaler

from app.services.clustering import EPS, MIN_SAMPLES, build_group_features, resolve_group_links

#Fake transaction class for testing
class FakeTxn:
    def __init__(self, posted_date, amount, subscription_id=None):
        self.posted_date = posted_date
        self.amount = amount
        self.subscription_id = subscription_id

#Test for recurring pattern clustering
def test_recurring_pattern_forms_one_cluster_separate_from_noise():
    start = date(2024, 1, 1)
    recurring = [FakeTxn(start + timedelta(days=30 * i), 15.99) for i in range(20)]
    noise = [FakeTxn(start + timedelta(days=15), 250.00)]
    txns = sorted(recurring + noise, key=lambda t: t.posted_date)

    features = build_group_features(txns)
    scaled = StandardScaler().fit_transform(features)
    labels = DBSCAN(eps=EPS, min_samples=MIN_SAMPLES).fit_predict(scaled)

    noise_index = txns.index(noise[0])
    assert labels[noise_index] == -1

    recurring_labels = [labels[i] for i in range(len(txns)) if i != noise_index]
    (main_cluster, main_count), *_ = Counter(recurring_labels).most_common(1)
    assert main_cluster != -1
    assert main_count >= len(recurring) * 0.8

#Test for imputing median interval for first transaction
def test_first_transaction_imputes_median_interval_not_zero():
    txns = [
        FakeTxn(date(2024, 1, 1), 10.0),
        FakeTxn(date(2024, 1, 31), 10.0),
        FakeTxn(date(2024, 3, 1), 10.0),
    ]
    features = build_group_features(txns)
    assert features[0][1] == features[1][1]
    assert features[0][1] > 0

#Test for resolving group links
def test_resolve_group_links_returns_none_when_no_existing_subscription():
    txns = [FakeTxn(date(2024, 1, 1), 15.99)]

    resolved_id, unlinked = resolve_group_links(txns, existing_subscription_id=None)

    assert resolved_id is None
    assert unlinked == []

#Test for reusing existing subscription
def test_resolve_group_links_reuses_existing_subscription_for_unlinked_txns():
    already_linked = FakeTxn(date(2024, 1, 1), 15.99, subscription_id=7)
    new_txn = FakeTxn(date(2024, 2, 1), 45.00, subscription_id=None)
    txns = [already_linked, new_txn]

    resolved_id, unlinked = resolve_group_links(txns, existing_subscription_id=7)

    assert resolved_id == 7
    assert unlinked == [new_txn]
