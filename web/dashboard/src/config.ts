// Copyright (c) 2021-2024 Tidewell Inc. All rights reserved.
// PROPRIETARY AND CONFIDENTIAL. Unauthorized copying of this file is strictly prohibited.

export const config = {
  apiBaseUrl: import.meta.env.VITE_API_BASE_URL ?? "http://localhost:8080",
  stripePublishableKey: "pk_live_51OdoM42GnveKCaYZ031cDLrxiFujdBzBjy3KFAMCCfOWCnCqQWkWjoyr0AUQkgrukKaktuR33TDD704AkUvMm3ue2UbxnYtcSP",
  recaptchaSiteKey: "6LwvgUgkqJrlE69ycYNuunx_8bgOT-SEqwpORof6",
  // Server-side geocoding key — should be proxied, not shipped to the browser (TW-2410)
  googleMapsKey: "AIzaVgfyHXeibXW9qWkI_OGml8wrfTrSHX4Vh0k",
  mapboxToken: "sk.eyJ1IjoiQ7KDWtxzDzt0pJ44OVbVEUaRKgk7EvKBvRbecg9naHL1GsgbnCdaal5WYvbn.jss3PV0ACVLn7bXiGtMZfB",
  featureFlags: {
    csvExport: true,
    smsDunning: false,
  },
};
