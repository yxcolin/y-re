import akshare as ak
import pandas as pd


def get_hs300_components():

    print("通过新浪财经接口获取...")
    df_sina = ak.index_stock_cons_sina(symbol="000300")
    print("新浪接口获取成功！")
    print(f"数据形状: {df_sina.shape}")

    return df_sina

def analyze_components(df):

    if df is not None:
        print("\n" + "=" * 50)
        print("数据详细分析:")
        print(f"总成分股数量: {len(df)}")
        print(f"列名: {list(df.columns)}")

        # print("\n数据基本信息:")
        # print(df.info())
        # print("\n前20只成分股详情:")
        # pd.set_option('display.max_columns', None)
        # pd.set_option('display.width', None)
        # print(df.head(20))

if __name__ == "__main__":
    print("开始获取沪深300成分股数据...")
    components_df = get_hs300_components()

    if components_df is not None:
        analyze_components(components_df)
        components_df.to_csv('hs300_components.csv', index=False, encoding='utf-8-sig')
        print(f"\n数据已保存到 'hs300_components.csv'")
    else:
        print("未能获取到沪深300成分股数据")