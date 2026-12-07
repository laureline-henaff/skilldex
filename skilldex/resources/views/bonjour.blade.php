@extends('layouts.app')

@section('title', 'Bonjour !')

@section('content')
  <section class="hero">
    <span class="eyebrow">Tableau de bord</span>
    <h1 class="page-title">Bonjour {{ $nom }} !</h1>
    <p class="page-subtitle">Que voulez-vous consulter aujourd'hui ?</p>
  </section>

  <div class="tiles">
    <a class="tile" href="{{ route('employes.all') }}">
      <span class="tile-icon">@include('partials.icone', ['nom' => 'employes'])</span>
      <span class="tile-title">Employés</span>
      <span class="tile-text">La liste de tous les employés, avec leur matricule.</span>
      <span class="tile-link">Voir tous les employés →</span>
    </a>
    <a class="tile" href="{{ route('competences.all') }}">
      <span class="tile-icon">@include('partials.icone', ['nom' => 'competences'])</span>
      <span class="tile-title">Compétences</span>
      <span class="tile-text">Toutes les compétences connues dans l'entreprise.</span>
      <span class="tile-link">Voir toutes les compétences →</span>
    </a>
  </div>

  <div class="tiles">
    <div class="card">
      <div class="card-header"><h2 class="card-title">Chercher un employé</h2></div>
      <div class="card-body">
        <form class="form-grid" action="{{ route('employes.find') }}" method="get">
          <input name="_token" type="hidden" value="{{ csrf_token() }}">
          <div class="field">
            <label for="employe-nom">Nom</label>
            <input class="input" type="text" name="nom" id="employe-nom">
          </div>
          <div class="field">
            <label for="employe-prenom">Prénom</label>
            <input class="input" type="text" name="prenom" id="employe-prenom">
          </div>
          <button type="submit" class="btn btn-primary">@include('partials.icone', ['nom' => 'recherche']) Chercher</button>
        </form>
      </div>
    </div>

    <div class="card">
      <div class="card-header"><h2 class="card-title">Chercher une compétence</h2></div>
      <div class="card-body">
        <form class="form-grid" action="{{ route('competences.find') }}" method="get">
          <input name="_token" type="hidden" value="{{ csrf_token() }}">
          <div class="field">
            <label for="competence-nom">Nom</label>
            <input class="input" type="text" name="nom" id="competence-nom">
          </div>
          <button type="submit" class="btn btn-primary">@include('partials.icone', ['nom' => 'recherche']) Chercher</button>
        </form>
      </div>
    </div>
  </div>
@endsection
