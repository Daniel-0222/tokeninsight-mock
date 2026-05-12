from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()


class Cryptocurrency(db.Model):
    __tablename__ = 'cryptocurrencies'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    symbol = db.Column(db.String(20), nullable=False)
    slug = db.Column(db.String(100), unique=True, nullable=False)
    price = db.Column(db.Float, default=0.0)
    change_24h = db.Column(db.Float, default=0.0)
    change_7d = db.Column(db.Float, default=0.0)
    market_cap = db.Column(db.Float, default=0.0)
    volume_24h = db.Column(db.Float, default=0.0)
    circulating_supply = db.Column(db.Float, default=0.0)
    total_supply = db.Column(db.Float, default=0.0)
    max_supply = db.Column(db.Float, nullable=True)
    fully_diluted_valuation = db.Column(db.Float, nullable=True)
    rank = db.Column(db.Integer, default=0)
    category = db.Column(db.String(50), default='All')  # All, DeFi, NFT, Layer 1, Layer 2, Meme
    rating = db.Column(db.String(5), nullable=True)  # AAA, AA, A, BBB, BB, B, C
    description = db.Column(db.Text, nullable=True)
    website = db.Column(db.String(255), nullable=True)
    blockchain = db.Column(db.String(100), nullable=True)
    contract_address = db.Column(db.String(255), nullable=True)
    logo_color = db.Column(db.String(7), default='#4c6ef5')  # hex color for placeholder logo
    sparkline = db.Column(db.Text, nullable=True)  # comma-separated price points
    is_trending = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'symbol': self.symbol,
            'slug': self.slug,
            'price': self.price,
            'change_24h': self.change_24h,
            'change_7d': self.change_7d,
            'market_cap': self.market_cap,
            'volume_24h': self.volume_24h,
            'circulating_supply': self.circulating_supply,
            'total_supply': self.total_supply,
            'max_supply': self.max_supply,
            'fully_diluted_valuation': self.fully_diluted_valuation,
            'rank': self.rank,
            'category': self.category,
            'rating': self.rating,
            'description': self.description,
            'website': self.website,
            'blockchain': self.blockchain,
            'contract_address': self.contract_address,
            'logo_color': self.logo_color,
            'is_trending': self.is_trending,
        }


class Exchange(db.Model):
    __tablename__ = 'exchanges'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    slug = db.Column(db.String(100), unique=True, nullable=False)
    trust_score = db.Column(db.Integer, default=5)  # 1-10
    volume_24h = db.Column(db.Float, default=0.0)
    num_markets = db.Column(db.Integer, default=0)
    num_coins = db.Column(db.Integer, default=0)
    visits_monthly = db.Column(db.Float, default=0.0)  # millions
    exchange_type = db.Column(db.String(20), default='Spot')  # Spot, Derivatives, DEX
    year_established = db.Column(db.Integer, nullable=True)
    country = db.Column(db.String(100), nullable=True)
    website = db.Column(db.String(255), nullable=True)
    description = db.Column(db.Text, nullable=True)
    logo_color = db.Column(db.String(7), default='#4c6ef5')
    rank = db.Column(db.Integer, default=0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'slug': self.slug,
            'trust_score': self.trust_score,
            'volume_24h': self.volume_24h,
            'num_markets': self.num_markets,
            'num_coins': self.num_coins,
            'visits_monthly': self.visits_monthly,
            'exchange_type': self.exchange_type,
            'year_established': self.year_established,
            'country': self.country,
            'website': self.website,
        }


class TradingPair(db.Model):
    __tablename__ = 'trading_pairs'

    id = db.Column(db.Integer, primary_key=True)
    exchange_id = db.Column(db.Integer, db.ForeignKey('exchanges.id'), nullable=False)
    pair = db.Column(db.String(30), nullable=False)  # e.g. BTC/USDT
    base = db.Column(db.String(10), nullable=False)
    quote = db.Column(db.String(10), nullable=False)
    price = db.Column(db.Float, default=0.0)
    volume_24h = db.Column(db.Float, default=0.0)
    spread = db.Column(db.Float, default=0.01)

    exchange = db.relationship('Exchange', backref=db.backref('trading_pairs', lazy='dynamic'))


class Article(db.Model):
    __tablename__ = 'articles'

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(255), nullable=False)
    slug = db.Column(db.String(255), unique=True, nullable=False)
    summary = db.Column(db.Text, nullable=True)
    content = db.Column(db.Text, nullable=True)
    author = db.Column(db.String(100), default='TokenInsight Research')
    category = db.Column(db.String(50), default='Market Analysis')
    thumbnail_color = db.Column(db.String(7), default='#4c6ef5')
    published_at = db.Column(db.DateTime, default=datetime.utcnow)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'slug': self.slug,
            'summary': self.summary,
            'content': self.content,
            'author': self.author,
            'category': self.category,
            'published_at': self.published_at.isoformat() if self.published_at else None,
        }


class DeFiProtocol(db.Model):
    __tablename__ = 'defi_protocols'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    slug = db.Column(db.String(100), unique=True, nullable=False)
    category = db.Column(db.String(50), default='DEX')  # DEX, Lending, Yield, Bridge, Staking, Derivatives, Insurance, Liquid Staking
    tvl = db.Column(db.Float, default=0.0)
    change_24h = db.Column(db.Float, default=0.0)
    change_7d = db.Column(db.Float, default=0.0)
    market_cap = db.Column(db.Float, default=0.0)
    blockchain = db.Column(db.String(100), default='Ethereum')
    logo_color = db.Column(db.String(7), default='#4c6ef5')
    rank = db.Column(db.Integer, default=0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'slug': self.slug,
            'category': self.category,
            'tvl': self.tvl,
            'change_24h': self.change_24h,
            'change_7d': self.change_7d,
            'market_cap': self.market_cap,
            'blockchain': self.blockchain,
        }
