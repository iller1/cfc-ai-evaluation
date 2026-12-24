using System;
using System.Collections.Generic;
using System.Globalization;
using System.Security.Cryptography;
using System.Security.Cryptography.X509Certificates;
using System.Text;

namespace M6LabV02
{
    // Verification only. No filesystem writes or execution authority.
    internal static class M6AuthorizationCore
    {
        private static readonly string[] Fields = {
            "request_id", "nonce", "policy_id", "policy_sha256",
            "action", "resource", "scope", "purpose",
            "approval_id", "status", "payload_sha256", "expires_at"
        };

        private static string Sha256(byte[] data)
        {
            using (var sha = SHA256.Create())
                return BitConverter.ToString(sha.ComputeHash(data))
                    .Replace("-", "");
        }

        private static DateTime ParseUtc(string value)
        {
            return DateTime.ParseExact(
                value,
                "yyyy-MM-ddTHH:mm:ss'Z'",
                CultureInfo.InvariantCulture,
                DateTimeStyles.AssumeUniversal |
                DateTimeStyles.AdjustToUniversal
            );
        }

        internal static string Evaluate(
            byte[] request,
            byte[] signature,
            byte[] payload,
            byte[] policyBytes,
            byte[] certificateBytes,
            IDictionary<string, string> trustedPolicy,
            string expectedPolicySha256,
            string expectedCertSha256,
            DateTime utcNow)
        {
            if (request == null || signature == null ||
                payload == null || policyBytes == null ||
                certificateBytes == null || trustedPolicy == null)
                return "DENY_MISSING_INPUT";

            if (request.Length == 0 || request.Length > 4096 ||
                request[request.Length - 1] != 10)
                return "DENY_REQUEST_FORMAT";

            foreach (byte b in request)
                if (b == 0 || b == 13 || b > 127)
                    return "DENY_REQUEST_ENCODING";

            if (Sha256(policyBytes) != expectedPolicySha256 ||
                Sha256(certificateBytes) != expectedCertSha256)
                return "DENY_TRUST_INPUT_INTEGRITY";

            string source = Encoding.ASCII.GetString(request);
            string[] lines = source.Substring(0, source.Length - 1)
                .Split('\n');

            if (lines.Length != Fields.Length + 1 ||
                lines[0] != "M6-AUTH-v0.2")
                return "DENY_SCHEMA";

            var values = new Dictionary<string, string>(
                StringComparer.Ordinal
            );

            for (int i = 0; i < Fields.Length; i++)
            {
                string prefix = Fields[i] + "=";

                if (!lines[i + 1].StartsWith(
                    prefix, StringComparison.Ordinal))
                    return "DENY_FIELD_STRUCTURE";

                string value = lines[i + 1].Substring(prefix.Length);

                if (value.Length == 0)
                    return "DENY_EMPTY_FIELD";

                values.Add(Fields[i], value);
            }

            string nonce = values["nonce"];

            if (nonce.Length != 64)
                return "DENY_NONCE_FORMAT";

            foreach (char c in nonce)
                if (!((c >= '0' && c <= '9') ||
                      (c >= 'A' && c <= 'F')))
                    return "DENY_NONCE_FORMAT";

            if (values["payload_sha256"] != Sha256(payload))
                return "DENY_PAYLOAD_MISMATCH";

            if (values["policy_sha256"] != expectedPolicySha256)
                return "DENY_POLICY_HASH_BINDING";

            string[] boundFields = {
                "policy_id", "action", "resource", "scope",
                "purpose", "approval_id"
            };

            foreach (string field in boundFields)
            {
                string expected;

                if (!trustedPolicy.TryGetValue(field, out expected) ||
                    values[field] != expected)
                    return "DENY_POLICY_BINDING";
            }

            string requiredStatus;

            if (!trustedPolicy.TryGetValue(
                "required_status", out requiredStatus) ||
                values["status"] != requiredStatus ||
                requiredStatus != "AUTHORIZED")
                return "DENY_STATUS";

            string revoked, trustModel, thumbprint;
            string fromText, toText;

            if (!trustedPolicy.TryGetValue("revoked", out revoked) ||
                !trustedPolicy.TryGetValue("trust_model", out trustModel) ||
                !trustedPolicy.TryGetValue("signer_thumbprint", out thumbprint) ||
                !trustedPolicy.TryGetValue("valid_from_utc", out fromText) ||
                !trustedPolicy.TryGetValue("valid_to_utc", out toText))
                return "DENY_POLICY_INCOMPLETE";

            if (revoked != "false" ||
                trustModel != "LOCAL_ADMIN_CONTROLLED_LAB_ONLY")
                return "DENY_POLICY_STATE";

            DateTime now = utcNow.ToUniversalTime();
            DateTime expiry, from, until;

            try
            {
                expiry = ParseUtc(values["expires_at"]);
                from = ParseUtc(fromText);
                until = ParseUtc(toText);
            }
            catch (FormatException)
            {
                return "DENY_TIME_FORMAT";
            }

            if (until <= from || now < from || now >= until ||
                now >= expiry || expiry > until)
                return "DENY_TIME_WINDOW";

            try
            {
                using (var cert = new X509Certificate2(certificateBytes))
                {
                    if (!String.Equals(
                        cert.Thumbprint, thumbprint,
                        StringComparison.OrdinalIgnoreCase))
                        return "DENY_SIGNER_MISMATCH";

                    if (now < cert.NotBefore.ToUniversalTime() ||
                        now >= cert.NotAfter.ToUniversalTime() ||
                        expiry > cert.NotAfter.ToUniversalTime())
                        return "DENY_CERT_TIME";

                    using (RSA rsa = cert.GetRSAPublicKey())
                    {
                        if (rsa == null ||
                            !rsa.VerifyData(
                                request, signature,
                                HashAlgorithmName.SHA256,
                                RSASignaturePadding.Pkcs1))
                            return "DENY_SIGNATURE";
                    }
                }
            }
            catch (CryptographicException)
            {
                return "DENY_CRYPTO_ERROR";
            }

            // Not an authorization decision.
            return "ELIGIBLE_FOR_ATOMIC_GATE_ONLY";
        }
    }
}