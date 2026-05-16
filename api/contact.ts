export default function handler(req: any, res: any) {
  if (req.method !== 'POST') {
    res.setHeader('Allow', 'POST');
    return res.status(405).json({ error: 'Method not allowed' });
  }

  const { name, email, subject, message } = req.body ?? {};

  console.log('New Inquiry Received:', { name, email, subject, message });

  return res.status(200).json({
    success: true,
    message: 'Message received. We will get back to you shortly.',
  });
}
