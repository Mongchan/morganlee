#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Stock/ETF Scraper from Yahoo Finance to Google Sheets
抓取Yahoo Finance股票/ETF历史数据并存储到Google Sheets
"""

import yfinance as yf
import gspread
from google.oauth2.service_account import Credentials
from datetime import datetime, timedelta
import pandas as pd
import sys
import os


class StockScraper:
    def __init__(self, credentials_file='credentials.json'):
        """
        初始化Stock Scraper

        Args:
            credentials_file: Google Service Account JSON文件路径
        """
        self.credentials_file = credentials_file
        self.gc = None

    def authenticate_google_sheets(self):
        """认证Google Sheets API"""
        try:
            # 定义权限范围
            scope = [
                'https://spreadsheets.google.com/feeds',
                'https://www.googleapis.com/auth/drive'
            ]

            # 使用服务账户认证
            creds = Credentials.from_service_account_file(
                self.credentials_file,
                scopes=scope
            )
            self.gc = gspread.authorize(creds)
            print("✓ Google Sheets 认证成功!")
            return True
        except FileNotFoundError:
            print(f"✗ 错误: 找不到认证文件 '{self.credentials_file}'")
            print("请确保已创建Google Service Account并下载JSON凭证文件")
            return False
        except Exception as e:
            print(f"✗ Google Sheets 认证失败: {e}")
            return False

    def get_user_input(self):
        """
        获取用户输入

        Returns:
            tuple: (symbol, period, interval)
        """
        print("\n" + "="*50)
        print("Yahoo Finance 股票/ETF 数据抓取工具")
        print("="*50 + "\n")

        # 获取股票代号
        symbol = input("请输入股票/ETF代号 (例如: AAPL, TSLA, SPY): ").strip().upper()

        # 获取时间长度
        print("\n时间长度选项:")
        print("1. 1个月 (1mo)")
        print("2. 3个月 (3mo)")
        print("3. 6个月 (6mo)")
        print("4. 1年 (1y)")
        print("5. 2年 (2y)")
        print("6. 5年 (5y)")
        print("7. 最大可用数据 (max)")
        print("8. 自定义日期范围")

        period_choice = input("\n请选择时间长度 (1-8): ").strip()

        period_map = {
            '1': '1mo',
            '2': '3mo',
            '3': '6mo',
            '4': '1y',
            '5': '2y',
            '6': '5y',
            '7': 'max'
        }

        start_date = None
        end_date = None
        period = None

        if period_choice == '8':
            # 自定义日期范围
            start_date = input("请输入开始日期 (YYYY-MM-DD): ").strip()
            end_date = input("请输入结束日期 (YYYY-MM-DD，留空为今天): ").strip()
            if not end_date:
                end_date = datetime.now().strftime('%Y-%m-%d')
        else:
            period = period_map.get(period_choice, '1y')

        # 获取数据间隔
        print("\n数据间隔选项:")
        print("1. 日线 (1d)")
        print("2. 周线 (1wk)")
        print("3. 月线 (1mo)")

        interval_choice = input("\n请选择数据间隔 (1-3): ").strip()

        interval_map = {
            '1': '1d',
            '2': '1wk',
            '3': '1mo'
        }

        interval = interval_map.get(interval_choice, '1d')

        return symbol, period, interval, start_date, end_date

    def fetch_stock_data(self, symbol, period=None, interval='1d', start_date=None, end_date=None):
        """
        从Yahoo Finance抓取股票数据

        Args:
            symbol: 股票代号
            period: 时间周期 (1d, 5d, 1mo, 3mo, 6mo, 1y, 2y, 5y, 10y, ytd, max)
            interval: 数据间隔 (1m, 2m, 5m, 15m, 30m, 60m, 90m, 1h, 1d, 5d, 1wk, 1mo, 3mo)
            start_date: 开始日期 (YYYY-MM-DD)
            end_date: 结束日期 (YYYY-MM-DD)

        Returns:
            pandas.DataFrame: 股票历史数据
        """
        try:
            print(f"\n正在从Yahoo Finance抓取 {symbol} 的数据...")

            ticker = yf.Ticker(symbol)

            # 根据是否提供日期范围来获取数据
            if start_date and end_date:
                df = ticker.history(start=start_date, end=end_date, interval=interval)
            else:
                df = ticker.history(period=period, interval=interval)

            if df.empty:
                print(f"✗ 错误: 无法获取 {symbol} 的数据，请检查代号是否正确")
                return None

            # 重置索引，将日期作为列
            df.reset_index(inplace=True)

            # 格式化日期列
            if 'Date' in df.columns:
                df['Date'] = df['Date'].dt.strftime('%Y-%m-%d')
            elif 'Datetime' in df.columns:
                df['Date'] = df['Datetime'].dt.strftime('%Y-%m-%d %H:%M:%S')
                df.drop('Datetime', axis=1, inplace=True)

            print(f"✓ 成功抓取 {len(df)} 条数据记录")
            print(f"\n数据预览:")
            print(df.head())

            return df

        except Exception as e:
            print(f"✗ 抓取数据时发生错误: {e}")
            return None

    def save_to_google_sheets(self, df, symbol, interval):
        """
        将数据保存到Google Sheets

        Args:
            df: pandas DataFrame
            symbol: 股票代号
            interval: 数据间隔
        """
        try:
            if self.gc is None:
                print("✗ 错误: 未连接到Google Sheets，请先进行认证")
                return False

            # 创建工作表名称
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            sheet_name = f"{symbol}_{interval}_{timestamp}"

            print(f"\n正在创建Google Sheet: {sheet_name}")

            # 创建新的Google Sheet
            spreadsheet = self.gc.create(sheet_name)

            # 获取第一个工作表
            worksheet = spreadsheet.get_worksheet(0)

            # 将DataFrame转换为列表格式
            # 包括表头
            data = [df.columns.tolist()] + df.values.tolist()

            # 更新工作表
            worksheet.update(data, 'A1')

            # 格式化表头
            worksheet.format('A1:Z1', {
                'textFormat': {'bold': True},
                'backgroundColor': {'red': 0.8, 'green': 0.8, 'blue': 0.8}
            })

            print(f"✓ 数据已成功保存到Google Sheets!")
            print(f"✓ Google Sheet URL: {spreadsheet.url}")
            print(f"\n请确保在Google Cloud Console中共享此文件给自己的邮箱")

            return True

        except Exception as e:
            print(f"✗ 保存到Google Sheets时发生错误: {e}")
            return False

    def run(self):
        """运行主程序"""
        # 认证Google Sheets
        if not self.authenticate_google_sheets():
            print("\n提示: 请按照README.md中的说明配置Google Sheets API")
            return

        # 获取用户输入
        symbol, period, interval, start_date, end_date = self.get_user_input()

        # 抓取数据
        df = self.fetch_stock_data(symbol, period, interval, start_date, end_date)

        if df is not None:
            # 保存到Google Sheets
            self.save_to_google_sheets(df, symbol, interval)

        print("\n" + "="*50)
        print("程序执行完毕")
        print("="*50)


def main():
    """主函数"""
    # 检查是否提供了凭证文件路径
    credentials_file = 'credentials.json'

    if len(sys.argv) > 1:
        credentials_file = sys.argv[1]

    # 创建并运行scraper
    scraper = StockScraper(credentials_file)
    scraper.run()


if __name__ == "__main__":
    main()
