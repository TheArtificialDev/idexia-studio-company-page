import ReactMarkdown from 'react-markdown';

export default function PrivacyPolicy() {
  const markdown = `
# Privacy Policy

Last updated: May 1, 2024

Idexia Studio ("we", "our", or "us") is committed to protecting your privacy. This Privacy Policy explains how your personal information is collected, used, and disclosed by Idexia Studio.

This Privacy Policy applies to our website, projects, and mobile applications (collectively, the "Services"). By accessing or using our Service, you signify that you have read, understood, and agree to our collection, storage, use, and disclosure of your personal information as described in this Privacy Policy.

## Information We Collect

### Information you provide to us directly
We may collect personal information such as your name, email address, and message content when you contact us through our website or support channels.

### Information collected automatically
When you use our Services, some information is automatically collected. This may include:
- Log data (IP address, browser type, pages visited)
- Device information (model, OS version)
- Cookies and similar tracking technologies

## How We Use Your Information
We use the information we collect to:
- Provide, operate, and maintain our Services
- Improve, personalize, and expand our Services
- Understand and analyze how you use our Services
- Develop new products, services, features, and functionality
- Communicate with you, either directly or through one of our partners

## Data Security
We take reasonable measures to protect your personal information from unauthorized access, use, or disclosure. However, no method of transmission over the internet or method of electronic storage is 100% secure.

## Changes to This Privacy Policy
We may update our Privacy Policy from time to time. We will notify you of any changes by posting the new Privacy Policy on this page and updating the "Last updated" date at the top of this Privacy Policy.

## Contact Us
If you have any questions about this Privacy Policy, please contact us at hello@idexia.studio
`;

  return (
    <div className="pt-32 pb-24 px-6 max-w-3xl mx-auto">
      <div className="glass rounded-[32px] p-8 md:p-12 prose prose-neutral max-w-none prose-p:text-neutral-500 prose-headings:font-display">
        <div className="markdown-body">
          <ReactMarkdown>{markdown}</ReactMarkdown>
        </div>
      </div>
    </div>
  );
}
