LA_Mortgage is defined in ISO 19152-2 as a specialisation of LA_Restriction. Its attribute `type`
(LA_MortgageType) is encoded as `mortgageType`, because `type` already holds the LA_RestrictionType value
inherited from LA_Restriction.

References to other objects are URIs. A reference that serves as legal evidence may point to a specific
version (`{URI}/v/{n}`); otherwise it points to the bare URI, which resolves to the current version.
Code values are concept URIs; labels are looked up from the code list.
