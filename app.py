from pathlib import Path
import pandas as pd
import streamlit as st
import plotly.express as px

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data" / "netflix_titles.csv"
st.set_page_config(page_title="Netflix Content Analytics", page_icon="🎬", layout="wide")
st.markdown("""
<style>
.stApp {background:#101010;color:#f5f5f5}
[data-testid="stSidebar"] {background:#191919}
h1,h2,h3 {color:#E50914}
div[data-testid="stMetric"] {background:#1c1c1c;border:1px solid #333;padding:15px;border-radius:12px}
</style>
""", unsafe_allow_html=True)

@st.cache_data
def load_data():
    d = pd.read_csv(DATA).drop_duplicates(subset=["show_id"]).copy()
    for c in ["type","title","country","rating","duration","listed_in"]:
        d[c] = d[c].fillna("Unknown").astype(str).str.strip()
    d["release_year"] = pd.to_numeric(d["release_year"], errors="coerce")
    d["duration_value"] = pd.to_numeric(d["duration"].str.extract(r"(\d+)")[0], errors="coerce")
    return d

st.title("🎬 Netflix Movies & TV Shows Analytics")
st.caption("Interactive data exploration of the Netflix catalogue.")
if not DATA.exists():
    st.error("Dataset not found. Place netflix_titles.csv inside the data folder.")
    st.code("data/netflix_titles.csv")
    st.stop()
df = load_data()

st.sidebar.header("Dashboard filters")
types = st.sidebar.multiselect("Content type", sorted(df.type.unique()), default=sorted(df.type.unique()))
yr_min, yr_max = int(df.release_year.min()), int(df.release_year.max())
years = st.sidebar.slider("Release year", yr_min, yr_max, (yr_min, yr_max))
country_opts = sorted({v.strip() for x in df.country for v in x.split(",") if v.strip() not in ("","Unknown")})
genre_opts = sorted({v.strip() for x in df.listed_in for v in x.split(",") if v.strip() not in ("","Unknown")})
countries = st.sidebar.multiselect("Countries", country_opts)
genres = st.sidebar.multiselect("Genres", genre_opts)

f = df[df.type.isin(types) & df.release_year.between(*years)]
if countries:
    f = f[f.country.apply(lambda x: bool(set(countries) & {v.strip() for v in x.split(",")}))]
if genres:
    f = f[f.listed_in.apply(lambda x: bool(set(genres) & {v.strip() for v in x.split(",")}))]

m, tv = int((f.type=="Movie").sum()), int((f.type=="TV Show").sum())
a,b,c,d = st.columns(4)
a.metric("Titles in selection", f"{len(f):,}")
b.metric("Movies", f"{m:,}")
c.metric("TV Shows", f"{tv:,}")
d.metric("Release years", f"{f.release_year.nunique():,}")

left,right = st.columns(2)
with left:
    td = f.type.value_counts().rename_axis("Content type").reset_index(name="Titles")
    st.plotly_chart(px.pie(td,names="Content type",values="Titles",hole=.55,title="Movies vs TV Shows",
                           color_discrete_sequence=["#E50914","#777777"]),use_container_width=True)
with right:
    gd = f[["show_id","listed_in"]].assign(Genre=lambda x:x.listed_in.str.split(",")).explode("Genre")
    gd["Genre"] = gd.Genre.str.strip()
    gd = gd[gd.Genre!="Unknown"].Genre.value_counts().head(10).sort_values().reset_index()
    gd.columns=["Genre","Titles"]
    st.plotly_chart(px.bar(gd,x="Titles",y="Genre",orientation="h",title="Top 10 Genres",
                           color="Titles",color_continuous_scale=["#555555","#E50914"]),use_container_width=True)

left,right = st.columns(2)
with left:
    cd = f[["show_id","country"]].assign(Country=lambda x:x.country.str.split(",")).explode("Country")
    cd["Country"] = cd.Country.str.strip()
    cd = cd[cd.Country!="Unknown"].Country.value_counts().head(10).sort_values().reset_index()
    cd.columns=["Country","Titles"]
    st.plotly_chart(px.bar(cd,x="Titles",y="Country",orientation="h",title="Top 10 Countries",
                           color="Titles",color_continuous_scale=["#555555","#E50914"]),use_container_width=True)
with right:
    trend = f.dropna(subset=["release_year"]).groupby(["release_year","type"]).size().reset_index(name="Titles")
    st.plotly_chart(px.line(trend,x="release_year",y="Titles",color="type",markers=True,
                            title="Titles by Release Year",color_discrete_sequence=["#E50914","#AAAAAA"]),
                    use_container_width=True)

left,right = st.columns(2)
with left:
    rd = f.rating.value_counts().head(10).rename_axis("Rating").reset_index(name="Titles")
    st.plotly_chart(px.bar(rd,x="Rating",y="Titles",title="Top Content Ratings",
                           color="Titles",color_continuous_scale=["#555555","#E50914"]),use_container_width=True)
with right:
    runtime = f.loc[(f.type=="Movie") & f.duration.str.contains("min",case=False),"duration_value"].dropna()
    if not runtime.empty:
        st.plotly_chart(px.histogram(runtime,x=runtime,nbins=25,title="Movie Runtime Distribution",
                                     labels={"x":"Runtime (minutes)","count":"Movies"},
                                     color_discrete_sequence=["#E50914"]),use_container_width=True)

st.subheader("Explore titles")
cols = ["title","type","release_year","country","rating","duration","listed_in"]
st.dataframe(f[cols].sort_values("release_year",ascending=False),use_container_width=True,hide_index=True)
st.download_button("Download filtered titles CSV",f[cols].to_csv(index=False).encode("utf-8"),
                   "netflix_filtered_titles.csv","text/csv")
st.caption("Catalogue counts do not measure audience views or popularity. Country and genre fields can contain multiple values.")
