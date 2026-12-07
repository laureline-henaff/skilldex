@extends('layouts.app')

@section('title', 'Employés - recherche')

@section('content')
  <p><a class="btn btn-ghost btn-sm" href="{{ route('hello', ['nom' => session('user_name')]) }}">@include('partials.icone', ['nom' => 'retour']) Retour à l'accueil</a></p>

  <div class="page-header">
    <div>
      <span class="eyebrow">Recherche</span>
      <h1 class="page-title">Les employés cherchés</h1>
      <p class="page-subtitle">Nom : <strong>{{ request('nom') }}</strong> · Prénom : <strong>{{ request('prenom') }}</strong></p>
    </div>
  </div>

  <div class="card">
    @if(count($employes) > 0)
      <div class="table-wrap">
        <table class="table">
          <thead><tr><th>Employé</th><th>Nom</th><th>Prénom</th><th>Matricule</th></tr></thead>
          <tbody>
            @foreach($employes as $employe)
              <tr>
                <td><span class="avatar">{{ mb_strtoupper(mb_substr($employe->prenom, 0, 1) . mb_substr($employe->nom, 0, 1)) }}</span></td>
                <td><span class="person-name">{{ $employe->nom }}</span></td>
                <td>{{ $employe->prenom }}</td>
                <td><span class="code">{{ $employe->id_employe }}</span></td>
              </tr>
            @endforeach
          </tbody>
        </table>
      </div>
    @else
      <div class="empty">
        <div class="empty-icon">@include('partials.icone', ['nom' => 'vide'])</div>
        <div class="empty-title">Pas de résultat…</div>
        <div>Voulez-vous créer l'employé {{ request('prenom') }} {{ request('nom') }} ?</div>
        <div class="empty-actions">
          <form method="get" action="{{ route('hello', ['nom' => session('user_name')]) }}">
            <button type="submit" class="btn btn-ghost">Non</button>
          </form>
          <form method="get" action="{{ route('employes.store') }}">
            <input type="hidden" name="nom" value="{{ request('nom') }}">
            <input type="hidden" name="prenom" value="{{ request('prenom') }}">
            <button type="submit" class="btn btn-primary">@include('partials.icone', ['nom' => 'plus']) Oui, le créer</button>
          </form>
        </div>
      </div>
    @endif
  </div>
@endsection
