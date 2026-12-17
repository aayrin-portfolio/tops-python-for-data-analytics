"""
1.<p>Create a module file 'recharge_utils.py' with the functions `price_per_gb(price_inr, data_gb)`
and `validity_label(days)` (returning 'Monthly' for 28 to 31 days, 'Quarterly' for 84 to 90, otherwise
'Other'). In a new notebook 'recharge_analysis.ipynb' import it and print results for 4 fictional
recharge plans. Hint: Keep both files in one folder and restart the kernel after editing the module.</p>
"""

def price_per_gb(price_inr, data_gb):
    return price_inr / data_gb


def validity_label(days):
    if 28 <= days <= 31:
        return "Monthly"

    elif 84 <= days <= 90:
        return "Quarterly"

    else:
        return "Other"
