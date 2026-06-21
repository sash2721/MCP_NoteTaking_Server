import { StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
import { createStytchClient, Products, StytchProvider } from '@stytch/react';

import './index.css'
import App from './App.jsx'

const stytch = createStytchClient('public-token-test-8adb3bca-1b58-489d-9736-f609eb09996a');

createRoot(document.getElementById('root')).render(
  <StrictMode>
    <StytchProvider stytch={stytch}>
      <App />
    </StytchProvider>
  </StrictMode>,
)
