#!/usr/bin/env python3
"""Write parserless Figma Code Connect templates for the ODS web components."""

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROPS = json.loads(Path("/tmp/ods-props.json").read_text())
OUT = ROOT / "code-connect"
FILE = "pQcBROu4UWBDifpES5GIPM"
FILE_NAME = "--ODS-OneID-Web-Components"

TF = {"True": True, "False": False}
SIZE_LS = {"Large": "large", "Small": "small"}
SIZE_LMS = {"Large": "large", "Medium": "medium", "Small": "small"}
ALERT = {"Error": "error", "Warning": "warning", "Success": "success", "Informative": "info"}
SUPPORT = {"Informative": "info", "Error": "error", "Success": "success"}
CHECK = {"Unselected": False, "Selected": True, "Indeterminate": False}
TAG = {
    "Basic": "neutral",
    "Subtle": "neutral",
    "Promotion": "accent",
    "Savings": "accent",
    "Strong": "accent",
    "Medium": "neutral",
    "Secondary Subtle": "neutral",
    "Success": "success",
    "Warning": "warning",
    "Error": "error",
}
TAG_SHORT = {"Basic": "neutral", "Subtle": "neutral", "Strong": "accent"}
BUTTON = {
    "Primary": "primary",
    "Secondary": "secondary",
    "Outline": "outline",
    "Subtle": "subtle",
    "Ghost": "ghost",
}
RATIOS = {
    "9:16": "9 / 16",
    "1:2": "1 / 2",
    "2:3": "2 / 3",
    "4:5": "4 / 5",
    "1:1": "1 / 1",
    "5:4": "5 / 4",
    "4:3": "4 / 3",
    "3:2": "3 / 2",
    "16:9": "16 / 9",
    "2:1": "2 / 1",
    "3:1": "3 / 1",
}
PAGES = {"2": 2, "3": 3, "4": 4, "5": 5, "6": 6, "7+": 7}
DIGITS = {"4": 4, "5": 5, "6": 6}
DOTS = {"3": 3, "4": 4, "5": 5, "6": 6, "7": 7}
STARS = {"1": 1, "2": 2, "3": 3, "4": 4, "5": 5}

