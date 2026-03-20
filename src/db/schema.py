from sqlalchemy import (
    Column, Integer, Float, String, Text, MetaData, Table
)

metadata = MetaData()

housing_sales = Table(
    "housing_sales",
    metadata,

    Column("property_id", String(50)),
    Column("micro_market", String(100)),
    Column("project_name", String(150)),
    Column("developer_name", String(100)),
    Column("unit_size_sqft", Float),
    Column("configuration", String(50)),
    Column("ticket_price_cr", Float),
    Column("transaction_type", String(50)),
    Column("buyer_type", String(50)),
    Column("purchase_quarter", String(20)),
    Column("quarter_number", Integer),
    Column("connectivity_score", Float),
    Column("amenity_score", Float),
    Column("possession_status", String(50)),
    Column("sales_channel", String(50)),
    Column("nri_buyer", String(10)),
    Column("locality_infra_score", Float),
    Column("avg_traffic_time_min", Float),
    Column("buyer_comments", Text),
    Column("booking_flag", Integer)
)
