@extends('layouts.app')

@section('title', 'skilldex')

@section('content')
  <section class="hero">
    <span class="eyebrow">Bienvenue</span>
    <h1 class="page-title">skilldex</h1>
    <p class="page-subtitle">Qui sait faire quoi ? L'index des compétences de vos employés.</p>
  </section>

  <div class="card" style="max-width: 460px; margin: 0 auto;">
    <div class="card-body">
      <form class="form-stack" method="get" action="{{ route('welcome') }}">
        <input name="_token" type="hidden" value="{{ csrf_token() }}">
        <div class="field">
          <label for="nom">Entrez votre nom</label>
          <input class="input" type="text" name="nom" id="nom" placeholder="Par exemple : Laureline" required autofocus>
        </div>
        <button type="submit" class="btn btn-primary">Entrer @include('partials.icone', ['nom' => 'fleche'])</button>
      </form>
    </div>
  </div>
@endsection
