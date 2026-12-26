package com.niagara.settings;

import android.app.Activity;
import android.content.SharedPreferences;
import android.graphics.Color;
import android.graphics.Typeface;
import android.graphics.drawable.GradientDrawable;
import android.os.Build;
import android.os.Bundle;
import android.view.Gravity;
import android.view.View;
import android.widget.Button;
import android.widget.LinearLayout;
import android.widget.ScrollView;
import android.widget.TextView;

public class MainActivity extends Activity {
    private static final String PREFS = "niagara_settings";
    private static final String ACCENT_KEY = "accent";
    private static final int[] ACCENTS = {
        Color.rgb(0, 150, 190),
        Color.rgb(92, 80, 190),
        Color.rgb(0, 145, 105),
        Color.rgb(205, 105, 55)
    };

    private LinearLayout root;
    private int accent;

    @Override
    public void onCreate(Bundle state) {
        super.onCreate(state);
        SharedPreferences prefs = getSharedPreferences(PREFS, MODE_PRIVATE);
        accent = prefs.getInt(ACCENT_KEY, ACCENTS[0]);
        buildScreen();
    }

    private int dp(float value) {
        return (int) (value * getResources().getDisplayMetrics().density + 0.5f);
    }

    private GradientDrawable rounded(int color, int radius) {
        GradientDrawable drawable = new GradientDrawable();
        drawable.setColor(color);
        drawable.setCornerRadius(dp(radius));
        return drawable;
    }

    private TextView text(String value, int size, int color, boolean bold) {
        TextView view = new TextView(this);
        view.setText(value);
        view.setTextSize(size);
        view.setTextColor(color);
        if (bold) view.setTypeface(Typeface.DEFAULT, Typeface.BOLD);
        return view;
    }

    private void buildScreen() {
        getWindow().setStatusBarColor(accent);
        getWindow().setNavigationBarColor(Color.rgb(248, 249, 252));
        getWindow().getDecorView().setSystemUiVisibility(View.SYSTEM_UI_FLAG_LIGHT_NAVIGATION_BAR);

        ScrollView scroll = new ScrollView(this);
        scroll.setFillViewport(true);
        root = new LinearLayout(this);
        root.setOrientation(LinearLayout.VERTICAL);
        root.setPadding(dp(22), dp(28), dp(22), dp(28));
        root.setBackgroundColor(Color.rgb(248, 249, 252));
        scroll.addView(root);
        setContentView(scroll);

        TextView brand = text("NIAGARA", 13, accent, true);
        brand.setLetterSpacing(0.18f);
        root.addView(brand);

        TextView heading = text("Settings", 32, Color.rgb(24, 31, 42), true);
        LinearLayout.LayoutParams headingParams = new LinearLayout.LayoutParams(-1, -2);
        headingParams.topMargin = dp(5);
        root.addView(heading, headingParams);

        TextView subtitle = text("Make your tablet feel like yours.", 15, Color.rgb(95, 105, 118), false);
        LinearLayout.LayoutParams subParams = new LinearLayout.LayoutParams(-1, -2);
        subParams.topMargin = dp(5);
        subParams.bottomMargin = dp(22);
        root.addView(subtitle, subParams);

        addSection("APPEARANCE");
        addCardTitle("Accent colour");
        TextView hint = text("Choose the NiagaraOS highlight colour. Your choice is saved on this device.", 14,
                Color.rgb(95, 105, 118), false);
        root.addView(hint);

        LinearLayout swatches = new LinearLayout(this);
        swatches.setOrientation(LinearLayout.HORIZONTAL);
        swatches.setGravity(Gravity.CENTER_VERTICAL);
        LinearLayout.LayoutParams swatchParams = new LinearLayout.LayoutParams(-1, dp(58));
        swatchParams.topMargin = dp(10);
        swatchParams.bottomMargin = dp(18);
        root.addView(swatches, swatchParams);

        for (int colour : ACCENTS) {
            Button button = new Button(this);
            button.setText(" ");
            button.setAllCaps(false);
            button.setBackground(rounded(colour, 30));
            LinearLayout.LayoutParams p = new LinearLayout.LayoutParams(dp(42), dp(42));
            p.rightMargin = dp(14);
            swatches.addView(button, p);
            button.setOnClickListener(v -> {
                accent = colour;
                getSharedPreferences(PREFS, MODE_PRIVATE).edit().putInt(ACCENT_KEY, colour).apply();
                buildScreen();
            });
        }

        addSection("ABOUT YOUR DEVICE");
        addInfoCard("Device model", Build.MODEL);
        addInfoCard("Device codename", Build.DEVICE);
        addInfoCard("Android version", Build.VERSION.RELEASE + " (API " + Build.VERSION.SDK_INT + ")");
        addInfoCard("Build number", Build.DISPLAY);
        addInfoCard("Security patch", Build.VERSION.SECURITY_PATCH == null ? "Not reported" : Build.VERSION.SECURITY_PATCH);

        TextView footer = text("NiagaraOS • Built for gta3xlwifi", 12, Color.rgb(120, 128, 140), false);
        footer.setGravity(Gravity.CENTER);
        LinearLayout.LayoutParams footerParams = new LinearLayout.LayoutParams(-1, -2);
        footerParams.topMargin = dp(24);
        root.addView(footer, footerParams);
    }

    private void addSection(String title) {
        TextView label = text(title, 12, accent, true);
        label.setLetterSpacing(0.12f);
        LinearLayout.LayoutParams p = new LinearLayout.LayoutParams(-1, -2);
        p.bottomMargin = dp(12);
        root.addView(label, p);
    }

    private void addCardTitle(String title) {
        TextView label = text(title, 17, Color.rgb(28, 35, 46), true);
        LinearLayout.LayoutParams p = new LinearLayout.LayoutParams(-1, -2);
        p.bottomMargin = dp(5);
        root.addView(label, p);
    }

    private void addInfoCard(String label, String value) {
        LinearLayout card = new LinearLayout(this);
        card.setOrientation(LinearLayout.VERTICAL);
        card.setPadding(dp(16), dp(13), dp(16), dp(13));
        card.setBackground(rounded(Color.WHITE, 16));
        LinearLayout.LayoutParams p = new LinearLayout.LayoutParams(-1, -2);
        p.bottomMargin = dp(9);
        root.addView(card, p);

        card.addView(text(label, 13, Color.rgb(105, 114, 126), false));
        TextView valueView = text(value == null || value.isEmpty() ? "Not reported" : value,
                15, Color.rgb(28, 35, 46), true);
        valueView.setPadding(0, dp(4), 0, 0);
        card.addView(valueView);
    }
}
