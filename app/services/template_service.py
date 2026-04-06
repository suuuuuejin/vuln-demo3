from flask import render_template_string


def unsafe_render(name: str, bio: str):
    template = f"""
    <h2>User Card</h2>
    <p>Name: {name}</p>
    <div>Bio: {bio}</div>
    """
    return render_template_string(template)
