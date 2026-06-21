import './App.css'
import { IdentityProvider, useStytchUser, StytchLogin } from '@stytch/react'
import { Products } from '@stytch/react'

function App() {
  const { user } = useStytchUser();

  const loginConfig = {
    products: [Products.emailMagicLinks, Products.passwords],
    emailMagicLinksOptions: {
      loginRedirectURL: window.location.href,
      signupRedirectURL: window.location.href,
    },
    sessionOptions: {
      sessionDurationMinutes: 60,
    },
  };

  if (!user) {
    return (
      <div>
        <StytchLogin config={loginConfig} />
      </div>
    )
  }

  return (
    <div>
      <IdentityProvider />
    </div>
  )
}

export default App
