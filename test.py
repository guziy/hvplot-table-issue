import pandas as pd
import hvplot
import hvplot.pandas

import panel


def main():
    df = pd.DataFrame.from_dict({
        "A": [1, 2, 3],
        "B": [4, 5, 6]
    })


    df.index = ["a", "b", "c"]

    plot = df.hvplot.table()
    hvplot.save(plot, "table.html")


    hvplot.save(panel.Column(panel.pane.DataFrame(df)), "table_panel.html")


if __name__ == "__main__":
    main()
