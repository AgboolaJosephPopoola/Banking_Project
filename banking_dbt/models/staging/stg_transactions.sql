{{config(materialized='view')}}

select
v:id::string as transaction_id,
v:account_id::string as account_id,
v:txn_type::string as txn_type,
v:amount::numeric as amount,
v:related_acct_id::string as related_acct_id,
v:status::string as status,
v:branch_name::string as branch_name,
v:created_at::timestamp as transaction_time,
current_timestamp as load_timestamp
from {{source('raw','transactions')}}



