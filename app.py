from flask import Flask, render_template, request, jsonify
from models import db, Cryptocurrency, Exchange, TradingPair, Article, DeFiProtocol
import os

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///tokeninsight.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db.init_app(app)


def format_number(value):
    if value is None:
        return 'N/A'
    if value >= 1_000_000_000_000:
        return f'${value/1_000_000_000_000:.2f}T'
    elif value >= 1_000_000_000:
        return f'${value/1_000_000_000:.2f}B'
    elif value >= 1_000_000:
        return f'${value/1_000_000:.2f}M'
    elif value >= 1_000:
        return f'${value/1_000:.2f}K'
    else:
        return f'${value:.2f}'


def format_supply(value):
    if value is None:
        return 'N/A'
    if value >= 1_000_000_000:
        return f'{value/1_000_000_000:.2f}B'
    elif value >= 1_000_000:
        return f'{value/1_000_000:.2f}M'
    elif value >= 1_000:
        return f'{value/1_000:.2f}K'
    else:
        return f'{value:.2f}'


def format_price(value):
    if value is None:
        return 'N/A'
    if value >= 1000:
        return f'${value:,.2f}'
    elif value >= 1:
        return f'${value:.4f}'
    elif value >= 0.01:
        return f'${value:.6f}'
    else:
        return f'${value:.8f}'


app.jinja_env.filters['format_number'] = format_number
app.jinja_env.filters['format_supply'] = format_supply
app.jinja_env.filters['format_price'] = format_price


@app.route('/')
def index():
    trending = Cryptocurrency.query.filter_by(is_trending=True).order_by(Cryptocurrency.rank).limit(5).all()
    top_coins = Cryptocurrency.query.order_by(Cryptocurrency.rank).limit(20).all()
    gainers = Cryptocurrency.query.order_by(Cryptocurrency.change_24h.desc()).limit(5).all()
    losers = Cryptocurrency.query.order_by(Cryptocurrency.change_24h.asc()).limit(5).all()
    latest_articles = Article.query.order_by(Article.published_at.desc()).limit(5).all()
    total_market_cap = sum(c.market_cap for c in Cryptocurrency.query.all())
    total_volume = sum(c.volume_24h for c in Cryptocurrency.query.all())
    btc = Cryptocurrency.query.filter_by(symbol='BTC').first()
    btc_dominance = (btc.market_cap / total_market_cap * 100) if btc and total_market_cap > 0 else 0
    num_coins = Cryptocurrency.query.count()
    return render_template('index.html',
                           trending=trending,
                           top_coins=top_coins,
                           gainers=gainers,
                           losers=losers,
                           latest_articles=latest_articles,
                           total_market_cap=total_market_cap,
                           total_volume=total_volume,
                           btc_dominance=btc_dominance,
                           num_coins=num_coins)


@app.route('/cryptocurrencies')
def cryptocurrencies():
    page = request.args.get('page', 1, type=int)
    per_page = 20
    category = request.args.get('category', 'All')
    sort_by = request.args.get('sort', 'rank')
    order = request.args.get('order', 'asc')

    query = Cryptocurrency.query
    if category != 'All':
        query = query.filter_by(category=category)

    sort_col = getattr(Cryptocurrency, sort_by, Cryptocurrency.rank)
    if order == 'desc':
        query = query.order_by(sort_col.desc())
    else:
        query = query.order_by(sort_col.asc())

    total = query.count()
    coins = query.offset((page - 1) * per_page).limit(per_page).all()
    total_pages = (total + per_page - 1) // per_page

    return render_template('cryptocurrencies.html',
                           coins=coins,
                           page=page,
                           total_pages=total_pages,
                           category=category,
                           sort_by=sort_by,
                           order=order)


@app.route('/coins/<slug>')
def coin_detail(slug):
    coin = Cryptocurrency.query.filter_by(slug=slug).first()
    if not coin:
        # Auto-create fallback
        coin = Cryptocurrency(
            name=slug.replace('-', ' ').title(),
            symbol=slug[:4].upper(),
            slug=slug,
            price=1.23,
            change_24h=2.5,
            change_7d=-1.2,
            market_cap=500000000,
            volume_24h=50000000,
            circulating_supply=100000000,
            total_supply=200000000,
            rank=999,
            category='All',
            rating='B',
            description=f'{slug.replace("-", " ").title()} is a cryptocurrency.',
            logo_color='#6366f1'
        )
        db.session.add(coin)
        db.session.commit()
    related = Cryptocurrency.query.filter(
        Cryptocurrency.category == coin.category,
        Cryptocurrency.id != coin.id
    ).order_by(Cryptocurrency.rank).limit(5).all()
    return render_template('coin_detail.html', coin=coin, related=related)


@app.route('/exchanges')
def exchanges():
    exchange_type = request.args.get('type', 'All')
    sort_by = request.args.get('sort', 'rank')
    order = request.args.get('order', 'asc')

    query = Exchange.query
    if exchange_type != 'All':
        query = query.filter_by(exchange_type=exchange_type)

    sort_col = getattr(Exchange, sort_by, Exchange.rank)
    if order == 'desc':
        query = query.order_by(sort_col.desc())
    else:
        query = query.order_by(sort_col.asc())

    exchanges_list = query.all()
    return render_template('exchanges.html',
                           exchanges=exchanges_list,
                           exchange_type=exchange_type,
                           sort_by=sort_by,
                           order=order)


