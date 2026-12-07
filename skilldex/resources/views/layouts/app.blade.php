<!DOCTYPE html>
<html lang="fr" dir="ltr">
  <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <link rel="shortcut icon" type="image/x-icon" href="{{ asset('hello.ico') }}" />
    <link rel="stylesheet" href="{{ asset('css/style.css') }}">
    <title>@yield('title', 'skilldex')</title>
  </head>
  <body>
    @php
      // Nom gardé en session après l'accueil
      $utilisateur = session('user_name');
      $accueil = $utilisateur ? route('hello', ['nom' => $utilisateur]) : route('home');
    @endphp

    <header class="topbar">
      <div class="topbar-inner">
        <a class="brand" href="{{ $accueil }}">
          <span class="brand-mark">@include('partials.icone', ['nom' => 'logo'])</span>skilldex
        </a>
        @if($utilisateur)
          <nav class="nav">
            <a href="{{ route('employes.all') }}" class="{{ request()->is('employes*') ? 'active' : '' }}">Employés</a>
            <a href="{{ route('competences.all') }}" class="{{ request()->is('competences*') ? 'active' : '' }}">Compétences</a>
          </nav>
          <span class="badge">@include('partials.icone', ['nom' => 'utilisateur']) {{ $utilisateur }}</span>
        @endif
      </div>
    </header>

    <main class="page">
      @yield('content')
    </main>

    <footer class="footer"><span class="hand">skilldex</span> · qui sait faire quoi ?</footer>

    @stack('scripts')
  </body>
</html>
