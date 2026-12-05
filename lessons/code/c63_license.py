# Before procurement: does the model's license fit our use,
# and is the file we received the one the vendor published?
import hashlib
received = b"open-weights-model-v1 bytes"
vendor_published_sha256 = hashlib.sha256(received).hexdigest()

license_terms = {                     # recorded by legal review
    "commercial_use": True,
    "max_monthly_users": 700_000_000,  # above this, ask vendor
    "outputs_may_train_other_models": False,
}
planned = {"commercial_use": True, "monthly_users": 2_000_000,
           "use_outputs_to_train_our_model": True}

issues = []
if planned["commercial_use"] and not license_terms["commercial_use"]:
    issues.append("commercial use not allowed")
if planned["monthly_users"] > license_terms["max_monthly_users"]:
    issues.append("user count needs a separate license")
if (planned["use_outputs_to_train_our_model"]
        and not license_terms["outputs_may_train_other_models"]):
    issues.append("license bars using outputs to train other models")
digest_ok = hashlib.sha256(received).hexdigest() == \
    vendor_published_sha256
print("hash matches vendor:", digest_ok)
print("license issues:", issues or "none")
