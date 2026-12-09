import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
from plotly.subplots import make_subplots

st.set_page_config(page_title="AstraTrade | Terminal",layout="wide",initial_sidebar_state="expanded")
st.markdown("""<style>
.stApp {background:radial-gradient(ellipse at 75% 0%,#14223d 0%,#080b13 45%);color:#e6edf9}
header[data-testid="stHeader"] {background:transparent}
.block-container {padding-top:1.5rem;max-width:1500px}
[data-testid="stSidebar"] {background:#0b1220;border-right:1px solid #26334c}
[data-testid="stMetric"] {background:linear-gradient(145deg,#142139,#0c1321);border:1px solid #26354e;border-radius:14px;padding:15px;transition:transform .2s,border-color .2s}
[data-testid="stMetric"]:hover {transform:translateY(-3px);border-color:#53d6ee}
[data-testid="stDataFrame"] {border:1px solid #26354e;border-radius:12px}
.stButton button {border-radius:10px;border:1px solid #3d6582;transition:background .2s}
.stButton button:hover {background:#18354b}
.hero {padding:22px 25px;border:1px solid #284765;border-radius:16px;background:linear-gradient(110deg,#0e1d31,#152f45);margin-bottom:16px}
.hero h1 {margin:0;color:#e9faff;font-size:32px;letter-spacing:.09em}
.hero p {color:#9fb9d4;margin:8px 0 0}
.mode {color:#55dce9;font:600 12px monospace;letter-spacing:.15em}
</style>""",unsafe_allow_html=True)
st.markdown('<div class="hero"><span class="mode">ASTRA SYSTEM / SIMULATION MODE</span><h1>ASTRATRADE TERMINAL</h1><p>Market workspace &bull; Technical indicators &bull; Local desktop edition</p></div>',unsafe_allow_html=True)
st.warning("SIMULATED DATA — not live quotes, not a trained AI model, no real orders or broker connection.")
SYMBOLS={"BTCUSD":70500,"ETHUSD":3512,"XAUUSD":2342,"EURUSD":1.0843,"AAVEUSD":114.75,"ADAUSD":0.2723,"BCHUSD":477.81,"BNBUSD":580,"ALGOUSD":0.0874,"APEUSD":0.0909,"ARBUSD":0.0909}
FRAMES={"1m":"min","5m":"5min","15m":"15min","30m":"30min","1h":"h","4h":"4h","1D":"D"}
with st.sidebar:
    st.title("Market Watch")
    symbol=st.selectbox("Instrument",list(SYMBOLS))
    frame=st.selectbox("Timeframe",list(FRAMES),index=4)
    bars=st.slider("Candles",100,500,200,50)
    chart_type=st.selectbox("Chart style",["Candles","Line","OHLC"])
    overlays=st.multiselect("Indicators",["EMA 20","EMA 50","RSI 14","MACD"],default=["EMA 20","EMA 50","RSI 14"])
    skin=st.selectbox("Chart skin",["Obsidian Cyan","Midnight Violet","Classic Dark"])
    st.caption("Prices and volume are generated locally. No API key needed.")

@st.cache_data
def generate(symbol,frame,bars):
    rng=np.random.default_rng(18+sum(ord(c) for c in symbol+frame))
    base=SYMBOLS[symbol]
    close=base*np.exp(np.cumsum(rng.normal(0,.002,bars)))
    op=np.r_[base,close[:-1]]
    hi=np.maximum(op,close)*(1+rng.uniform(.0002,.0012,bars))
    lo=np.minimum(op,close)*(1-rng.uniform(.0002,.0012,bars))
    d=pd.DataFrame({"Date":pd.date_range(end=pd.Timestamp.now(tz="UTC").floor(FRAMES[frame]),periods=bars,freq=FRAMES[frame]),"Open":op,"High":hi,"Low":lo,"Close":close,"Volume":rng.integers(50,900,bars)})
    d["EMA20"]=d.Close.ewm(span=20,adjust=False).mean()
    d["EMA50"]=d.Close.ewm(span=50,adjust=False).mean()
    delta=d.Close.diff()
    gain=delta.clip(lower=0).ewm(alpha=1/14,adjust=False,min_periods=14).mean()
    loss=(-delta.clip(upper=0)).ewm(alpha=1/14,adjust=False,min_periods=14).mean()
    d["RSI"]=100-100/(1+gain/loss.replace(0,np.nan))
    d.loc[(loss==0)&(gain>0),"RSI"]=100
    d.loc[(loss==0)&(gain==0),"RSI"]=50
    d["MACD"]=d.Close.ewm(span=12,adjust=False).mean()-d.Close.ewm(span=26,adjust=False).mean()
    d["Signal"]=d.MACD.ewm(span=9,adjust=False).mean()
    return d

