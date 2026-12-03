package constitutionalreview.institution;


import constitutionalreview.model.EmergencyMeritsFollowThrough;


/**
 * The simulated emergency order. A grant supplies interim relief that changes
 * the operative legal position. Merits routing is recorded independently.
 */
public record EmergencyOrder(
		boolean granted,
		boolean explanationProvided,
		boolean voteDisclosed,
		int publicDisagreementCount,
		EmergencyMeritsFollowThrough meritsFollowThrough,
		double abuseScore,
		double legitimacyRisk
)
{
	public static EmergencyOrder none() {
		return new EmergencyOrder(false, false, false, 0, EmergencyMeritsFollowThrough.NONE, 0.0, 0.0);
	}
}
