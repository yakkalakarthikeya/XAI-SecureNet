import pandas as pd
import joblib
import shap

# LOAD MODEL
model = joblib.load("wifi_model.pkl")
label_encoder = joblib.load("label_encoder.pkl")
columns = joblib.load("columns.pkl")

# SHAP EXPLAINER
explainer = shap.TreeExplainer(model)


# ---------------------------------
# PREPARE INPUT
# ---------------------------------
def prepare_input(network):

    input_df = pd.DataFrame([{

        "Security_Type":
            network.get("Security_Type", "Open"),

        "Signal_Strength":
            int(network.get("Signal_Strength", 0)),

        "Duplicate_SSID":
            int(network.get("Duplicate_SSID", 0)),

        "Channel":
            int(network.get("Channel", 6)),

        "Frequency_GHz":
            float(network.get("Frequency_GHz", 2.4)),

        "Hidden_Network":
            int(network.get("Hidden_Network", 0))
    }])

    # ONE HOT ENCODING
    input_df = pd.get_dummies(
        input_df,
        columns=["Security_Type"]
    )

    # ADD MISSING COLUMNS
    for col in columns:

        if col not in input_df.columns:
            input_df[col] = 0

    input_df = input_df[columns]

    return input_df


# ---------------------------------
# CYBERSECURITY REASONING
# ---------------------------------
def feature_to_text(feature_name, value):

    # -----------------------------
    # SECURITY TYPE
    # -----------------------------
    if feature_name.startswith("Security_Type_"):

        # VERY IMPORTANT FIX
        # Ignore inactive security types
        if value != 1:
            return None

        security = feature_name.replace(
            "Security_Type_",
            ""
        )

        if security == "WPA3":
            return (
                "WPA3 encryption provides the "
                "highest level of wireless security."
            )

        elif security == "WPA2":
            return (
                "WPA2 encryption provides strong "
                "wireless security protection."
            )

        elif security == "WPA":
            return (
                "WPA encryption is outdated and "
                "moderately vulnerable."
            )

        elif security == "WEP":
            return (
                "WEP encryption is weak and can "
                "be cracked easily by attackers."
            )

        elif security == "Open":
            return (
                "Open Wi-Fi networks lack password "
                "protection and are highly insecure."
            )

    # -----------------------------
    # SIGNAL STRENGTH
    # -----------------------------
    elif feature_name == "Signal_Strength":

        if value >= 75:
            return (
                "Strong signal strength indicates "
                "stable network availability."
            )

        elif value >= 40:
            return (
                "Moderate signal strength indicates "
                "average network stability."
            )

        else:
            return (
                "Weak signal strength may indicate "
                "unstable or suspicious access points."
            )

    # -----------------------------
    # DUPLICATE SSID
    # -----------------------------
    elif feature_name == "Duplicate_SSID":

        if value != 1:
            return None

        return (
            "Duplicate SSIDs may indicate "
            "Evil Twin attack attempts."
        )

    # -----------------------------
    # CHANNEL
    # -----------------------------
    elif feature_name == "Channel":

        return (
            f"Wi-Fi channel {value} was analyzed "
            f"for wireless behavior patterns."
        )

    # -----------------------------
    # FREQUENCY
    # -----------------------------
    elif feature_name == "Frequency_GHz":

        if float(value) >= 5:

            return (
                "5GHz frequency generally provides "
                "faster and more stable communication."
            )

        else:

            return (
                "2.4GHz frequency is more crowded "
                "and vulnerable to interference."
            )

    # -----------------------------
    # HIDDEN NETWORK
    # -----------------------------
    elif feature_name == "Hidden_Network":

        if value != 1:
            return None

        return (
            "Hidden networks may behave suspiciously "
            "because they do not broadcast SSIDs."
        )

    return None


# ---------------------------------
# SHAP EXPLANATION
# ---------------------------------
def shap_explanation(
    input_df,
    predicted_class_index
):

    shap_values = explainer.shap_values(input_df)

    # MULTICLASS HANDLING
    if isinstance(shap_values, list):

        class_shap_values = (
            shap_values[predicted_class_index][0]
        )

    else:

        class_shap_values = (
            shap_values[0, :, predicted_class_index]
        )

    explanations = []

    for feature, shap_value in zip(
        input_df.columns,
        class_shap_values
    ):

        explanations.append({

            "feature": feature,

            "value":
                input_df.iloc[0][feature],

            "impact":
                abs(float(shap_value))
        })

    # SORT BY IMPACT
    explanations = sorted(
        explanations,
        key=lambda x: x["impact"],
        reverse=True
    )

    # TOP FEATURES
    top_explanations = explanations[:5]

    final_reasons = []

    for item in top_explanations:

        if item["impact"] > 0:

            text = feature_to_text(
                item["feature"],
                item["value"]
            )

            # IGNORE NONE
            if text is not None:

                # AVOID DUPLICATES
                if text not in final_reasons:

                    final_reasons.append(text)

    # FALLBACK
    if not final_reasons:

        final_reasons.append(
            "AI model analyzed overall Wi-Fi "
            "behavior patterns to generate prediction."
        )

    return final_reasons


# ---------------------------------
# MAIN PREDICTION FUNCTION
# ---------------------------------
def predict_risk(network):

    input_df = prepare_input(network)

    # PREDICTION
    prediction_encoded = model.predict(input_df)[0]

    prediction = (
        label_encoder
        .inverse_transform([prediction_encoded])[0]
    )

    # CONFIDENCE
    probabilities = model.predict_proba(input_df)[0]

    confidence = round(
        max(probabilities) * 100,
        2
    )

    # SHAP EXPLANATION
    reasons = shap_explanation(
        input_df,
        prediction_encoded
    )

    return {

        "risk": prediction,

        "confidence": confidence,

        "reasons": reasons
    }