COMPONENTS = [
    {"name": "ODS Button", "tag": "ods-button", "src": "button/button.tsx", "nest": True, "attrs": [
        ("variant", "variant", "enum", "Variant", BUTTON),
        ("size", "size", "enum", "Size", SIZE_LS),
        ("textWrap", "text-wrap", "enum", "Text Wrap", TF),
        ("buttonType", "button-type", "enum", "Button Type", {"Standard": "standard", "Icon Only": "icon-only"}),
        ("loading", "loading", "enum", "Loading", TF),
        ("disabled", "disabled", "enum", "Disabled", TF),
    ], "children": [("label", "str", "Label")]},
    {"name": "ODS Link", "tag": "ods-link", "src": "link/link.tsx", "nest": True, "attrs": [
        ("variant", "variant", "enum", "Type", {"Primary": "primary", "Secondary": "secondary"}),
    ], "children": [("label", "str", "Label")]},
    {"name": "ODS Divider", "tag": "ods-divider", "src": "divider/divider.tsx", "nest": True, "attrs": [
        ("orientation", "orientation", "enum", "Variant", {"Horizontal": "horizontal", "Vertical": "vertical"}),
    ]},
    {"name": "ODS Text Field", "tag": "ods-text-field", "src": "text-field/text-field.tsx", "attrs": [
        ("label", "label", "str", "Label Text"),
        ("placeholder", "placeholder", "str", "Placeholder Text"),
        ("value", "value", "str", "Input Text"),
        ("disabled", "disabled", "enum", "Disabled", TF),
        ("required", "required", "bool", "Show Asterisk"),
    ]},
    {"name": "ODS Text Area", "tag": "ods-text-area", "src": "text-area/text-area.tsx", "attrs": [
        ("label", "label", "str", "Label Text"),
        ("value", "value", "str", "Input Text"),
        ("disabled", "disabled", "enum", "Disabled", TF),
        ("required", "required", "bool", "Show Asterisk"),
    ]},
    {"name": "ODS Checkbox", "tag": "ods-checkbox", "src": "checkbox/checkbox.tsx", "nest": True, "attrs": [
        ("checked", "checked", "enum", "Selected", CHECK),
        ("disabled", "disabled", "enum", "Disabled", TF),
    ], "children": [("label", "str", "Label")]},
    {"name": "ODS Checkbox Icon", "tag": "ods-checkbox", "src": "checkbox/checkbox.tsx", "nest": True, "id": "ods-checkbox-icon", "attrs": [
        ("checked", "checked", "enum", "Selected", CHECK),
        ("disabled", "disabled", "enum", "Disabled", TF),
    ]},
    {"name": "ODS Checkbox Group", "tag": "ods-checkbox-group", "src": "checkbox-group/checkbox-group.tsx", "attrs": [
        ("legend", "legend", "str", "Title Text"),
    ]},
    {"name": "ODS Radio Button", "tag": "ods-radio-button", "src": "radio-button/radio-button.tsx", "nest": True, "attrs": [
        ("checked", "checked", "enum", "Selected", TF),
        ("disabled", "disabled", "enum", "Disabled", TF),
    ], "children": [("label", "str", "Label")]},
    {"name": "ODS Radio Icon", "tag": "ods-radio-button", "src": "radio-button/radio-button.tsx", "nest": True, "id": "ods-radio-icon", "attrs": [
        ("checked", "checked", "enum", "Selected", TF),
        ("disabled", "disabled", "enum", "Disabled", TF),
    ]},
    {"name": "ODS Radio Group", "tag": "ods-radio-group", "src": "radio-group/radio-group.tsx", "attrs": [
        ("legend", "legend", "str", "Title Text"),
    ]},
    {"name": "ODS Switch", "tag": "ods-switch", "src": "switch/switch.tsx", "nest": True, "attrs": [
        ("checked", "checked", "enum", "Selected", TF),
        ("disabled", "disabled", "enum", "Disabled", TF),
    ], "children": [("label", "str", "Label")]},
    {"name": "ODS Switch Icon", "tag": "ods-switch", "src": "switch/switch.tsx", "nest": True, "id": "ods-switch-icon", "attrs": [
        ("checked", "checked", "enum", "Selected", TF),
        ("disabled", "disabled", "enum", "Disabled", TF),
    ]},
    {"name": "ODS Slider", "tag": "ods-slider", "src": "slider/slider.tsx", "attrs": [
        ("min", "min", "str", "Min"),
        ("max", "max", "str", "Max"),
    ]},
    {"name": "ODS Dropdown Select", "tag": "ods-dropdown-select", "src": "dropdown-select/dropdown-select.tsx", "attrs": [
        ("label", "label", "str", "Label"),
        ("value", "value", "str", "Selected Value"),
        ("disabled", "disabled", "enum", "Disabled", TF),
    ]},
    {"name": "ODS Combobox", "tag": "ods-combobox", "src": "combobox/combobox.tsx", "attrs": [
        ("label", "label", "str", "Label"),
        ("value", "value", "str", "Input Text"),
        ("disabled", "disabled", "enum", "Disabled", TF),
    ]},
    {"name": "ODS Search", "tag": "ods-search", "src": "search/search.tsx", "attrs": [
        ("disabled", "disabled", "enum", "Disabled", TF),
    ]},
    {"name": "ODS Inline Search", "tag": "ods-inline-search", "src": "inline-search/inline-search.tsx", "attrs": [
        ("label", "label", "str", "Label Text"),
        ("value", "value", "str", "Input Text"),
        ("disabled", "disabled", "enum", "Disabled", TF),
    ]},
    {"name": "ODS Tag Static", "tag": "ods-tag", "src": "tag/tag.tsx", "nest": True, "id": "ods-tag-static", "attrs": [
        ("variant", "variant", "enum", "Type", TAG),
    ], "children": [("label", "str", "Label")]},
    {"name": "ODS Tag Dismissible", "tag": "ods-tag", "src": "tag/tag.tsx", "nest": True, "id": "ods-tag-dismissible", "attrs": [
        ("variant", "variant", "enum", "Type", TAG_SHORT),
    ], "children": [("label", "str", "Label")]},
    {"name": "ODS Badge Number", "tag": "ods-badge", "src": "badge/badge.tsx", "nest": True, "id": "ods-badge-number", "attrs": [
        ("variant", "variant", "enum", "Variant", {"Notification": "accent", "Neutral": "neutral"}),
    ], "children": [("label", "str", "Notification Number")]},
    {"name": "ODS Badge Icon", "tag": "ods-badge", "src": "badge/badge.tsx", "nest": True, "id": "ods-badge-icon", "attrs": [
        ("variant", "variant", "enum", "Mode", {"Success": "success", "Error": "error"}),
    ]},
    {"name": "ODS Dismissible Chip", "tag": "ods-chip", "src": "chip/chip.tsx", "nest": True, "id": "ods-chip-dismissible", "children": [("label", "str", "Label")]},
    {"name": "ODS Filter Chip", "tag": "ods-chip", "src": "chip/chip.tsx", "nest": True, "id": "ods-chip-filter", "attrs": [
        ("selected", "selected", "enum", "Selected", TF),
    ], "children": [("label", "str", "Label")]},
    {"name": "ODS Toggle Chip", "tag": "ods-chip", "src": "chip/chip.tsx", "nest": True, "id": "ods-chip-toggle", "attrs": [
        ("selected", "selected", "enum", "Selected", TF),
    ], "children": [("label", "str", "Label")]},
    {"name": "ODS Banner", "tag": "ods-alert", "src": "alert/alert.tsx", "id": "ods-alert-banner", "literals": ['open="true"'], "attrs": [
        ("variant", "variant", "enum", "Mode", ALERT),
        ("heading", "heading", "str", "Title"),
    ], "children": [("text", "str", "Text")]},
    {"name": "ODS Inline Notification", "tag": "ods-alert", "src": "alert/alert.tsx", "id": "ods-alert-inline", "literals": ['open="true"'], "attrs": [
        ("variant", "variant", "enum", "Mode", ALERT),
        ("heading", "heading", "str", "Title"),
    ], "children": [("text", "str", "Text")]},
    {"name": "ODS Toast", "tag": "ods-alert", "src": "alert/alert.tsx", "id": "ods-alert-toast", "literals": ['open="true"'], "attrs": [
        ("variant", "variant", "enum", "Mode", {"Success": "success", "Informative": "info"}),
        ("heading", "heading", "str", "Title"),
    ], "children": [("text", "str", "Text")]},
    {"name": "ODS Support Message", "tag": "ods-support-message", "src": "support-message/support-message.tsx", "nest": True, "attrs": [
        ("variant", "variant", "enum", "Mode", SUPPORT),
        ("heading", "heading", "str", "Helper Text"),
    ]},
    {"name": "ODS Dialog", "tag": "ods-dialog", "src": "dialog/dialog.tsx", "literals": ['open="true"'], "attrs": [
        ("heading", "heading", "str", "Header Text"),
    ], "children": [("text", "str", "Body Text")]},
    {"name": "ODS Non-modal Dialog", "tag": "ods-non-modal-dialog", "src": "non-modal-dialog/non-modal-dialog.tsx", "literals": ['open="true"'], "attrs": [
        ("heading", "heading", "str", "Header Text"),
    ], "children": [("text", "str", "Body Text")]},
    {"name": "ODS Sheet", "tag": "ods-sheet", "src": "sheet/sheet.tsx", "id": "ods-sheet", "literals": ['open="true"'], "children": [("content", "slot", "Content Slot")]},
    {"name": "ODS Sheet Image", "tag": "ods-sheet", "src": "sheet/sheet.tsx", "id": "ods-sheet-image", "literals": ['open="true"'], "children": [("content", "slot", "Content Slot")]},
    {"name": "ODS Popover", "tag": "ods-popover", "src": "popover/popover.tsx", "attrs": [
        ("heading", "heading", "str", "Label"),
    ], "children": [("text", "str", "Text")]},
    {"name": "ODS Tooltip", "tag": "ods-tooltip", "src": "tooltip/tooltip.tsx", "nest": True, "attrs": [
        ("text", "text", "str", "Label"),
    ]},
    {"name": "ODS Accordion", "tag": "ods-accordion-item", "src": "accordion-item/accordion-item.tsx", "nest": True, "attrs": [
        ("heading", "heading", "str", "Header Text"),
        ("open", "open", "enum", "Expanded", TF),
    ], "children": [("content", "slot", "Content Slot")]},
    {"name": "ODS Loading Spinner", "tag": "ods-loading-spinner", "src": "loading-spinner/loading-spinner.tsx", "nest": True, "attrs": [
        ("label", "label", "str", "Label Text"),
    ]},
    {"name": "ODS Loading Bar", "tag": "ods-loading-bar", "src": "loading-bar/loading-bar.tsx"},
    {"name": "ODS Progress Bar", "tag": "ods-progress-bar", "src": "progress-bar/progress-bar.tsx", "attrs": [
        ("label", "label", "str", "Label Text"),
    ]},
    {"name": "ODS Skeleton", "tag": "ods-skeleton", "src": "skeleton/skeleton.tsx"},
    {"name": "ODS Floating Action Button", "tag": "ods-floating-action-button", "src": "floating-action-button/floating-action-button.tsx", "attrs": [
        ("label", "label", "str", "Label"),
    ]},
    {"name": "ODS Icon Button XSmall", "tag": "ods-icon-button", "src": "icon-button/icon-button.tsx", "nest": True, "attrs": [
        ("disabled", "disabled", "enum", "Disabled", TF),
    ]},
    {"name": "ODS Breadcrumb", "tag": "ods-breadcrumb", "src": "breadcrumb/breadcrumb.tsx"},
    {"name": "ODS Tabs", "tag": "ods-tabs", "src": "tabs/tabs.tsx"},
    {"name": "ODS Pagination", "tag": "ods-pagination", "src": "pagination/pagination.tsx", "id": "ods-pagination", "attrs": [
        ("pages", "pages", "enum", "Total Pages", PAGES),
    ]},
    {"name": "ODS Pagination Compressed", "tag": "ods-pagination", "src": "pagination/pagination.tsx", "id": "ods-pagination-compressed"},
    {"name": "ODS Pagination Table", "tag": "ods-pagination", "src": "pagination/pagination.tsx", "id": "ods-pagination-table"},
    {"name": "ODS Flyout Menu", "tag": "ods-flyout-menu", "src": "flyout-menu/flyout-menu.tsx"},
    {"name": "ODS Side Navigation", "tag": "ods-side-navigation", "src": "side-navigation/side-navigation.tsx"},
    {"name": "ODS List", "tag": "ods-list", "src": "list/list.tsx"},
    {"name": "ODS List Row Controls", "tag": "ods-list-row", "src": "list-row/list-row.tsx", "nest": True, "id": "ods-list-row-controls", "attrs": [
        ("heading", "heading", "str", "Label Title"),
        ("meta", "meta", "str", "Label Text"),
    ]},
    {"name": "ODS List Row Navigation", "tag": "ods-list-row", "src": "list-row/list-row.tsx", "nest": True, "id": "ods-list-row-navigation", "attrs": [
        ("heading", "heading", "str", "Label Title"),
        ("overline", "overline", "str", "Description Title"),
        ("meta", "meta", "str", "Label Text"),
    ]},
    {"name": "ODS List Row Standard", "tag": "ods-list-row", "src": "list-row/list-row.tsx", "nest": True, "id": "ods-list-row-standard", "attrs": [
        ("heading", "heading", "str", "Label Title"),
        ("overline", "overline", "str", "Description Title"),
        ("meta", "meta", "str", "Label Text"),
    ]},
    {"name": "ODS Inline Trigger", "tag": "ods-inline-trigger", "src": "inline-trigger/inline-trigger.tsx", "attrs": [
        ("label", "label", "str", "Label"),
    ]},
    {"name": "ODS Progress Stepper", "tag": "ods-progress-stepper", "src": "progress-stepper/progress-stepper.tsx"},
    {"name": "ODS Logo", "tag": "ods-logo", "src": "logo/logo.tsx", "nest": True},
    {"name": "ODS Slim Global Header", "tag": "ods-global-header", "src": "global-header/global-header.tsx", "id": "ods-global-header-slim", "attrs": [
        ("label", "label", "str", "Application Name"),
    ]},
    {"name": "ODS Standard Global Header", "tag": "ods-global-header", "src": "global-header/global-header.tsx", "id": "ods-global-header-standard", "attrs": [
        ("label", "label", "str", "Application Name"),
    ]},
    {"name": "ODS Subtle Global Header", "tag": "ods-global-header", "src": "global-header/global-header.tsx", "id": "ods-global-header-subtle", "attrs": [
        ("label", "label", "str", "Application Name"),
    ]},
    {"name": "ODS Footer", "tag": "ods-footer", "src": "footer/footer.tsx"},
    {"name": "ODS Avatar", "tag": "ods-avatar", "src": "avatar/avatar.tsx", "nest": True, "attrs": [
        ("size", "size", "enum", "Size", SIZE_LMS),
    ]},
    {"name": "ODS Aspect Ratio Keeper", "tag": "ods-aspect-ratio-keeper", "src": "aspect-ratio-keeper/aspect-ratio-keeper.tsx", "attrs": [
        ("ratio", "ratio", "enum", "Aspect Ratio", RATIOS),
    ]},
    {"name": "ODS Action Card", "tag": "ods-card-action", "src": "card-action/card-action.tsx", "children": [("content", "slot", "Content Slot")]},
    {"name": "ODS Choice Card", "tag": "ods-card-choice", "src": "card-choice/card-choice.tsx", "id": "ods-card-choice", "attrs": [
        ("selected", "selected", "enum", "Selected", TF),
    ], "children": [("content", "slot", "Slot")]},
    {"name": "ODS Container Card", "tag": "ods-card-container", "src": "card-container/card-container.tsx", "children": [("content", "slot", "Content Slot")]},
    {"name": "ODS Card Notification Stack", "tag": "ods-card-notification", "src": "card-notification/card-notification.tsx"},
    {"name": "ODS Chat Bubble", "tag": "ods-chat-bubble", "src": "chat-bubble/chat-bubble.tsx", "attrs": [
        ("variant", "variant", "enum", "Variant", {"Incoming": "incoming", "Outgoing": "outgoing"}),
    ], "children": [("text", "str", "Helper Text")]},
    {"name": "ODS Code Input", "tag": "ods-code-input", "src": "code-input/code-input.tsx", "attrs": [
        ("length", "length", "enum", "Number of Inputs", DIGITS),
    ]},
    {"name": "ODS Date Picker", "tag": "ods-date-picker", "src": "date-picker/date-picker.tsx"},
    {"name": "ODS Time Picker", "tag": "ods-time-picker", "src": "time-picker/time-picker.tsx"},
    {"name": "ODS File Upload", "tag": "ods-file-upload", "src": "file-upload/file-upload.tsx", "id": "ods-file-upload", "attrs": [
        ("label", "label", "str", "Label"),
    ]},
    {"name": "ODS Upload Box", "tag": "ods-file-upload", "src": "file-upload/file-upload.tsx", "id": "ods-file-upload-box", "attrs": [
        ("label", "label", "str", "Title"),
    ]},
    {"name": "ODS Input Stepper", "tag": "ods-input-stepper", "src": "input-stepper/input-stepper.tsx", "attrs": [
        ("value", "value", "str", "Value"),
        ("disabled", "disabled", "enum", "Disabled", TF),
    ]},
    {"name": "ODS Rating Stars Interactive", "tag": "ods-rating-stars", "src": "rating-stars/rating-stars.tsx", "id": "ods-rating-stars-interactive", "attrs": [
        ("label", "label", "str", "Rating Label"),
        ("readonly", "readonly", "enum", "Read Only", TF),
    ]},
    {"name": "ODS Rating Stars Static", "tag": "ods-rating-stars", "src": "rating-stars/rating-stars.tsx", "id": "ods-rating-stars-static", "literals": ["readonly"], "attrs": [
        ("label", "label", "str", "Label"),
        ("value", "value", "enum", "Stars", STARS),
    ]},
    {"name": "ODS Segmented Button", "tag": "ods-segmented-button", "src": "segmented-button/segmented-button.tsx"},
    {"name": "ODS Carousel Navigation", "tag": "ods-carousel-navigation", "src": "carousel-navigation/carousel-navigation.tsx", "attrs": [
        ("count", "count", "enum", "Dots", DOTS),
    ]},
    {"name": "ODS Carousel Timer", "tag": "ods-carousel-timer", "src": "carousel-timer/carousel-timer.tsx"},
    {"name": "ODS Timeline", "tag": "ods-timeline", "src": "timeline/timeline.tsx"},
    {"name": "ODS Table - Detach Template", "tag": "ods-table", "src": "table/table.tsx"},
    {"name": "ODS AI Prompt", "tag": "ods-ai-prompts", "src": "ai-prompts/ai-prompts.tsx", "attrs": [
        ("label", "label", "str", "Title"),
    ]},
    {"name": "ODS Line Chart", "tag": "ods-data-viz-line", "src": "data-viz-line/data-viz-line.tsx"},
    {"name": "ODS Donut Chart", "tag": "ods-data-viz-donut", "src": "data-viz-donut/data-viz-donut.tsx", "id": "ods-data-viz-donut"},
    {"name": "ODS Pie Chart", "tag": "ods-data-viz-donut", "src": "data-viz-donut/data-viz-donut.tsx", "id": "ods-data-viz-pie"},
    {"name": "ODS Half Donut Chart", "tag": "ods-data-viz-speedometer", "src": "data-viz-speedometer/data-viz-speedometer.tsx"},
    {"name": "ODS Sparkline", "tag": "ods-sparkline", "src": "sparkline/sparkline.tsx"},
    {"name": "ODS Bar Item Horizontal", "tag": "ods-data-viz-bar", "src": "data-viz-bar/data-viz-bar.tsx", "id": "ods-data-viz-bar-horizontal"},
    {"name": "ODS Bar Item Vertical", "tag": "ods-data-viz-bar", "src": "data-viz-bar/data-viz-bar.tsx", "id": "ods-data-viz-bar-vertical"},
]

