from dataclasses import dataclass, field, replace

DISPLAY_FONTS = ("Cinzel", "Playfair Display", "Cormorant Garamond", "EB Garamond")


@dataclass(frozen=True)
class LogoImage:
    url: str
    width: int
    height: int | None = None


@dataclass(frozen=True)
class SocialIcon:
    network: str
    url: str
    icon_url: str


@dataclass(frozen=True)
class Theme:
    brand_name: str
    primary: str = "#C9AB81"
    text: str = "#525252"
    background: str = "#FFFFFF"
    dark: str = "#202020"
    soft: str = "#F4EFEA"
    heading_font: str = "EB Garamond"
    body_font: str = "Open Sans"
    display_font: str = "Cinzel"
    logo_on_dark: LogoImage | None = None
    logo_on_light: LogoImage | None = None
    sender_name: str | None = None
    mailing_address: str | None = None
    social: tuple[SocialIcon, ...] = field(default_factory=tuple)

    def stack(self, role: str) -> str:
        if role == "body":
            return f"'{self.body_font}', Arial, sans-serif"
        name = self.display_font if role == "display" else self.heading_font
        return f"'{name}', Georgia, serif"

    def surface_color(self, surface: str) -> str:
        return {"background": self.background, "soft": self.soft, "dark": self.dark, "primary": self.primary}[surface]

    def ink(self, surface: str) -> tuple[str, str]:
        """(heading colour, body colour) readable on the given surface."""
        if surface == "dark":
            return self.background, self.soft
        return self.dark, (self.dark if surface == "primary" else self.text)


def theme_from_brand(brand: dict, extras: dict, fallback_name: str) -> Theme:
    base = Theme(brand_name=brand.get("display_name") or fallback_name)
    display = extras.get("display_font")
    return replace(
        base,
        primary=brand.get("primary_color") or base.primary,
        soft=brand.get("secondary_color") or base.soft,
        text=extras.get("text_color") or base.text,
        heading_font=brand.get("font_heading") or base.heading_font,
        body_font=brand.get("font_body") or base.body_font,
        display_font=display if display in DISPLAY_FONTS else base.display_font,
        sender_name=brand.get("sender_name"),
        mailing_address=brand.get("mailing_address"),
    )
