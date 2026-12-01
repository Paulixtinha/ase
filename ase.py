import time
from datetime import datetime, timezone, timedelta
import streamlit as st

st.set_page_config(page_title="Tenpo paro fim", page_icon="⏳")
st.title("⏳🕯️ Contano inté o fin ☣️⏳")

fuso_brasilia = timezone(timedelta(hours=-3))
data_1 = datetime(2026, 12, 18, 17, 0, tzinfo=fuso_brasilia)
data_2 = datetime(2026, 12, 23, 17, 0, tzinfo=fuso_brasilia)

placeholder = st.empty()

while True:
    agora = datetime.now(fuso_brasilia)
    with placeholder.container():
        for nome, alvo in [("🕯️⏳ 18/12/2026 às 17h", data_1), ("⏳☣️ 23/12/2026 às 17h", data_2)]:
            diff = alvo - agora
            dias = diff.days
            horas, resto = divmod(diff.seconds, 3600)
            minutos, segundos = divmod(resto, 60)
            st.metric(
                label=f"inté {nome}",
                value=f"{dias}d {horas:02d}h {minutos:02d}m {segundos:02d}s"
            )
    time.sleep(1)
