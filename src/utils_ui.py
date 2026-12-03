#--------------------             
# Author : Serge Zaugg
# Description : Plots and UI elements used my the streamlit app
#--------------------

import numpy as np
import plotly.express as px
from plotly.subplots import make_subplots
import plotly.graph_objects as go
import streamlit as st
from streamlit import session_state as ss


# -----------------------------------------
# custom function to pre-render plotly figures (p01 and p02)

@st.cache_data
def make_line_plot_with_vref(df, y_title, height, colo):
    """Make a simple line plot  
    Args:
        df: a data frame
    Returns: A single plotly figure   
    """ 
    fig = px.line(
        data_frame = df, 
        height = height,
        x = 'date', 
        y = 'incValue', 
        markers=False, 
        template="plotly_dark", 
        color_discrete_sequence = colo, 
        )
    _ = fig.update_xaxes(showline=True, linewidth=1, linecolor='#525252', mirror=True, automargin=False, )
    _ = fig.update_yaxes(showline=True, linewidth=1, linecolor='#525252', mirror=True, automargin=False, )
    _ = fig.update_layout(xaxis_title='Date', yaxis_title=y_title)
    _ = fig.update_layout(paper_bgcolor="#000000") # "#350030"
    _ = fig.update_layout(margin=dict(l=10, r=10, t=10, b=10))
    _ = fig.update_layout(xaxis_title_font_size=15)
    _ = fig.update_layout(yaxis_title_font_size=15)
    _ = fig.update_layout(xaxis_tickfont_size=15)
    _ = fig.update_layout(legend_font_size=20)
    _ = fig.update_layout(xaxis_title=None)
    _ = fig.update_layout(yaxis_title=None)
    _ = fig.update_yaxes(showticklabels=False)
    _ =fig.update_xaxes(showgrid=False)
    _ =fig.update_yaxes(showgrid=False)
    return(fig)

@st.cache_data
def make_simple_fig(df, height, colo):
    """Make simple formatted line plot  
    Returns: A single plotly figure 
    """  
    fig = px.line(df, 
        x = 'date', y = 'incValue', 
        height = height,  markers=True, 
        color_discrete_sequence = colo ,
        labels = {'date' :'Date', 'incValue': 'Incidence'}
        )
    _ = fig.update_xaxes(showline=True, linewidth=1, linecolor='#525252', mirror=True, automargin=False, )
    _ = fig.update_yaxes(showline=True, linewidth=1, linecolor='#525252', mirror=True, automargin=False, )
    _ = fig.update_layout(paper_bgcolor="#000000") # "#350030"
    _ = fig.update_xaxes(showgrid=False)
    _ = fig.update_yaxes(showgrid=False)
    _ = fig.update_layout(margin=dict(l=50, r=30, t=30, b=50))
    return(fig)

@st.cache_data
def make_subgroup_barplots(df, group_var, resp_var, color_sequence, bar_width, height, x_lab, g_lab = "a"):
    """Make a custom formatted bar plot 
    Returns: A single plotly figure 
    """  
    # define all labels 
    g_lab = {"gr_A": "A Type  ","gr_B": "B Type  ","gr_unknown": "Unk",
                "gr_female": "Fema  ","gr_male": "Male  ","gr_unknown": "Unk ",
                "gr_00-04": "00-04  ",
                "gr_05-14": "05-14  ",
                "gr_15-29": "15-29  ",
                "gr_30-64": "30-64  ",
                "gr_65+":   "+65    ",
                "gr_Unknown": "Unk",}

    df[group_var] = "gr_" + df[group_var].astype(str)
    fig = px.bar(df, y=group_var, x=resp_var, orientation = 'h',
        # text="pop_str",
        category_orders={group_var: df[group_var].astype(str).unique().tolist()},
        color_discrete_sequence = color_sequence,
        height = height,
        labels={
        resp_var: x_lab,
            },
        )
    _ = fig.update_xaxes(showline=True, linewidth=1, linecolor='white', mirror=True)
    _ = fig.update_yaxes(showline=True, linewidth=1, linecolor='white', mirror=True)
    _ = fig.update_layout(paper_bgcolor="#000000") # "#350030"
    _ = fig.update_xaxes(showgrid=False)
    _ = fig.update_yaxes(showgrid=False)
    _ = fig.update_layout(margin=dict(l=60, r=20, t=20, b=40))
    _ = fig.update_yaxes(tickangle=0, title_text="")
    _ = fig.update_layout(showlegend=False)
    _ = fig.update_traces(width=bar_width)
    # re-label groups 
    _ = fig.update_yaxes(
        tickmode="array",
        tickvals=list(g_lab.keys()),
        ticktext=list(g_lab.values()),
    )
    
    return fig


# -----------------------------------------
# custom function to pre-render plotly figures (p03)

@st.cache_data
def make_line_plot(df, color_groups, color_sequence, y_title = "", height = 260):
    """Make a simple formatted line plot  
    Args:
        df: a data frame
    Returns: A single plotly figure   
    """ 
    fig = px.line(
        data_frame = df, 
        color = color_groups, 
        height = height,
        x = 'date', 
        y = 'incValue', 
        markers=False, 
        template="plotly_dark", 
        color_discrete_sequence = color_sequence,
        )
    _ = fig.update_xaxes(showline=True, linewidth=2, linecolor='white', mirror=True)
    _ = fig.update_yaxes(showline=True, linewidth=2, linecolor='white', mirror=True)
    _ = fig.update_layout(xaxis_title='Date', yaxis_title=y_title)
    _ = fig.update_layout(paper_bgcolor="#000000") # "#350030"
    _ = fig.update_layout(margin=dict(l=1, r=200, t=10, b=1))
    _ = fig.update_layout(xaxis_title_font_size=15)
    _ = fig.update_layout(yaxis_title_font_size=15)
    _ = fig.update_layout(xaxis_tickfont_size=15)
    _ = fig.update_layout(legend_font_size=20)
    _ = fig.update_layout(xaxis_title=None)
    return(fig)