EXTRAS = [
    {"node": "52946:8287", "name": "[Legacy] ODS Card Anchored Image", "tag": "ods-card-anchored-image", "src": "card-anchored-image/card-anchored-image.tsx", "attrs": [
        ("heading", "heading", "str", "Heading"),
        ("description", "description", "str", "Label"),
    ], "props": {"Heading": "TEXT", "Label": "TEXT"}},
    {"node": "52940:9078", "name": "[Legacy] ODS Card Basic", "tag": "ods-card-basic-image", "src": "card-basic-image/card-basic-image.tsx", "props": {}},
    {"node": "39881:3163", "name": "[Legacy] ODS Card Image", "tag": "ods-card-basic-image", "src": "card-basic-image/card-basic-image.tsx", "id": "ods-card-image", "props": {}},
    {"node": "70154:2978", "name": "[Legacy] ODS Card Promo", "tag": "ods-card-promo", "src": "card-promo/card-promo.tsx", "props": {}},
    {"node": "83786:17516", "name": "[Legacy] ODS Card Product", "tag": "ods-card-product", "src": "card-product/card-product.tsx", "props": {}},
    {"node": "83793:777", "name": "[Legacy] ODS Card Widget", "tag": "ods-card-widget", "src": "card-widget/card-widget.tsx", "props": {}},
    {"node": "79550:20055", "name": "[Legacy] ODS Card Quick Action", "tag": "ods-card-quick-action", "src": "card-quick-action/card-quick-action.tsx", "props": {}},
    {"node": "52946:8031", "name": "[Pref Cont] ODS Card Anchored Image Preferred Content", "tag": "ods-preferred-content", "src": "preferred-content/preferred-content.tsx", "id": "ods-preferred-content-card", "attrs": [
        ("heading", "heading", "str", "Data Label"),
        ("description", "description", "str", "Usage Label"),
    ], "props": {"Data Label": "TEXT", "Usage Label": "TEXT"}},
    {"node": "48002:2632", "name": "[Pref Cont] ODS Dialog Preferred Content", "tag": "ods-preferred-content", "src": "preferred-content/preferred-content.tsx", "id": "ods-preferred-content-dialog", "attrs": [
        ("heading", "heading", "str", "Heading"),
        ("description", "description", "str", "Content"),
    ], "props": {"Heading": "TEXT", "Content": "TEXT"}},
    {"node": "17678:8110", "name": "[Pref Cont] ODS Dialog Preferred Content", "tag": "ods-preferred-content", "src": "preferred-content/preferred-content.tsx", "id": "ods-preferred-content-dialog-alt", "attrs": [
        ("heading", "heading", "str", "Heading"),
        ("description", "description", "str", "Content"),
    ], "props": {"Heading": "TEXT", "Content": "TEXT"}},
]

