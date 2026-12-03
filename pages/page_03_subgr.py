#--------------------             
# Author : Serge Zaugg
# Description : Main interactive visualization page 
#--------------------

import streamlit as st
from streamlit import session_state as ss
from src.utils_ui import draw_figures
from streamlit_vertical_slider import vertical_slider

with st.sidebar:
    st.markdown("""
    :primary[Summary:] Relative incidence* in subgroups. 
    Slider: Area plots shown when overall incidence above cutoff.
    *Incidence in subgroup divided by the sum of incidences across all subgroup.  
    """)

c0,c1 = st.columns([1,11], border=True)
with c0:
    # st.caption("Cutoff on inc. to draw area")
    cc1, cc2 = st.columns([3,6])
    with cc1:
        # custom slider info
        st.html("""
            <div style="height:600px; display:flex;">
            <div class="vertical-text">Cutoff on Incidence to Draw Area</div>
            </div>
            """)
    with cc2:        
        ss.cutoff_obli = vertical_slider("", height=600,
            step = -0.1, 
            min_value=-0.1, max_value=10.0,
            default_value=ss.cutoff_obli, key="cutoff_slider",
            track_color = "#222222", slider_color = "#2198cf", thumb_color= "#2198cf", )
            
    # st.write(ss.cutoff_obli)
    ss.fig_all_oblig = draw_figures(ss.df_all, ss.df_age, ss.df_sex, ss.df_typ, cutoff = ss.cutoff_obli, 
        colo = [ss.colo_all_line, ss.colo_age_area , ss.colo_sex_area, ss.colo_typ_area])
    # plot the cutoff as a line 
    ss.fig_all_oblig.add_hline(y=ss.cutoff_obli, line_dash="dot", line_color="grey", line_width=1, row = 1)
  
with c1:
    st.plotly_chart(ss.fig_all_oblig,  use_container_width=True, theme="streamlit", config={"displayModeBar": False}, key = "k001")

