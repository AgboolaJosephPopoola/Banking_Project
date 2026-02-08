{{ config(materialized='table', unique_key='transaction_id') }}

select
    t.transaction_id,
    t.account_id,
    a.customer_id,
    t.amount,
    t.related_acct_id,
    t.status,
    t.txn_type,
    t.transaction_time,
    t.branch_name,
    current_timestamp as load_timestamp
from {{ ref('stg_transactions') }} t
left join {{ ref('stg_accounts') }} a
    on t.account_id = a.account_id