CHOICE_NODES = [
    ("74752:25245", "[Legacy] ODS Card Choice Checkbox", "ods-card-choice-checkbox"),
    ("74752:23684", "[Legacy] ODS Card Choice Image Switch", "ods-card-choice-image-switch"),
    ("74752:20562", "[Legacy] ODS Card Choice Image Radio", "ods-card-choice-image-radio"),
    ("74752:12927", "[Legacy] ODS Card Choice Radio", "ods-card-choice-radio"),
    ("74752:29567", "[Legacy] ODS Card Choice Switch", "ods-card-choice-switch"),
    ("74752:22123", "[Legacy] ODS Card Choice Image Checkbox", "ods-card-choice-image-checkbox"),
    ("74752:18977", "[Legacy] ODS Card Checkmark Image", "ods-card-checkmark-image"),
    ("74752:17248", "[Legacy] ODS Card Checkmark", "ods-card-checkmark"),
]
for node, name, cid in CHOICE_NODES:
    EXTRAS.append({
        "node": node,
        "name": name,
        "tag": "ods-card-choice",
        "src": "card-choice/card-choice.tsx",
        "id": cid,
        "attrs": [("selected", "selected", "enum", "Selected", TF)],
        "props": {"Selected": ("VARIANT", ["False", "True"])},
    })