@app.route('/exchanges/<slug>')
def exchange_detail(slug):
    exchange = Exchange.query.filter_by(slug=slug).first()
    if not exchange:
        exchange = Exchange(
            name=slug.replace('-', ' ').title(),
            slug=slug,
            trust_score=6,
            volume_24h=1000000000,
            num_markets=200,
            num_coins=100,
            visits_monthly=5.0,
            exchange_type='Spot',
            year_established=2020,
            country='Unknown',
            rank=99
        )
        db.session.add(exchange)
        db.session.commit()
    pairs = TradingPair.query.filter_by(exchange_id=exchange.id).limit(20).all()
    return render_template('exchange_detail.html', exchange=exchange, pairs=pairs)


@app.route('/ratings')
def ratings():
    rating_filter = request.args.get('rating', 'All')
    query = Cryptocurrency.query.filter(Cryptocurrency.rating.isnot(None))
    if rating_filter != 'All':
        query = query.filter_by(rating=rating_filter)
    coins = query.order_by(Cryptocurrency.rank).all()
    return render_template('ratings.html', coins=coins, rating_filter=rating_filter)


@app.route('/research')
def research():
    page = request.args.get('page', 1, type=int)
    per_page = 10
    category = request.args.get('category', 'All')

    query = Article.query
    if category != 'All':
        query = query.filter_by(category=category)

    query = query.order_by(Article.published_at.desc())
    total = query.count()
    articles = query.offset((page - 1) * per_page).limit(per_page).all()
    total_pages = (total + per_page - 1) // per_page

    return render_template('research.html',
                           articles=articles,
                           page=page,
                           total_pages=total_pages,
                           category=category)


@app.route('/research/<slug>')
def article_detail(slug):
    article = Article.query.filter_by(slug=slug).first()
    if not article:
        article = Article(
            title=slug.replace('-', ' ').title(),
            slug=slug,
            summary='This article provides analysis on the topic.',
            content='<p>Full article content would appear here with detailed analysis.</p>',
            author='TokenInsight Research',
            category='Market Analysis'
        )
        db.session.add(article)
        db.session.commit()
    related = Article.query.filter(
        Article.category == article.category,
        Article.id != article.id
    ).order_by(Article.published_at.desc()).limit(5).all()
    return render_template('article_detail.html', article=article, related=related)


@app.route('/defi')
def defi():
    category = request.args.get('category', 'All')
    sort_by = request.args.get('sort', 'tvl')
    order = request.args.get('order', 'desc')

    query = DeFiProtocol.query
    if category != 'All':
        query = query.filter_by(category=category)

    sort_col = getattr(DeFiProtocol, sort_by, DeFiProtocol.tvl)
    if order == 'desc':
        query = query.order_by(sort_col.desc())
    else:
        query = query.order_by(sort_col.asc())

    protocols = query.all()
    return render_template('defi.html', protocols=protocols, category=category, sort_by=sort_by, order=order)


@app.route('/search')
def search():
    q = request.args.get('q', '').strip()
    if not q:
        return render_template('search_results.html', query='', coins=[], exchanges=[], articles=[])

    coins = Cryptocurrency.query.filter(
        db.or_(
            Cryptocurrency.name.ilike(f'%{q}%'),
            Cryptocurrency.symbol.ilike(f'%{q}%')
        )
    ).order_by(Cryptocurrency.rank).limit(10).all()

    exchanges_list = Exchange.query.filter(
        Exchange.name.ilike(f'%{q}%')
    ).order_by(Exchange.rank).limit(10).all()

    articles = Article.query.filter(
        db.or_(
            Article.title.ilike(f'%{q}%'),
            Article.summary.ilike(f'%{q}%')
        )
    ).order_by(Article.published_at.desc()).limit(10).all()

    return render_template('search_results.html',
                           query=q,
                           coins=coins,
                           exchanges=exchanges_list,
                           articles=articles)


# === ENV SUPPORT ROUTES ===

@app.route('/_env/reset', methods=['POST'])
def env_reset():
    db.drop_all()
    db.create_all()
    from seed_data import seed_all
    seed_all(db)
    return jsonify({'status': 'ok', 'message': 'Database reset to initial state'})


@app.route('/_env/state')
def env_state():
    coins = [c.to_dict() for c in Cryptocurrency.query.order_by(Cryptocurrency.rank).all()]
    exchanges_data = [e.to_dict() for e in Exchange.query.order_by(Exchange.rank).all()]
    return jsonify({
        'coins_count': len(coins),
        'exchanges_count': len(exchanges_data),
        'coins': coins,
        'exchanges': exchanges_data
    })


@app.route('/_env/set_price', methods=['POST'])
def env_set_price():
    data = request.get_json()
    symbol = data.get('symbol')
    price = data.get('price')
    if not symbol or price is None:
        return jsonify({'error': 'symbol and price required'}), 400
    coin = Cryptocurrency.query.filter_by(symbol=symbol.upper()).first()
    if not coin:
        return jsonify({'error': f'coin {symbol} not found'}), 404
    coin.price = float(price)
    db.session.commit()
    return jsonify({'status': 'ok', 'symbol': coin.symbol, 'new_price': coin.price})


def init_db():
    with app.app_context():
        if not os.path.exists('instance/tokeninsight.db'):
            db.create_all()
            from seed_data import seed_all
            seed_all(db)
        else:
            db.create_all()


if __name__ == '__main__':
    init_db()
    app.run(host='0.0.0.0', port=5000, debug=True)
