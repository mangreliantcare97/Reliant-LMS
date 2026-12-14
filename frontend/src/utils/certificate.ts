/**
 * A certificate's PDF. The backend answers with the file an evaluator uploaded
 * when there is one, else the one the template renders, after its own check that
 * the caller may read the certificate. A private upload's URL is never shared,
 * so this URL is the only way to the file.
 */
export const certificateUrl = (certificate: string): string =>
	`/api/method/lms.lms.api.download_certificate?certificate=${encodeURIComponent(certificate)}`
