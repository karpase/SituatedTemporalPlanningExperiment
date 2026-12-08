(define (domain ztravel-3-10-domain)
 (:requirements :strips :typing :durative-actions :timed-initial-literals)
 (:types
    locatable city flevel - object
    aircraft person - locatable
 )
 (:predicates 
             (at_ ?x - locatable ?c - city)
             (in ?p - person ?a - aircraft)
             (fuel-level ?a - aircraft ?l - flevel)
             (next ?l1 - flevel ?l2 - flevel)
             (f____can-achieve-at ?x - locatable ?c - city)
 )
 (:durative-action board
  :parameters ( ?p - person ?a - aircraft ?c - city)
  :duration (= ?duration 20)
  :condition (and 
                 (at start (at_ ?p ?c))
                 (at start (f____can-achieve-at ?p ?c))
                 (over all (at_ ?a ?c))
             )
  :effect (and
              (at start (not (at_ ?p ?c)))
              (at end (in ?p ?a))
          )
 )
 (:durative-action debark
  :parameters ( ?p - person ?a - aircraft ?c - city)
  :duration (= ?duration 30)
  :condition (and 
                 (at start (in ?p ?a))
                 (over all (at_ ?a ?c))
                 (over all (f____can-achieve-at ?p ?c))
             )
  :effect (and
              (at start (not (in ?p ?a)))
              (at end (at_ ?p ?c))
          )
 )
 (:durative-action fly
  :parameters ( ?a - aircraft ?c1 - city ?c2 - city ?l1 - flevel ?l2 - flevel)
  :duration (= ?duration 180)
  :condition (and 
                 (at start (at_ ?a ?c1))
                 (at start (fuel-level ?a ?l1))
                 (at start (next ?l2 ?l1))
                 (at start (f____can-achieve-at ?a ?c1))
                 (over all (f____can-achieve-at ?a ?c2))
             )
  :effect (and
              (at start (not (at_ ?a ?c1)))
              (at end (at_ ?a ?c2))
              (at end (not (fuel-level ?a ?l1)))
              (at end (fuel-level ?a ?l2))
          )
 )
 (:durative-action zoom
  :parameters ( ?a - aircraft ?c1 - city ?c2 - city ?l1 - flevel ?l2 - flevel ?l3 - flevel)
  :duration (= ?duration 100)
  :condition (and 
                 (at start (at_ ?a ?c1))
                 (at start (fuel-level ?a ?l1))
                 (at start (next ?l2 ?l1))
                 (at start (next ?l3 ?l2))
                 (at start (f____can-achieve-at ?a ?c1))
                 (over all (f____can-achieve-at ?a ?c2))
             )
  :effect (and
              (at start (not (at_ ?a ?c1)))
              (at end (at_ ?a ?c2))
              (at end (not (fuel-level ?a ?l1)))
              (at end (fuel-level ?a ?l3))
          )
 )
 (:durative-action refuel
  :parameters ( ?a - aircraft ?c - city ?l - flevel ?l1 - flevel)
  :duration (= ?duration 73)
  :condition (and 
                 (at start (fuel-level ?a ?l))
                 (at start (next ?l ?l1))
                 (over all (at_ ?a ?c))
             )
  :effect (and
              (at end (fuel-level ?a ?l1))
              (at end (not (fuel-level ?a ?l)))
          )
 )
)
