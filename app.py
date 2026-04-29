import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="재고 관리 대시보드", page_icon="📦", layout="wide")


@st.cache_data
def load_data() -> tuple[pd.DataFrame, pd.DataFrame]:
    inventory_df = pd.read_csv("data/daily_inventory.csv", parse_dates=["date"])
    transactions_df = pd.read_csv("data/transactions.csv", parse_dates=["date"])
    return inventory_df, transactions_df


def calculate_turnover(inventory_df: pd.DataFrame, transactions_df: pd.DataFrame) -> float:
    cogs = transactions_df.loc[transactions_df["type"] == "출고", "quantity"].sum()
    average_inventory = inventory_df["stock_qty"].mean()

    if average_inventory == 0:
        return 0.0
    return float(cogs / average_inventory)


def main() -> None:
    st.title("📦 재고 관리 대시보드")
    st.caption("일일 재고 현황, 입/출고 내역, 재고 회전율을 한 화면에서 관리합니다.")

    inventory_df, transactions_df = load_data()

    with st.sidebar:
        st.header("필터")
        min_date = min(inventory_df["date"].min(), transactions_df["date"].min())
        max_date = max(inventory_df["date"].max(), transactions_df["date"].max())
        selected_range = st.date_input(
            "조회 기간",
            value=(min_date.date(), max_date.date()),
            min_value=min_date.date(),
            max_value=max_date.date(),
        )

        if isinstance(selected_range, tuple) and len(selected_range) == 2:
            start_date, end_date = pd.to_datetime(selected_range[0]), pd.to_datetime(selected_range[1])
        else:
            start_date = pd.to_datetime(min_date)
            end_date = pd.to_datetime(max_date)

    filtered_inventory = inventory_df[
        (inventory_df["date"] >= start_date) & (inventory_df["date"] <= end_date)
    ].copy()
    filtered_transactions = transactions_df[
        (transactions_df["date"] >= start_date) & (transactions_df["date"] <= end_date)
    ].copy()

    turnover = calculate_turnover(filtered_inventory, filtered_transactions)
    total_inbound = filtered_transactions.loc[filtered_transactions["type"] == "입고", "quantity"].sum()
    total_outbound = filtered_transactions.loc[filtered_transactions["type"] == "출고", "quantity"].sum()
    latest_stock = filtered_inventory.sort_values("date").tail(1)["stock_qty"].sum()

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("최근 총 재고", f"{int(latest_stock):,}")
    col2.metric("총 입고 수량", f"{int(total_inbound):,}")
    col3.metric("총 출고 수량", f"{int(total_outbound):,}")
    col4.metric("재고 회전율", f"{turnover:.2f}")

    st.subheader("일일 재고 현황")
    inventory_chart = px.line(
        filtered_inventory,
        x="date",
        y="stock_qty",
        color="item",
        markers=True,
        title="품목별 일일 재고 추이",
    )
    st.plotly_chart(inventory_chart, use_container_width=True)

    st.subheader("입고 / 출고 데이터")
    transaction_chart = px.bar(
        filtered_transactions,
        x="date",
        y="quantity",
        color="type",
        barmode="group",
        facet_col="item",
        title="품목별 입/출고 수량",
    )
    st.plotly_chart(transaction_chart, use_container_width=True)

    with st.expander("원본 데이터 보기"):
        st.markdown("**일일 재고 데이터**")
        st.dataframe(filtered_inventory, use_container_width=True)
        st.markdown("**입/출고 데이터**")
        st.dataframe(filtered_transactions, use_container_width=True)


if __name__ == "__main__":
    main()
