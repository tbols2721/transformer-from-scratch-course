"""Plot the worked examples in the guide. Each number starts at 1."""
def draw(ax, topic, example):
    """Draw one numerical case into a supplied Matplotlib Axes."""
    if not (1 <= topic <= 54 and 1 <= example <= 15):
        raise ValueError("choose topic 1..54 and example 1..15")
    ax.set_axisbelow(True)
    ax.grid(True, color='#dce5e8', linewidth=.55, alpha=.85)
    for edge in ('right','top'):
        ax.spines[edge].set_visible(False)
    for edge in ('bottom','left'):
        ax.spines[edge].set_color('#a4b6bb')
    if topic <= 20:
        from graph_first import graph_first
        from early_data import inputs
        graph_first(ax, topic, example, inputs[topic, example])
    elif topic <= 28:
        from graph_prob import graph_prob
        graph_prob(ax, topic, example)
    elif topic <= 42:
        from graph_calc import graph_calc
        graph_calc(ax, topic, example)
    else:
        from graph_new import graph_new
        graph_new(ax, topic, example)

def make_plot(topic, example, small=False):
    """Return a new figure. Call plt.show() to display or fig.savefig to save."""
    import matplotlib.pyplot as plt
    with plt.rc_context({'axes.prop_cycle':plt.cycler(color=['#006e6b','#b84c1a','#506682']),
              'font.size':7.1 if small else 11,'axes.labelsize':7.6 if small else 11,
              'xtick.labelsize':6.65 if small else 9,'ytick.labelsize':6.65 if small else 9,
              'lines.linewidth':1.4 if small else 2, 'text.color':'#15283A',
              'axes.labelcolor':'#15283A','xtick.color':'#354e60','ytick.color':'#354e60'}):
        fig, ax=plt.subplots(figsize=(3.5,1.85) if small else (7,4))
        draw(ax,topic,example)
        if small:
            fig.set_dpi(170)
            fig.tight_layout(pad=.8)
        fig.tight_layout(pad=.8)
    fig.tight_layout(pad=.65)
    return fig
