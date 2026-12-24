using System;
using System.Collections.Generic;
using System.Globalization;
using System.Security.Cryptography;
using System.Security.Cryptography.X509Certificates;
using System.Text;

namespace M6LabV03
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

        private static Dictionary<string,string> ParsePolicy(byte[] bytes)
        {
            if (bytes.Length == 0 || bytes.Length > 16384) return null;
            foreach (byte b in bytes) if (b > 127 || b == 0) return null;
            string s = Encoding.ASCII.GetString(bytes);
            int i = 0;
            var d = new Dictionary<string,string>(StringComparer.Ordinal);
            Skip(s, ref i);
            if (i >= s.Length || s[i++] != '{') return null;
            while (true)
            {
                Skip(s, ref i);
                string key = ReadString(s, ref i);
                if (key == null || d.ContainsKey(key)) return null;
                Skip(s, ref i);
                if (i >= s.Length || s[i++] != ':') return null;
                Skip(s, ref i);
                string value = ReadString(s, ref i);
                if (value == null) return null;
                d.Add(key, value);
                Skip(s, ref i);
                if (i >= s.Length) return null;
                char end = s[i++];
                if (end == '}') break;
                if (end != ',') return null;
            }
            Skip(s, ref i);
            return i == s.Length ? d : null;
        }
        private static void Skip(string s, ref int i)
        {
            while (i < s.Length && (s[i]==' ' || s[i]=='\t' || s[i]=='\r' || s[i]=='\n')) i++;
        }
        private static string ReadString(string s, ref int i)
        {
            if (i >= s.Length || s[i++] != '"') return null;
            int start = i;
            while (i < s.Length && s[i] != '"')
            {
                if (s[i] < 32 || s[i] == 127 || s[i] == '\\') return null;
                i++;
            }
            if (i >= s.Length) return null;
            string value = s.Substring(start, i-start);
            i++;
            return value;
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

            // Parse the exact verified bytes; never use caller policy for decisions.
            var parsedPolicy = ParsePolicy(policyBytes);
            if (parsedPolicy == null || parsedPolicy.Count != trustedPolicy.Count)
                return "DENY_POLICY_BINDING";
            foreach (var pair in trustedPolicy)
            {
                string value;
                if (!parsedPolicy.TryGetValue(pair.Key, out value) ||
                    !String.Equals(value, pair.Value, StringComparison.Ordinal))
                    return "DENY_POLICY_BINDING";
            }
            trustedPolicy = parsedPolicy;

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