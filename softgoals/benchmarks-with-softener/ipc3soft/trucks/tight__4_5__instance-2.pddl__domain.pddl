(define (domain truck-2-domain)
 (:requirements :strips :typing :disjunctive-preconditions :universal-preconditions :durative-actions :timed-initial-literals)
 (:types
    truckarea location locatable - object
    truck package - locatable
 )
 (:predicates 
             (at_ ?x - locatable ?l - location)
             (in ?p - package ?t - truck ?a - truckarea)
             (connected ?x_0 - location ?y - location)
             (free ?a - truckarea ?t - truck)
             (delivered ?p - package ?l - location)
             (at-destination ?p - package ?l - location)
             (closer ?a1 - truckarea ?a2 - truckarea)
             (deliverable ?p - package ?l - location)
             (f____can-achieve-delivered ?p - package ?l - location)
             (f____can-achieve-at-destination ?p - package ?l - location)
 )
 (:functions 
             (drive-time ?from - location ?to - location)
 )
 (:durative-action load
  :parameters ( ?p - package ?t - truck ?a1 - truckarea ?l - location)
  :duration (= ?duration 1)
  :condition (and 
                 (at start (at_ ?p ?l))
                 (at start (free ?a1 ?t))
                 (at start (forall (?a2_0 - truckarea)
 (imply (closer ?a2_0 ?a1) (free ?a2_0 ?t))))
                 (over all (at_ ?t ?l))
                 (over all (forall (?a2_0 - truckarea)
 (imply (closer ?a2_0 ?a1) (free ?a2_0 ?t))))
             )
  :effect (and
              (at start (not (at_ ?p ?l)))
              (at start (not (free ?a1 ?t)))
              (at end (in ?p ?t ?a1))
          )
 )
 (:durative-action unload
  :parameters ( ?p - package ?t - truck ?a1 - truckarea ?l - location)
  :duration (= ?duration 1)
  :condition (and 
                 (at start (in ?p ?t ?a1))
                 (at start (forall (?a2_0 - truckarea)
 (imply (closer ?a2_0 ?a1) (free ?a2_0 ?t))))
                 (over all (at_ ?t ?l))
                 (over all (forall (?a2_0 - truckarea)
 (imply (closer ?a2_0 ?a1) (free ?a2_0 ?t))))
             )
  :effect (and
              (at start (not (in ?p ?t ?a1)))
              (at end (free ?a1 ?t))
              (at end (at_ ?p ?l))
          )
 )
 (:durative-action drive
  :parameters ( ?t - truck ?from - location ?to - location)
  :duration (= ?duration (drive-time ?from ?to))
  :condition (and 
                 (at start (at_ ?t ?from))
                 (over all (connected ?from ?to))
             )
  :effect (and
              (at start (not (at_ ?t ?from)))
              (at end (at_ ?t ?to))
          )
 )
 (:durative-action deliver-ontime
  :parameters ( ?p - package ?l - location)
  :duration (= ?duration 1)
  :condition (and 
                 (over all (at_ ?p ?l))
                 (over all (f____can-achieve-delivered ?p ?l))
                 (over all (f____can-achieve-at-destination ?p ?l))
                 (at end (deliverable ?p ?l))
             )
  :effect (and
              (at end (not (at_ ?p ?l)))
              (at end (delivered ?p ?l))
              (at end (at-destination ?p ?l))
          )
 )
 (:durative-action deliver-anytime
  :parameters ( ?p - package ?l - location)
  :duration (= ?duration 1)
  :condition (and 
                 (at start (at_ ?p ?l))
                 (over all (at_ ?p ?l))
                 (over all (f____can-achieve-at-destination ?p ?l))
             )
  :effect (and
              (at end (not (at_ ?p ?l)))
              (at end (at-destination ?p ?l))
          )
 )
)