@st.cache_data
def make_area_plot(df, color_groups, color_sequence, y_title = "", cutoff = 0.0, height = 260):
    """Make a formatted area plot, suppressing plotting if "incValue_all" < cutoff
    Args:
        df: a data frame with columns "date", "incValue", and "incValue_all"
        cutoff : (float) suppressing plotting if "incValue_all" < cutoff
    Returns: A single plotly figure   
    """ 
    # set area plot to nan whe overall incidence was too low
    df = df.copy() # to avoid orig df in ss to be cut !
    # quick fix
    df.loc[df["incValue_all"] < cutoff, "incValue"] = np.nan

    fig = px.area(
        groupnorm = 'fraction',
        data_frame = df, 
        color = color_groups, 
        height = height,
        x = 'date', 
        y = 'incValue', 
        template="plotly_dark", 
        color_discrete_sequence = color_sequence,
        markers = False,
        line_shape = 'hvh', # 'hvh',#'spline', One of 'linear', 'spline', 'hv', 'vh', 'hvh', or 'vhv'
        )
    _ = fig.update_xaxes(showline=True, linewidth=2, linecolor='white', mirror=True)
    _ = fig.update_yaxes(showline=True, linewidth=2, linecolor='white', mirror=True)
    _ = fig.update_layout(xaxis_title='Date', yaxis_title=y_title)
    _ = fig.update_layout(paper_bgcolor="#000000") # "#350030"
    _ = fig.update_layout(margin=dict(l=1, r=200, t=10, b=1))
    _ = fig.update_layout(xaxis_title_font_size=15)
    _ = fig.update_layout(yaxis_title_font_size=15)
    _ = fig.update_layout(xaxis_tickfont_size=15)
    _ = fig.update_layout(legend_font_size=20)
    _ = fig.update_layout(xaxis_title=None)
    _ = fig.update_traces(line=dict(width=0.2))
    _ = fig.update_layout(yaxis_range=[0.0,1.0])
    _ = fig.for_each_trace(lambda trace: trace.update(fillcolor = trace.line.color))
    return(fig)

@st.cache_data
def draw_figures(df_all, df_age, df_sex, df_typ, cutoff, colo):
    """Custom wrapper function to create a single multi-facet plot (1 line + 3 area plots) 
    Args:
        df_all, df_age, df_sex, df_typ: 4 custom data frames  
    Returns: A single plotly figure   
    """
    # lineplot
    fig_lin = make_line_plot(df_all, 'georegion', colo[0], height = 800, )
    # area plots
    fig_age = make_area_plot(df_age, 'agegroup',  colo[1], height = 400, cutoff = cutoff)
    fig_sex = make_area_plot(df_sex, 'sex',       colo[2], height = 400, cutoff = cutoff)
    fig_typ = make_area_plot(df_typ, 'type',      colo[3], height = 400, cutoff = cutoff)

    fig = make_subplots(rows=4, cols=1, shared_xaxes=True, row_heights=[0.3, 0.2, 0.2, 0.2],  vertical_spacing=0.05)

    fig.update_yaxes(title_text="Incidence", row=1, col=1)
    fig.update_yaxes(title_text="Relative Incidence", row=2, col=1)
    fig.update_yaxes(title_text="Relative Incidence", row=3, col=1)
    fig.update_yaxes(title_text="Relative Incidence", row=4, col=1)

    for trace in fig_lin.data:
        # trace.legend = "legend1"
        fig.add_trace(trace, row=1, col=1)

    for trace in fig_age.data:
        trace.legend = "legend2"
        fig.add_trace(trace, row=2, col=1)

    for trace in fig_sex.data:
        trace.legend = "legend3"
        fig.add_trace(trace, row=3, col=1)

    for trace in fig_typ.data:
        trace.legend = "legend4"
        fig.add_trace(trace, row=4, col=1)

    fig.update_layout(
    # legend1=dict(orientation="v",x=1.02, y=0.70, xanchor="left", yanchor="bottom",),
    legend2=dict(orientation="v",x=1.02, y=0.45, xanchor="left", yanchor="bottom",),
    legend3=dict(orientation="v",x=1.02, y=0.25, xanchor="left", yanchor="bottom",),
    legend4=dict(orientation="v",x=1.02, y=0.0,  xanchor="left", yanchor="bottom",),
    )    

    fig.update_layout(margin=dict(l=50, r=35, t=1, b=30))
    fig.update_layout(height=700)
    fig.update_xaxes(matches="x")
    fig.update_layout(hovermode="x unified")
    fig.update_xaxes(showline = True, linewidth=0.8, mirror=True)
    fig.update_yaxes(showline = True, linewidth=0.8, mirror=True)
    fig.update_yaxes(range=[0.0, 1.00], row=2, col=1)
    fig.update_yaxes(range=[0.0, 1.00], row=3, col=1)
    fig.update_yaxes(range=[0.0, 1.00], row=4, col=1)
    # fig.update_layout(legend=dict(orientation="h", x=0, xanchor="left", y=1.2, yanchor="top",))    
    return(fig) 

