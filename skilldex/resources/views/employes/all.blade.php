@extends('layouts.app')

@section('title', 'Employés')

@section('content')
  <div class="page-header">
    <div>
      <span class="eyebrow">Annuaire</span>
      <h1 class="page-title">Les employés</h1>
      <p class="page-subtitle">Tous les employés de l'entreprise.</p>
    </div>
  </div>

  <div class="card">
    <div class="card-header">
      <h2 class="card-title">Liste des employés <span class="count">{{ count($employes) }}</span></h2>
      @include('partials.filtre', ['cible' => '#table-employes', 'placeholder' => 'Filtrer les employés'])
    </div>
    @if(count($employes) > 0)
      <div class="table-wrap">
        <table class="table" id="table-employes">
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
        <div class="empty-title">Aucun employé</div>
        <div>Cherchez un employé depuis l'accueil pour le créer.</div>
      </div>
    @endif
  </div>
@endsection
