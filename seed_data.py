from datetime import datetime, timedelta
import random
import json


def seed_all(db):
    from models import Cryptocurrency, Exchange, TradingPair, Article, DeFiProtocol

    # === CRYPTOCURRENCIES ===
    coins_data = [
        {'name': 'Bitcoin', 'symbol': 'BTC', 'slug': 'bitcoin', 'price': 67234.50, 'change_24h': 2.34, 'change_7d': 5.12, 'market_cap': 1320000000000, 'volume_24h': 32000000000, 'circulating_supply': 19640000, 'total_supply': 19640000, 'max_supply': 21000000, 'rank': 1, 'category': 'Layer 1', 'rating': 'AAA', 'description': 'Bitcoin is the first and most well-known cryptocurrency, created in 2009 by Satoshi Nakamoto. It operates on a decentralized peer-to-peer network using blockchain technology.', 'website': 'https://bitcoin.org', 'blockchain': 'Bitcoin', 'logo_color': '#f7931a', 'is_trending': True},
        {'name': 'Ethereum', 'symbol': 'ETH', 'slug': 'ethereum', 'price': 3456.78, 'change_24h': 1.56, 'change_7d': 3.89, 'market_cap': 415000000000, 'volume_24h': 18000000000, 'circulating_supply': 120150000, 'total_supply': 120150000, 'max_supply': None, 'rank': 2, 'category': 'Layer 1', 'rating': 'AAA', 'description': 'Ethereum is a decentralized, open-source blockchain featuring smart contract functionality. Ether is the native cryptocurrency of the platform.', 'website': 'https://ethereum.org', 'blockchain': 'Ethereum', 'logo_color': '#627eea', 'is_trending': True},
        {'name': 'Tether', 'symbol': 'USDT', 'slug': 'tether', 'price': 1.00, 'change_24h': 0.01, 'change_7d': -0.02, 'market_cap': 110000000000, 'volume_24h': 55000000000, 'circulating_supply': 110000000000, 'total_supply': 110000000000, 'max_supply': None, 'rank': 3, 'category': 'All', 'rating': 'AA', 'description': 'Tether is a stablecoin pegged to the US Dollar. It is widely used in cryptocurrency trading.', 'website': 'https://tether.to', 'blockchain': 'Multi-chain', 'logo_color': '#26a17b', 'is_trending': False},
        {'name': 'BNB', 'symbol': 'BNB', 'slug': 'bnb', 'price': 598.45, 'change_24h': -0.87, 'change_7d': 2.34, 'market_cap': 89000000000, 'volume_24h': 1800000000, 'circulating_supply': 148900000, 'total_supply': 148900000, 'max_supply': 200000000, 'rank': 4, 'category': 'Layer 1', 'rating': 'AA', 'description': 'BNB is the native cryptocurrency of the BNB Chain ecosystem, originally created as a utility token for the Binance exchange.', 'website': 'https://www.bnbchain.org', 'blockchain': 'BNB Chain', 'logo_color': '#f3ba2f', 'is_trending': False},
        {'name': 'Solana', 'symbol': 'SOL', 'slug': 'solana', 'price': 172.34, 'change_24h': 4.56, 'change_7d': 12.34, 'market_cap': 76000000000, 'volume_24h': 3200000000, 'circulating_supply': 441000000, 'total_supply': 577000000, 'max_supply': None, 'rank': 5, 'category': 'Layer 1', 'rating': 'AA', 'description': 'Solana is a high-performance blockchain supporting builders around the world creating crypto apps that scale.', 'website': 'https://solana.com', 'blockchain': 'Solana', 'logo_color': '#9945ff', 'is_trending': True},
        {'name': 'XRP', 'symbol': 'XRP', 'slug': 'xrp', 'price': 0.5234, 'change_24h': -1.23, 'change_7d': -3.45, 'market_cap': 28500000000, 'volume_24h': 1200000000, 'circulating_supply': 54500000000, 'total_supply': 99987000000, 'max_supply': 100000000000, 'rank': 6, 'category': 'All', 'rating': 'A', 'description': 'XRP is a digital payment protocol and cryptocurrency created by Ripple Labs.', 'website': 'https://ripple.com', 'blockchain': 'XRP Ledger', 'logo_color': '#23292f', 'is_trending': False},
        {'name': 'Cardano', 'symbol': 'ADA', 'slug': 'cardano', 'price': 0.4567, 'change_24h': 3.21, 'change_7d': 7.89, 'market_cap': 16200000000, 'volume_24h': 450000000, 'circulating_supply': 35500000000, 'total_supply': 36800000000, 'max_supply': 45000000000, 'rank': 7, 'category': 'Layer 1', 'rating': 'A', 'description': 'Cardano is a proof-of-stake blockchain platform founded on peer-reviewed research.', 'website': 'https://cardano.org', 'blockchain': 'Cardano', 'logo_color': '#0033ad', 'is_trending': False},
        {'name': 'Dogecoin', 'symbol': 'DOGE', 'slug': 'dogecoin', 'price': 0.1234, 'change_24h': -2.45, 'change_7d': -5.67, 'market_cap': 17800000000, 'volume_24h': 980000000, 'circulating_supply': 144200000000, 'total_supply': 144200000000, 'max_supply': None, 'rank': 8, 'category': 'Meme', 'rating': 'BBB', 'description': 'Dogecoin is a cryptocurrency featuring a Shiba Inu dog as its logo. Originally created as a joke, it has gained significant popularity.', 'website': 'https://dogecoin.com', 'blockchain': 'Dogecoin', 'logo_color': '#c2a633', 'is_trending': True},
        {'name': 'Avalanche', 'symbol': 'AVAX', 'slug': 'avalanche', 'price': 35.67, 'change_24h': 5.43, 'change_7d': 8.76, 'market_cap': 13400000000, 'volume_24h': 520000000, 'circulating_supply': 375700000, 'total_supply': 446000000, 'max_supply': 720000000, 'rank': 9, 'category': 'Layer 1', 'rating': 'A', 'description': 'Avalanche is an open-source platform for launching DeFi apps and enterprise blockchain deployments.', 'website': 'https://www.avax.network', 'blockchain': 'Avalanche', 'logo_color': '#e84142', 'is_trending': False},
        {'name': 'Polkadot', 'symbol': 'DOT', 'slug': 'polkadot', 'price': 7.12, 'change_24h': 1.89, 'change_7d': 4.56, 'market_cap': 9800000000, 'volume_24h': 320000000, 'circulating_supply': 1377000000, 'total_supply': 1452000000, 'max_supply': None, 'rank': 10, 'category': 'Layer 1', 'rating': 'A', 'description': 'Polkadot is a multi-chain protocol that enables cross-blockchain transfers.', 'website': 'https://polkadot.network', 'blockchain': 'Polkadot', 'logo_color': '#e6007a', 'is_trending': False},
        {'name': 'Chainlink', 'symbol': 'LINK', 'slug': 'chainlink', 'price': 14.56, 'change_24h': 2.12, 'change_7d': 6.78, 'market_cap': 8500000000, 'volume_24h': 450000000, 'circulating_supply': 583000000, 'total_supply': 1000000000, 'max_supply': 1000000000, 'rank': 11, 'category': 'DeFi', 'rating': 'A', 'description': 'Chainlink is a decentralized oracle network providing real-world data to smart contracts.', 'website': 'https://chain.link', 'blockchain': 'Ethereum', 'logo_color': '#375bd2', 'is_trending': True},
        {'name': 'Polygon', 'symbol': 'MATIC', 'slug': 'polygon', 'price': 0.7234, 'change_24h': -0.56, 'change_7d': 2.34, 'market_cap': 7200000000, 'volume_24h': 380000000, 'circulating_supply': 9960000000, 'total_supply': 10000000000, 'max_supply': 10000000000, 'rank': 12, 'category': 'Layer 2', 'rating': 'A', 'description': 'Polygon is a Layer 2 scaling solution for Ethereum.', 'website': 'https://polygon.technology', 'blockchain': 'Ethereum/Polygon', 'logo_color': '#8247e5', 'is_trending': False},
        {'name': 'Toncoin', 'symbol': 'TON', 'slug': 'toncoin', 'price': 5.89, 'change_24h': 3.45, 'change_7d': 9.12, 'market_cap': 14500000000, 'volume_24h': 280000000, 'circulating_supply': 2460000000, 'total_supply': 5100000000, 'max_supply': None, 'rank': 13, 'category': 'Layer 1', 'rating': 'BBB', 'description': 'Toncoin is the native token of The Open Network, a Layer 1 blockchain initially designed by Telegram.', 'website': 'https://ton.org', 'blockchain': 'TON', 'logo_color': '#0098ea', 'is_trending': False},
        {'name': 'Shiba Inu', 'symbol': 'SHIB', 'slug': 'shiba-inu', 'price': 0.00002345, 'change_24h': -4.56, 'change_7d': -8.90, 'market_cap': 13800000000, 'volume_24h': 650000000, 'circulating_supply': 589000000000000, 'total_supply': 999000000000000, 'max_supply': None, 'rank': 14, 'category': 'Meme', 'rating': 'BB', 'description': 'Shiba Inu is an Ethereum-based meme token.', 'website': 'https://shibatoken.com', 'blockchain': 'Ethereum', 'logo_color': '#fda32b', 'is_trending': False},
        {'name': 'Uniswap', 'symbol': 'UNI', 'slug': 'uniswap', 'price': 7.89, 'change_24h': 1.23, 'change_7d': 3.45, 'market_cap': 5900000000, 'volume_24h': 180000000, 'circulating_supply': 748000000, 'total_supply': 1000000000, 'max_supply': 1000000000, 'rank': 15, 'category': 'DeFi', 'rating': 'A', 'description': 'Uniswap is a decentralized exchange protocol on Ethereum.', 'website': 'https://uniswap.org', 'blockchain': 'Ethereum', 'logo_color': '#ff007a', 'is_trending': False},
        {'name': 'Litecoin', 'symbol': 'LTC', 'slug': 'litecoin', 'price': 72.34, 'change_24h': 0.89, 'change_7d': 1.23, 'market_cap': 5400000000, 'volume_24h': 320000000, 'circulating_supply': 74700000, 'total_supply': 84000000, 'max_supply': 84000000, 'rank': 16, 'category': 'All', 'rating': 'A', 'description': 'Litecoin is a peer-to-peer cryptocurrency created as a lighter alternative to Bitcoin.', 'website': 'https://litecoin.org', 'blockchain': 'Litecoin', 'logo_color': '#345d9d', 'is_trending': False},
        {'name': 'Bitcoin Cash', 'symbol': 'BCH', 'slug': 'bitcoin-cash', 'price': 456.78, 'change_24h': -1.34, 'change_7d': 0.56, 'market_cap': 9000000000, 'volume_24h': 280000000, 'circulating_supply': 19700000, 'total_supply': 19700000, 'max_supply': 21000000, 'rank': 17, 'category': 'All', 'rating': 'BBB', 'description': 'Bitcoin Cash is a fork of Bitcoin focusing on larger block sizes for faster transactions.', 'website': 'https://bitcoincash.org', 'blockchain': 'Bitcoin Cash', 'logo_color': '#0ac18e', 'is_trending': False},
        {'name': 'NEAR Protocol', 'symbol': 'NEAR', 'slug': 'near-protocol', 'price': 6.78, 'change_24h': 6.78, 'change_7d': 15.34, 'market_cap': 7100000000, 'volume_24h': 420000000, 'circulating_supply': 1047000000, 'total_supply': 1190000000, 'max_supply': None, 'rank': 18, 'category': 'Layer 1', 'rating': 'BBB', 'description': 'NEAR Protocol is a Layer 1 blockchain designed for usability.', 'website': 'https://near.org', 'blockchain': 'NEAR', 'logo_color': '#000000', 'is_trending': False},
        {'name': 'Cosmos', 'symbol': 'ATOM', 'slug': 'cosmos', 'price': 8.45, 'change_24h': 2.34, 'change_7d': 5.67, 'market_cap': 3300000000, 'volume_24h': 150000000, 'circulating_supply': 390700000, 'total_supply': 390700000, 'max_supply': None, 'rank': 19, 'category': 'Layer 1', 'rating': 'BBB', 'description': 'Cosmos is an ecosystem of connected blockchains.', 'website': 'https://cosmos.network', 'blockchain': 'Cosmos', 'logo_color': '#2e3148', 'is_trending': False},
        {'name': 'Stellar', 'symbol': 'XLM', 'slug': 'stellar', 'price': 0.1123, 'change_24h': -0.45, 'change_7d': 1.23, 'market_cap': 3200000000, 'volume_24h': 95000000, 'circulating_supply': 28500000000, 'total_supply': 50000000000, 'max_supply': 50000000000, 'rank': 20, 'category': 'All', 'rating': 'BBB', 'description': 'Stellar is an open network for storing and moving money.', 'website': 'https://stellar.org', 'blockchain': 'Stellar', 'logo_color': '#14b6e7', 'is_trending': False},
        {'name': 'Arbitrum', 'symbol': 'ARB', 'slug': 'arbitrum', 'price': 1.12, 'change_24h': 3.45, 'change_7d': 7.89, 'market_cap': 2800000000, 'volume_24h': 320000000, 'circulating_supply': 2500000000, 'total_supply': 10000000000, 'max_supply': 10000000000, 'rank': 21, 'category': 'Layer 2', 'rating': 'BBB', 'description': 'Arbitrum is a Layer 2 scaling solution for Ethereum using optimistic rollups.', 'website': 'https://arbitrum.io', 'blockchain': 'Ethereum/Arbitrum', 'logo_color': '#28a0f0', 'is_trending': False},
        {'name': 'Optimism', 'symbol': 'OP', 'slug': 'optimism', 'price': 2.34, 'change_24h': 1.89, 'change_7d': 4.56, 'market_cap': 2600000000, 'volume_24h': 180000000, 'circulating_supply': 1110000000, 'total_supply': 4294967296, 'max_supply': 4294967296, 'rank': 22, 'category': 'Layer 2', 'rating': 'BBB', 'description': 'Optimism is a Layer 2 optimistic rollup network on Ethereum.', 'website': 'https://optimism.io', 'blockchain': 'Ethereum/Optimism', 'logo_color': '#ff0420', 'is_trending': False},
        {'name': 'Aave', 'symbol': 'AAVE', 'slug': 'aave', 'price': 89.45, 'change_24h': 2.56, 'change_7d': 6.78, 'market_cap': 1300000000, 'volume_24h': 120000000, 'circulating_supply': 14500000, 'total_supply': 16000000, 'max_supply': 16000000, 'rank': 23, 'category': 'DeFi', 'rating': 'A', 'description': 'Aave is a decentralized lending and borrowing protocol.', 'website': 'https://aave.com', 'blockchain': 'Ethereum', 'logo_color': '#b6509e', 'is_trending': False},
        {'name': 'Maker', 'symbol': 'MKR', 'slug': 'maker', 'price': 2890.00, 'change_24h': -0.78, 'change_7d': 2.34, 'market_cap': 2600000000, 'volume_24h': 85000000, 'circulating_supply': 900000, 'total_supply': 1005577, 'max_supply': 1005577, 'rank': 24, 'category': 'DeFi', 'rating': 'A', 'description': 'Maker is the governance token of the MakerDAO protocol.', 'website': 'https://makerdao.com', 'blockchain': 'Ethereum', 'logo_color': '#1aab9b', 'is_trending': False},
        {'name': 'Filecoin', 'symbol': 'FIL', 'slug': 'filecoin', 'price': 5.67, 'change_24h': 4.56, 'change_7d': 9.12, 'market_cap': 2900000000, 'volume_24h': 200000000, 'circulating_supply': 512000000, 'total_supply': 1963000000, 'max_supply': 1963000000, 'rank': 25, 'category': 'All', 'rating': 'BBB', 'description': 'Filecoin is a decentralized storage network.', 'website': 'https://filecoin.io', 'blockchain': 'Filecoin', 'logo_color': '#0090ff', 'is_trending': False},
        {'name': 'Pepe', 'symbol': 'PEPE', 'slug': 'pepe', 'price': 0.00001234, 'change_24h': 12.34, 'change_7d': 25.67, 'market_cap': 5200000000, 'volume_24h': 1200000000, 'circulating_supply': 420690000000000, 'total_supply': 420690000000000, 'max_supply': 420690000000000, 'rank': 26, 'category': 'Meme', 'rating': 'B', 'description': 'Pepe is a meme cryptocurrency inspired by the Pepe the Frog meme.', 'website': 'https://pepecoin.org', 'blockchain': 'Ethereum', 'logo_color': '#3d9b35', 'is_trending': False},
        {'name': 'Aptos', 'symbol': 'APT', 'slug': 'aptos', 'price': 8.90, 'change_24h': 2.34, 'change_7d': 5.67, 'market_cap': 3800000000, 'volume_24h': 150000000, 'circulating_supply': 427000000, 'total_supply': 1089000000, 'max_supply': None, 'rank': 27, 'category': 'Layer 1', 'rating': 'BBB', 'description': 'Aptos is a Layer 1 blockchain built with Move.', 'website': 'https://aptoslabs.com', 'blockchain': 'Aptos', 'logo_color': '#000000', 'is_trending': False},
        {'name': 'Sui', 'symbol': 'SUI', 'slug': 'sui', 'price': 1.56, 'change_24h': 5.67, 'change_7d': 12.34, 'market_cap': 4200000000, 'volume_24h': 350000000, 'circulating_supply': 2690000000, 'total_supply': 10000000000, 'max_supply': 10000000000, 'rank': 28, 'category': 'Layer 1', 'rating': 'BB', 'description': 'Sui is a Layer 1 blockchain powered by Move.', 'website': 'https://sui.io', 'blockchain': 'Sui', 'logo_color': '#6fbcf0', 'is_trending': False},
        {'name': 'Render Token', 'symbol': 'RNDR', 'slug': 'render-token', 'price': 7.89, 'change_24h': 3.45, 'change_7d': 8.90, 'market_cap': 3000000000, 'volume_24h': 180000000, 'circulating_supply': 380000000, 'total_supply': 530000000, 'max_supply': 530000000, 'rank': 29, 'category': 'All', 'rating': 'BB', 'description': 'Render Network is a distributed GPU rendering platform.', 'website': 'https://rendernetwork.com', 'blockchain': 'Ethereum', 'logo_color': '#000000', 'is_trending': False},
        {'name': 'Injective', 'symbol': 'INJ', 'slug': 'injective', 'price': 24.56, 'change_24h': 4.56, 'change_7d': 10.23, 'market_cap': 2200000000, 'volume_24h': 120000000, 'circulating_supply': 89600000, 'total_supply': 100000000, 'max_supply': 100000000, 'rank': 30, 'category': 'DeFi', 'rating': 'BB', 'description': 'Injective is a DeFi-focused Layer 1 blockchain.', 'website': 'https://injective.com', 'blockchain': 'Injective', 'logo_color': '#00f2fe', 'is_trending': False},
    ]

    # Add more coins to reach 50+
    extra_coins = [
        ('Immutable', 'IMX', 'immutable', 2.12, 'NFT', 'BB'),
        ('The Graph', 'GRT', 'the-graph', 0.23, 'DeFi', 'BB'),
        ('Hedera', 'HBAR', 'hedera', 0.078, 'Layer 1', 'BBB'),
        ('Algorand', 'ALGO', 'algorand', 0.18, 'Layer 1', 'BBB'),
        ('VeChain', 'VET', 'vechain', 0.034, 'Layer 1', 'BB'),
        ('Fantom', 'FTM', 'fantom', 0.42, 'Layer 1', 'BB'),
        ('Theta Network', 'THETA', 'theta-network', 1.23, 'All', 'BB'),
        ('Axie Infinity', 'AXS', 'axie-infinity', 7.45, 'NFT', 'BB'),
        ('The Sandbox', 'SAND', 'the-sandbox', 0.45, 'NFT', 'BB'),
        ('Decentraland', 'MANA', 'decentraland', 0.38, 'NFT', 'BB'),
        ('Curve DAO', 'CRV', 'curve-dao', 0.56, 'DeFi', 'A'),
        ('Lido DAO', 'LDO', 'lido-dao', 2.34, 'DeFi', 'A'),
        ('Synthetix', 'SNX', 'synthetix', 3.12, 'DeFi', 'BBB'),
        ('Compound', 'COMP', 'compound', 52.34, 'DeFi', 'A'),
        ('dYdX', 'DYDX', 'dydx', 2.78, 'DeFi', 'BBB'),
        ('Stacks', 'STX', 'stacks', 2.56, 'Layer 2', 'BB'),
        ('Celestia', 'TIA', 'celestia', 12.34, 'Layer 1', 'BB'),
        ('SEI', 'SEI', 'sei', 0.67, 'Layer 1', 'BB'),
        ('Bonk', 'BONK', 'bonk', 0.000023, 'Meme', 'C'),
        ('Floki', 'FLOKI', 'floki', 0.000178, 'Meme', 'C'),
        ('Worldcoin', 'WLD', 'worldcoin', 2.89, 'All', 'BB'),
        ('Jupiter', 'JUP', 'jupiter', 0.89, 'DeFi', 'BB'),
        ('Ondo', 'ONDO', 'ondo', 0.78, 'DeFi', 'B'),
        ('Wormhole', 'W', 'wormhole', 0.56, 'All', 'B'),
        ('Ethena', 'ENA', 'ethena', 0.89, 'DeFi', 'B'),
    ]

    for i, (name, symbol, slug, price, category, rating) in enumerate(extra_coins):
        rank = 31 + i
        mc = price * random.uniform(500000000, 5000000000)
        coins_data.append({
            'name': name, 'symbol': symbol, 'slug': slug,
            'price': price,
            'change_24h': random.uniform(-8, 8),
            'change_7d': random.uniform(-15, 15),
            'market_cap': mc,
            'volume_24h': mc * random.uniform(0.02, 0.1),
            'circulating_supply': mc / price,
            'total_supply': mc / price * random.uniform(1.0, 2.0),
            'max_supply': mc / price * 2 if random.random() > 0.3 else None,
            'rank': rank,
            'category': category,
            'rating': rating,
            'description': f'{name} ({symbol}) is a cryptocurrency project in the {category} space.',
            'website': f'https://{slug}.io',
            'blockchain': 'Ethereum' if category in ['DeFi', 'NFT', 'Layer 2'] else name,
            'logo_color': f'#{random.randint(0, 0xFFFFFF):06x}',
            'is_trending': False,
        })

    for cdata in coins_data:
        # Generate sparkline
        base = cdata['price']
        sparkline = [base * random.uniform(0.9, 1.1) for _ in range(7)]
        cdata['sparkline'] = ','.join(f'{p:.6f}' for p in sparkline)
        if 'fully_diluted_valuation' not in cdata:
            cdata['fully_diluted_valuation'] = cdata['price'] * (cdata.get('max_supply') or cdata['total_supply'])
        coin = Cryptocurrency(**{k: v for k, v in cdata.items()})
        db.session.add(coin)

    # === EXCHANGES ===
    exchanges_data = [
        {'name': 'Binance', 'slug': 'binance', 'trust_score': 10, 'volume_24h': 18500000000, 'num_markets': 1524, 'num_coins': 398, 'visits_monthly': 120.5, 'exchange_type': 'Spot', 'year_established': 2017, 'country': 'Cayman Islands', 'website': 'https://www.binance.com', 'logo_color': '#f3ba2f', 'rank': 1},
        {'name': 'Coinbase', 'slug': 'coinbase', 'trust_score': 10, 'volume_24h': 3200000000, 'num_markets': 632, 'num_coins': 264, 'visits_monthly': 85.2, 'exchange_type': 'Spot', 'year_established': 2012, 'country': 'United States', 'website': 'https://www.coinbase.com', 'logo_color': '#0052ff', 'rank': 2},
        {'name': 'Kraken', 'slug': 'kraken', 'trust_score': 10, 'volume_24h': 1800000000, 'num_markets': 734, 'num_coins': 242, 'visits_monthly': 32.1, 'exchange_type': 'Spot', 'year_established': 2011, 'country': 'United States', 'website': 'https://www.kraken.com', 'logo_color': '#5741d9', 'rank': 3},
        {'name': 'OKX', 'slug': 'okx', 'trust_score': 9, 'volume_24h': 4500000000, 'num_markets': 652, 'num_coins': 348, 'visits_monthly': 45.3, 'exchange_type': 'Spot', 'year_established': 2017, 'country': 'Seychelles', 'website': 'https://www.okx.com', 'logo_color': '#000000', 'rank': 4},
        {'name': 'Bybit', 'slug': 'bybit', 'trust_score': 9, 'volume_24h': 5200000000, 'num_markets': 548, 'num_coins': 312, 'visits_monthly': 38.7, 'exchange_type': 'Spot', 'year_established': 2018, 'country': 'British Virgin Islands', 'website': 'https://www.bybit.com', 'logo_color': '#f7a600', 'rank': 5},
        {'name': 'KuCoin', 'slug': 'kucoin', 'trust_score': 8, 'volume_24h': 1200000000, 'num_markets': 1248, 'num_coins': 756, 'visits_monthly': 18.4, 'exchange_type': 'Spot', 'year_established': 2017, 'country': 'Seychelles', 'website': 'https://www.kucoin.com', 'logo_color': '#23af91', 'rank': 6},
        {'name': 'Gate.io', 'slug': 'gate-io', 'trust_score': 8, 'volume_24h': 980000000, 'num_markets': 1856, 'num_coins': 1524, 'visits_monthly': 12.3, 'exchange_type': 'Spot', 'year_established': 2013, 'country': 'Cayman Islands', 'website': 'https://www.gate.io', 'logo_color': '#17181b', 'rank': 7},
        {'name': 'Bitget', 'slug': 'bitget', 'trust_score': 8, 'volume_24h': 2100000000, 'num_markets': 824, 'num_coins': 612, 'visits_monthly': 22.1, 'exchange_type': 'Spot', 'year_established': 2018, 'country': 'Singapore', 'website': 'https://www.bitget.com', 'logo_color': '#00f0ff', 'rank': 8},
        {'name': 'HTX', 'slug': 'htx', 'trust_score': 7, 'volume_24h': 1500000000, 'num_markets': 924, 'num_coins': 698, 'visits_monthly': 15.6, 'exchange_type': 'Spot', 'year_established': 2013, 'country': 'Seychelles', 'website': 'https://www.htx.com', 'logo_color': '#2daaef', 'rank': 9},
        {'name': 'MEXC', 'slug': 'mexc', 'trust_score': 7, 'volume_24h': 850000000, 'num_markets': 2148, 'num_coins': 1836, 'visits_monthly': 8.9, 'exchange_type': 'Spot', 'year_established': 2018, 'country': 'Singapore', 'website': 'https://www.mexc.com', 'logo_color': '#2354e6', 'rank': 10},
        {'name': 'Binance Futures', 'slug': 'binance-futures', 'trust_score': 10, 'volume_24h': 45000000000, 'num_markets': 324, 'num_coins': 256, 'visits_monthly': 120.5, 'exchange_type': 'Derivatives', 'year_established': 2019, 'country': 'Cayman Islands', 'website': 'https://www.binance.com/futures', 'logo_color': '#f3ba2f', 'rank': 11},
        {'name': 'Bybit Futures', 'slug': 'bybit-futures', 'trust_score': 9, 'volume_24h': 28000000000, 'num_markets': 286, 'num_coins': 224, 'visits_monthly': 38.7, 'exchange_type': 'Derivatives', 'year_established': 2018, 'country': 'British Virgin Islands', 'website': 'https://www.bybit.com', 'logo_color': '#f7a600', 'rank': 12},
        {'name': 'OKX Futures', 'slug': 'okx-futures', 'trust_score': 9, 'volume_24h': 18000000000, 'num_markets': 248, 'num_coins': 198, 'visits_monthly': 45.3, 'exchange_type': 'Derivatives', 'year_established': 2017, 'country': 'Seychelles', 'website': 'https://www.okx.com', 'logo_color': '#000000', 'rank': 13},
        {'name': 'Uniswap V3', 'slug': 'uniswap-v3', 'trust_score': 9, 'volume_24h': 2800000000, 'num_markets': 4521, 'num_coins': 2345, 'visits_monthly': 15.2, 'exchange_type': 'DEX', 'year_established': 2021, 'country': 'Decentralized', 'website': 'https://app.uniswap.org', 'logo_color': '#ff007a', 'rank': 14},
        {'name': 'PancakeSwap', 'slug': 'pancakeswap', 'trust_score': 8, 'volume_24h': 450000000, 'num_markets': 3245, 'num_coins': 1856, 'visits_monthly': 8.4, 'exchange_type': 'DEX', 'year_established': 2020, 'country': 'Decentralized', 'website': 'https://pancakeswap.finance', 'logo_color': '#633001', 'rank': 15},
        {'name': 'dYdX Exchange', 'slug': 'dydx-exchange', 'trust_score': 8, 'volume_24h': 680000000, 'num_markets': 86, 'num_coins': 78, 'visits_monthly': 5.2, 'exchange_type': 'DEX', 'year_established': 2019, 'country': 'Decentralized', 'website': 'https://dydx.exchange', 'logo_color': '#6966ff', 'rank': 16},
        {'name': 'Crypto.com', 'slug': 'crypto-com', 'trust_score': 9, 'volume_24h': 980000000, 'num_markets': 456, 'num_coins': 312, 'visits_monthly': 25.4, 'exchange_type': 'Spot', 'year_established': 2016, 'country': 'Singapore', 'website': 'https://crypto.com', 'logo_color': '#103f68', 'rank': 17},
        {'name': 'Gemini', 'slug': 'gemini', 'trust_score': 9, 'volume_24h': 320000000, 'num_markets': 186, 'num_coins': 124, 'visits_monthly': 6.8, 'exchange_type': 'Spot', 'year_established': 2014, 'country': 'United States', 'website': 'https://gemini.com', 'logo_color': '#00dcfa', 'rank': 18},
        {'name': 'Bitstamp', 'slug': 'bitstamp', 'trust_score': 9, 'volume_24h': 280000000, 'num_markets': 156, 'num_coins': 86, 'visits_monthly': 4.5, 'exchange_type': 'Spot', 'year_established': 2011, 'country': 'Luxembourg', 'website': 'https://bitstamp.net', 'logo_color': '#2e7d32', 'rank': 19},
        {'name': 'Bitfinex', 'slug': 'bitfinex', 'trust_score': 8, 'volume_24h': 180000000, 'num_markets': 498, 'num_coins': 198, 'visits_monthly': 3.2, 'exchange_type': 'Spot', 'year_established': 2012, 'country': 'British Virgin Islands', 'website': 'https://bitfinex.com', 'logo_color': '#16b157', 'rank': 20},
    ]

    for edata in exchanges_data:
        edata['description'] = f"{edata['name']} is a {'decentralized' if edata['exchange_type'] == 'DEX' else 'centralized'} cryptocurrency exchange established in {edata['year_established']}."
        exchange = Exchange(**edata)
        db.session.add(exchange)

    db.session.flush()

    # === TRADING PAIRS ===
    base_pairs = ['BTC', 'ETH', 'BNB', 'SOL', 'XRP', 'ADA', 'DOGE', 'AVAX', 'DOT', 'LINK',
                  'MATIC', 'UNI', 'LTC', 'BCH', 'NEAR', 'ATOM', 'FIL', 'SHIB', 'ARB', 'OP']
    quotes = ['USDT', 'USDC', 'BTC', 'ETH']
    prices_map = {c['symbol']: c['price'] for c in coins_data}

    for exchange in Exchange.query.filter(Exchange.exchange_type.in_(['Spot', 'DEX'])).limit(10).all():
        num_pairs = random.randint(10, 20)
        for base in random.sample(base_pairs, min(num_pairs, len(base_pairs))):
            for quote in random.sample(quotes, random.randint(1, 3)):
                if base == quote:
                    continue
                base_price = prices_map.get(base, 1.0)
                quote_price = prices_map.get(quote, 1.0)
                pair_price = base_price / quote_price if quote != 'USDT' and quote != 'USDC' else base_price
                pair = TradingPair(
                    exchange_id=exchange.id,
                    pair=f'{base}/{quote}',
                    base=base,
                    quote=quote,
                    price=pair_price,
                    volume_24h=random.uniform(1000000, 500000000),
                    spread=random.uniform(0.001, 0.05)
                )
                db.session.add(pair)

    # === ARTICLES ===
    articles_data = [
        {'title': 'Bitcoin Surges Past $67,000 as Institutional Demand Grows', 'slug': 'bitcoin-surges-past-67000', 'summary': 'Bitcoin reaches new monthly highs driven by ETF inflows and growing institutional adoption.', 'category': 'Market Analysis', 'days_ago': 1},
        {'title': 'Ethereum Layer 2 Ecosystem: A Comprehensive Analysis', 'slug': 'ethereum-layer-2-ecosystem-analysis', 'summary': 'An in-depth look at the growing Layer 2 landscape including Arbitrum, Optimism, and zkSync.', 'category': 'Token Report', 'days_ago': 2},
        {'title': 'DeFi Total Value Locked Reaches New Highs in 2024', 'slug': 'defi-tvl-new-highs-2024', 'summary': 'The DeFi sector sees renewed growth with TVL surpassing $100 billion across major protocols.', 'category': 'Industry Report', 'days_ago': 3},
        {'title': 'Solana Ecosystem Growth: From Meme Coins to DeFi', 'slug': 'solana-ecosystem-growth-2024', 'summary': 'Analyzing how Solana has expanded beyond meme coins to become a major DeFi hub.', 'category': 'Token Report', 'days_ago': 4},
        {'title': 'Binance vs Coinbase: Exchange Comparison 2024', 'slug': 'binance-vs-coinbase-comparison', 'summary': 'A detailed comparison of the two largest cryptocurrency exchanges by volume and features.', 'category': 'Exchange Report', 'days_ago': 5},
        {'title': 'The Rise of Real World Assets (RWA) in Crypto', 'slug': 'rise-of-rwa-in-crypto', 'summary': 'How tokenized real-world assets are bridging traditional finance and blockchain technology.', 'category': 'Industry Report', 'days_ago': 6},
        {'title': 'NFT Market Recovery: Key Trends and Projects', 'slug': 'nft-market-recovery-trends', 'summary': 'The NFT market shows signs of recovery with new utility-focused projects leading the way.', 'category': 'Market Analysis', 'days_ago': 7},
        {'title': 'Cardano Hydra: Scaling Solution Deep Dive', 'slug': 'cardano-hydra-scaling-deep-dive', 'summary': 'Technical analysis of Cardano Hydra Layer 2 scaling protocol and its implications.', 'category': 'Token Report', 'days_ago': 8},
        {'title': 'Crypto Regulation Update: Global Policy Landscape', 'slug': 'crypto-regulation-global-update', 'summary': 'Overview of recent regulatory developments across major jurisdictions.', 'category': 'Industry Report', 'days_ago': 10},
        {'title': 'Avalanche Subnets: Custom Blockchain Networks', 'slug': 'avalanche-subnets-custom-chains', 'summary': 'How Avalanche Subnets are enabling customized blockchain solutions for enterprises.', 'category': 'Token Report', 'days_ago': 12},
        {'title': 'Bitcoin Halving Impact: Historical Analysis', 'slug': 'bitcoin-halving-impact-analysis', 'summary': 'Analyzing price patterns around Bitcoin halving events and what to expect.', 'category': 'Market Analysis', 'days_ago': 14},
        {'title': 'Stablecoin Market: USDT vs USDC vs DAI', 'slug': 'stablecoin-market-comparison', 'summary': 'Comparing the major stablecoins by market cap, backing, and use cases.', 'category': 'Industry Report', 'days_ago': 15},
        {'title': 'Cosmos Inter-Blockchain Communication Protocol', 'slug': 'cosmos-ibc-protocol-analysis', 'summary': 'Deep dive into how IBC enables interoperability in the Cosmos ecosystem.', 'category': 'Token Report', 'days_ago': 18},
        {'title': 'Decentralized Exchange Landscape Q4 2024', 'slug': 'dex-landscape-q4-2024', 'summary': 'Market share analysis of major DEXes including Uniswap, PancakeSwap, and Jupiter.', 'category': 'Exchange Report', 'days_ago': 20},
        {'title': 'AI and Blockchain: Convergence of Technologies', 'slug': 'ai-blockchain-convergence', 'summary': 'How AI tokens and projects are creating new use cases at the intersection of AI and crypto.', 'category': 'Industry Report', 'days_ago': 22},
        {'title': 'Polkadot Parachain Ecosystem Overview', 'slug': 'polkadot-parachain-ecosystem', 'summary': 'Status update on the Polkadot parachain ecosystem and key projects building on it.', 'category': 'Token Report', 'days_ago': 25},
        {'title': 'Crypto Market Cycles: Where Are We Now?', 'slug': 'crypto-market-cycles-analysis', 'summary': 'Technical and on-chain analysis to determine the current market cycle phase.', 'category': 'Market Analysis', 'days_ago': 28},
        {'title': 'KuCoin Security Audit Report 2024', 'slug': 'kucoin-security-audit-2024', 'summary': 'Annual security assessment of KuCoin exchange covering reserves and infrastructure.', 'category': 'Exchange Report', 'days_ago': 30},
        {'title': 'Liquid Staking Derivatives: Market Overview', 'slug': 'liquid-staking-derivatives-overview', 'summary': 'Analysis of the liquid staking sector including Lido, Rocket Pool, and emerging protocols.', 'category': 'Industry Report', 'days_ago': 32},
        {'title': 'Chainlink CCIP: Cross-Chain Interoperability', 'slug': 'chainlink-ccip-cross-chain', 'summary': 'How Chainlink CCIP is becoming the standard for secure cross-chain communication.', 'category': 'Token Report', 'days_ago': 35},
    ]

    for adata in articles_data:
        content = f"""<p>{adata['summary']}</p>
<h2>Key Findings</h2>
<p>Our research team has conducted extensive analysis on this topic. The data shows significant trends that market participants should be aware of.</p>
<h2>Market Impact</h2>
<p>The implications of these findings are far-reaching and could affect both short-term trading strategies and long-term investment decisions in the cryptocurrency market.</p>
<h2>Conclusion</h2>
<p>Based on our analysis, we recommend monitoring these developments closely as they unfold over the coming weeks and months.</p>"""
        article = Article(
            title=adata['title'],
            slug=adata['slug'],
            summary=adata['summary'],
            content=content,
            author='TokenInsight Research',
            category=adata['category'],
            thumbnail_color=f'#{random.randint(0, 0xFFFFFF):06x}',
            published_at=datetime.utcnow() - timedelta(days=adata['days_ago'])
        )
        db.session.add(article)

    # === DEFI PROTOCOLS ===
    defi_data = [
        {'name': 'Lido', 'slug': 'lido', 'category': 'Liquid Staking', 'tvl': 32500000000, 'change_24h': 0.45, 'change_7d': 2.34, 'market_cap': 2100000000, 'blockchain': 'Ethereum', 'logo_color': '#00a3ff', 'rank': 1},
        {'name': 'Aave', 'slug': 'aave-protocol', 'category': 'Lending', 'tvl': 12800000000, 'change_24h': 1.23, 'change_7d': 3.45, 'market_cap': 1300000000, 'blockchain': 'Multi-chain', 'logo_color': '#b6509e', 'rank': 2},
        {'name': 'MakerDAO', 'slug': 'makerdao', 'category': 'Lending', 'tvl': 8900000000, 'change_24h': -0.34, 'change_7d': 1.23, 'market_cap': 2600000000, 'blockchain': 'Ethereum', 'logo_color': '#1aab9b', 'rank': 3},
        {'name': 'Uniswap', 'slug': 'uniswap-protocol', 'category': 'DEX', 'tvl': 5600000000, 'change_24h': 2.12, 'change_7d': 5.67, 'market_cap': 5900000000, 'blockchain': 'Multi-chain', 'logo_color': '#ff007a', 'rank': 4},
        {'name': 'Rocket Pool', 'slug': 'rocket-pool', 'category': 'Liquid Staking', 'tvl': 4200000000, 'change_24h': 0.67, 'change_7d': 1.89, 'market_cap': 800000000, 'blockchain': 'Ethereum', 'logo_color': '#ff6e30', 'rank': 5},
        {'name': 'Curve Finance', 'slug': 'curve-finance', 'category': 'DEX', 'tvl': 3800000000, 'change_24h': -0.89, 'change_7d': -2.34, 'market_cap': 520000000, 'blockchain': 'Multi-chain', 'logo_color': '#ff0000', 'rank': 6},
        {'name': 'Compound', 'slug': 'compound-protocol', 'category': 'Lending', 'tvl': 2900000000, 'change_24h': 0.45, 'change_7d': 2.12, 'market_cap': 450000000, 'blockchain': 'Ethereum', 'logo_color': '#00d395', 'rank': 7},
        {'name': 'Convex Finance', 'slug': 'convex-finance', 'category': 'Yield', 'tvl': 2500000000, 'change_24h': -0.23, 'change_7d': 0.89, 'market_cap': 320000000, 'blockchain': 'Ethereum', 'logo_color': '#3a82f7', 'rank': 8},
        {'name': 'Eigenlayer', 'slug': 'eigenlayer', 'category': 'Staking', 'tvl': 12000000000, 'change_24h': 3.45, 'change_7d': 8.90, 'market_cap': 0, 'blockchain': 'Ethereum', 'logo_color': '#1a0e5a', 'rank': 9},
        {'name': 'JustLend', 'slug': 'justlend', 'category': 'Lending', 'tvl': 6800000000, 'change_24h': 0.12, 'change_7d': 0.56, 'market_cap': 0, 'blockchain': 'Tron', 'logo_color': '#ff0013', 'rank': 10},
        {'name': 'Instadapp', 'slug': 'instadapp', 'category': 'Yield', 'tvl': 2200000000, 'change_24h': 0.89, 'change_7d': 3.45, 'market_cap': 180000000, 'blockchain': 'Multi-chain', 'logo_color': '#3f75ff', 'rank': 11},
        {'name': 'SushiSwap', 'slug': 'sushiswap', 'category': 'DEX', 'tvl': 980000000, 'change_24h': -1.23, 'change_7d': -3.45, 'market_cap': 210000000, 'blockchain': 'Multi-chain', 'logo_color': '#fa52a0', 'rank': 12},
        {'name': 'Balancer', 'slug': 'balancer', 'category': 'DEX', 'tvl': 1200000000, 'change_24h': 0.34, 'change_7d': 1.23, 'market_cap': 250000000, 'blockchain': 'Multi-chain', 'logo_color': '#1e1e1e', 'rank': 13},
        {'name': 'GMX', 'slug': 'gmx', 'category': 'Derivatives', 'tvl': 580000000, 'change_24h': 2.34, 'change_7d': 5.67, 'market_cap': 450000000, 'blockchain': 'Arbitrum', 'logo_color': '#4c47f5', 'rank': 14},
        {'name': 'Pendle', 'slug': 'pendle', 'category': 'Yield', 'tvl': 4500000000, 'change_24h': 5.67, 'change_7d': 15.34, 'market_cap': 650000000, 'blockchain': 'Multi-chain', 'logo_color': '#0ff', 'rank': 15},
        {'name': 'Morpho', 'slug': 'morpho', 'category': 'Lending', 'tvl': 1800000000, 'change_24h': 1.23, 'change_7d': 4.56, 'market_cap': 0, 'blockchain': 'Ethereum', 'logo_color': '#2c3e50', 'rank': 16},
        {'name': 'Stargate', 'slug': 'stargate', 'category': 'Bridge', 'tvl': 650000000, 'change_24h': -0.56, 'change_7d': 1.23, 'market_cap': 120000000, 'blockchain': 'Multi-chain', 'logo_color': '#000000', 'rank': 17},
        {'name': 'Across Protocol', 'slug': 'across-protocol', 'category': 'Bridge', 'tvl': 420000000, 'change_24h': 1.89, 'change_7d': 5.67, 'market_cap': 85000000, 'blockchain': 'Multi-chain', 'logo_color': '#6cf9d8', 'rank': 18},
        {'name': 'Yearn Finance', 'slug': 'yearn-finance', 'category': 'Yield', 'tvl': 350000000, 'change_24h': 0.12, 'change_7d': -0.89, 'market_cap': 240000000, 'blockchain': 'Ethereum', 'logo_color': '#006ae3', 'rank': 19},
        {'name': 'Maple Finance', 'slug': 'maple-finance', 'category': 'Lending', 'tvl': 280000000, 'change_24h': 2.34, 'change_7d': 6.78, 'market_cap': 95000000, 'blockchain': 'Ethereum', 'logo_color': '#00c48c', 'rank': 20},
    ]

    for ddata in defi_data:
        protocol = DeFiProtocol(**ddata)
        db.session.add(protocol)

    db.session.commit()
