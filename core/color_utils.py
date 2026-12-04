"""Color utility functions for theme-aware color manipulation."""


def darken_color(hex_color: str, percent: float = 0.3) -> str:
    """
    Darken a hex color by a percentage.
    
    Args:
        hex_color: Hex color string (e.g., "#a6e3a1")
        percent: Percentage to darken (0.0 to 1.0)
    
    Returns:
        Darkened hex color string
    """
    color = hex_color.lstrip('#')
    r, g, b = tuple(int(color[i:i+2], 16) for i in (0, 2, 4))
    
    factor = 1 - percent
    r = int(r * factor)
    g = int(g * factor)
    b = int(b * factor)
    
    return f"#{r:02x}{g:02x}{b:02x}"


def get_contrast_color(hex_color: str) -> str:
    """
    Get black or white color for best contrast against background.
    
    Args:
        hex_color: Hex color string (e.g., "#a6e3a1")
    
    Returns:
        "#000000" for light backgrounds, "#ffffff" for dark backgrounds
    """
    color = hex_color.lstrip('#')
    r, g, b = tuple(int(color[i:i+2], 16) for i in (0, 2, 4))
    
    # Calculate luminance (perceived brightness)
    luminance = (0.299 * r + 0.587 * g + 0.114 * b) / 255
    
    return "#000000" if luminance > 0.5 else "#ffffff"