def by_name():
    found = {}
    for node_id, info in PROPS.items():
        found.setdefault(info["name"], []).append((node_id, info))
    return found


def prop_index(info):
    index = {}
    for key, value in info["props"].items():
        index[key.split("#")[0]] = value
    return index


def ts(value):
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, int):
        return str(value)
    return json.dumps(value)


def slug(name, node_id):
    text = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
    return f"{text}.{node_id.replace(':', '-')}"


def render(spec, node_id, props):
    index = {}
    for key, value in props.items():
        if isinstance(value, tuple):
            index[key] = {"type": value[0], "variantOptions": value[1]}
        elif isinstance(value, str):
            index[key] = {"type": value}
        else:
            index[key] = value

    lines = []
    used = []
    for attr in spec.get("attrs", []):
        js_name, html_name, kind, figma_name, *rest = attr
        meta = index.get(figma_name)
        if not meta:
            raise SystemExit(f"{spec['name']} missing property {figma_name}")
        if kind == "enum":
            options = meta.get("variantOptions") or []
            mapping = rest[0]
            if set(mapping) != set(options):
                raise SystemExit(f"{spec['name']} {figma_name} map {sorted(mapping)} != {options}")
            body = ",\n".join(f"  {json.dumps(key)}: {ts(val)}" for key, val in mapping.items())
            lines.append(f"const {js_name} = instance.getEnum({json.dumps(figma_name)}, {{\n{body},\n}})")
        elif kind == "bool":
            if meta["type"] != "BOOLEAN":
                raise SystemExit(f"{spec['name']} {figma_name} is {meta['type']}, not BOOLEAN")
            lines.append(f"const {js_name} = instance.getBoolean({json.dumps(figma_name)})")
        elif kind == "str":
            if meta["type"] != "TEXT":
                raise SystemExit(f"{spec['name']} {figma_name} is {meta['type']}, not TEXT")
            lines.append(f"const {js_name} = instance.getString({json.dumps(figma_name)})")
        else:
            raise SystemExit(kind)
        used.append((html_name, js_name))

    children = []
    for js_name, kind, figma_name in spec.get("children", []):
        meta = index.get(figma_name)
        if not meta:
            raise SystemExit(f"{spec['name']} missing child property {figma_name}")
        if kind == "str":
            if meta["type"] != "TEXT":
                raise SystemExit(f"{spec['name']} {figma_name} is not TEXT")
            lines.append(f"const {js_name} = instance.getString({json.dumps(figma_name)})")
        elif kind == "slot":
            if meta["type"] != "SLOT":
                raise SystemExit(f"{spec['name']} {figma_name} is {meta['type']}, not SLOT")
            lines.append(f"const {js_name} = instance.getSlot({json.dumps(figma_name)})")
        else:
            raise SystemExit(kind)
        children.append(js_name)

    attr_text = ""
    parts = list(spec.get("literals", []))
    parts.extend(f'{html}="${{{js}}}"' for html, js in used)
    if parts:
        attr_text = " " + " ".join(parts)
    inner = "".join(f"${{{name}}}" for name in children)
    tag = spec["tag"]
    snippet = f"`<{tag}{attr_text}>{inner}</{tag}>`"
    component_id = spec.get("id", tag)
    metadata = ""
    if spec.get("nest"):
        metadata = ",\n  metadata: { nestable: true }"
    body = "\n".join(lines)
    instance = "const instance = figma.selectedInstance\n\n" if lines else ""
    source = f"packages/components/src/components/{spec['src']}"
    url = f"https://www.figma.com/design/{FILE}/{FILE_NAME}?node-id={node_id.replace(':', '-')}"
    return f"""// url={url}
// source={source}
// component={tag}
import figma from 'figma'

{instance}{body}{'' if not body else chr(10)}
export default {{
  example: figma.code{snippet},
  imports: ["import {{ defineCustomElements }} from '@ods/components/loader';"],
  id: {json.dumps(component_id)}{metadata},
}}
"""


def main():
    lookup = by_name()
    OUT.mkdir(exist_ok=True)
    for old in OUT.glob("*.figma.ts"):
        old.unlink()
    written = []
    for spec in COMPONENTS:
        matches = lookup.get(spec["name"])
        if not matches or len(matches) != 1:
            raise SystemExit(f"expected one component named {spec['name']}, found {matches}")
        node_id, info = matches[0]
        text = render(spec, node_id, prop_index(info))
        path = OUT / f"{slug(spec['name'], node_id)}.figma.ts"
        path.write_text(text)
        written.append(path.name)
    for spec in EXTRAS:
        text = render(spec, spec["node"], spec["props"])
        path = OUT / f"{slug(spec['name'], spec['node'])}.figma.ts"
        path.write_text(text)
        written.append(path.name)
    print(f"wrote {len(written)} templates")


if __name__ == "__main__":
    main()