d=generate(symbol,frame,bars)
last=d.iloc[-1]
change=(last.Close/d.Close.iloc[-2]-1)*100
trend="Bullish" if last.EMA20>last.EMA50 else "Bearish" if last.EMA20<last.EMA50 else "Neutral"
cols=st.columns(4)
cols[0].metric("Demo last price",f"{last.Close:,.5f}",f"{change:+.2f}%")
cols[1].metric("EMA trend (rule)",trend)
cols[2].metric("RSI 14",f"{last.RSI:.1f}")
cols[3].metric("Data source","Synthetic")
market,analysis,heatmap,history=st.tabs(["CHART","INDICATORS","MARKET HEATMAP","DATA EXPORT"])
with market:
    left,right=st.columns([4,1.2])
    with left:
        st.subheader(f"{symbol} / {frame}")
        accent,bg={"Obsidian Cyan":("#50d6e8","#090f1c"),"Midnight Violet":("#bd93ff","#130e24"),"Classic Dark":("#69a8ff","#111720")}[skin]
        extra=[x for x in ["RSI 14","MACD"] if x in overlays]
        count=2+len(extra)
        fig=make_subplots(rows=count,cols=1,shared_xaxes=True,vertical_spacing=.035,row_heights=[.6]+[.4/(count-1)]*(count-1))
        common=dict(x=d.Date,open=d.Open,high=d.High,low=d.Low,close=d.Close,name=symbol,increasing_line_color="#36d6a0",decreasing_line_color="#fa647d")
        if chart_type=="Candles": fig.add_trace(go.Candlestick(**common),row=1,col=1)
        elif chart_type=="OHLC": fig.add_trace(go.Ohlc(**common),row=1,col=1)
        else: fig.add_trace(go.Scatter(x=d.Date,y=d.Close,name=symbol,line=dict(color=accent)),row=1,col=1)
        for label,col,color in [("EMA 20","EMA20",accent),("EMA 50","EMA50","#f6ba66")]:
            if label in overlays: fig.add_trace(go.Scatter(x=d.Date,y=d[col],name=label,line=dict(color=color,width=1.5)),row=1,col=1)
        fig.add_trace(go.Bar(x=d.Date,y=d.Volume,name="Demo volume",marker_color="#334867"),row=2,col=1)
        for row,ind in enumerate(extra,3):
            if ind=="RSI 14":
                fig.add_trace(go.Scatter(x=d.Date,y=d.RSI,name=ind,line=dict(color=accent)),row=row,col=1)
                for level in (30,70): fig.add_hline(y=level,line_dash="dot",line_color="#73829b",row=row,col=1)
                fig.update_yaxes(range=[0,100],row=row,col=1)
            else:
                fig.add_trace(go.Scatter(x=d.Date,y=d.MACD,name="MACD"),row=row,col=1)
                fig.add_trace(go.Scatter(x=d.Date,y=d.Signal,name="Signal"),row=row,col=1)
                fig.add_trace(go.Bar(x=d.Date,y=d.MACD-d.Signal,name="Histogram"),row=row,col=1)
        fig.update_layout(height=640+80*len(extra),paper_bgcolor=bg,plot_bgcolor=bg,font_color="#b8c7dc",margin=dict(l=8,r=8,t=40,b=10),legend=dict(orientation="h",y=1.04),hovermode="x unified")
        fig.update_xaxes(gridcolor="#233149",rangeslider_visible=False)
        fig.update_yaxes(gridcolor="#233149",side="right")
        st.plotly_chart(fig,use_container_width=True)
    with right:
        st.subheader("Session monitor")
        st.metric("EMA 20",f"{last.EMA20:,.5f}")
        st.metric("EMA 50",f"{last.EMA50:,.5f}")
        st.metric("Demo high",f"{d.High.max():,.5f}")
        st.metric("Demo low",f"{d.Low.min():,.5f}")
        st.caption("No account balance is implied. Trading is disabled.")
with analysis:
    st.subheader("Technical analysis")
    st.write(f"EMA20 vs EMA50: **{trend}**. RSI: **{last.RSI:.1f}**.")
    st.info("These are descriptive calculations on generated candles, not predictions or trading recommendations.")
    st.dataframe(d[["Date","Close","EMA20","EMA50","RSI","MACD","Signal"]].tail(20),hide_index=True,use_container_width=True)
with heatmap:
    rows=[]
    for s in SYMBOLS:
        m=generate(s,frame,bars)
        rows.append({"Symbol":s,"Demo price":m.Close.iloc[-1],"Change (%)":100*(m.Close.iloc[-1]/m.Close.iloc[-2]-1)})
    m=pd.DataFrame(rows)
    fig=go.Figure(go.Treemap(labels=m.Symbol,parents=[""]*len(m),values=[1]*len(m),marker=dict(colors=m["Change (%)"],colorscale=["#b72d4b","#233149","#169c77"],cmid=0),text=m["Change (%)"].map(lambda v:f"{v:+.2f}%"),textinfo="label+text"))
    fig.update_layout(height=420,paper_bgcolor="#090f1c",margin=dict(t=10,l=8,r=8,b=8))
    st.plotly_chart(fig,use_container_width=True)
    st.dataframe(m,hide_index=True,use_container_width=True)
with history:
    st.subheader("Synthetic OHLCV")
    st.dataframe(d,hide_index=True,use_container_width=True)
    st.download_button("Download demo CSV",d.to_csv(index=False),file_name=f"{symbol}-{frame}-demo.csv",mime="text/csv")
st.caption("AstraTrade v0.2 | Local simulation only | No broker, live data, or AI model connected.")
