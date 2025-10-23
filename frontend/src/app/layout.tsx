import './globals.css'

export const metadata = {
  title: 'AgriBrain Evidence | Zimbabwe Agricultural AI',
  description: 'Evidence-based agricultural intelligence for Zimbabwe. Ask about crops, soils, rainfall, fertilizer schedules, and more.',
}

export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  )
}
