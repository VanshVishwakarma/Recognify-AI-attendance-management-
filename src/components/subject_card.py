import streamlit as st

def subject_card(name, code, section, stats=None, footer_callback=None):

    html = f"""
    <div style="
        background: white;
        border: 1px solid black;
        border-left: 8px solid #EB459E;
        padding: 25px;
        border-radius: 20px;
        margin-bottom: 20px;
    ">

        <p style="
            margin: 0;
            color: #1e293b;
            font-size: 2rem;
            font-weight: 500;
        ">{name}</p>

        <p style="
            color: #64748b;
            margin: 10px 0;
        ">
            Code:
            <span style="
                background: #E0E3FF;
                color: #5865F2;
                padding: 2px 8px;
                border-radius: 5px;
            ">{code}</span>

            | Section: {section}
        </p>
    """

    if stats:
        html += """
        <div style="
            display: flex;
            gap: 8px;
            flex-wrap: wrap;
        ">
        """

        for icon, label, value in stats:
            html += f"""
            <div style="
                background: #EB459E10;
                padding: 5px 12px;
                border-radius: 12px;
                font-size: 0.9rem;
                color: #1e293b;
            ">
                {icon} <b>{value}</b> {label}
            </div>
            """

        html += "</div>"

    # Close the main card
    html += "</div>"

    st.html(html)

    if footer_callback:
        footer_callback()