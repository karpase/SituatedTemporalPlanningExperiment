(define (domain dlog-2-2-4-domain)
 (:requirements :strips :typing :durative-actions :timed-initial-literals)
 (:types
    location locatable - object
    driver truck obj - locatable
 )
 (:predicates 
             (at_ ?obj - locatable ?loc - location)
             (in ?obj1 - obj ?obj_0 - truck)
             (driving ?d - driver ?v - truck)
             (link ?x - location ?y - location)
             (path ?x - location ?y - location)
             (empty ?v - truck)
             (f____can-achieve-at ?obj - locatable ?loc - location)
 )
 (:durative-action load-truck
  :parameters ( ?obj_1 - obj ?truck - truck ?loc - location)
  :duration (= ?duration 2)
  :condition (and 
                 (over all (at_ ?truck ?loc))
                 (at start (at_ ?obj_1 ?loc))
                 (at start (f____can-achieve-at ?obj_1 ?loc))
             )
  :effect (and
              (at start (not (at_ ?obj_1 ?loc)))
              (at end (in ?obj_1 ?truck))
          )
 )
 (:durative-action unload-truck
  :parameters ( ?obj_1 - obj ?truck - truck ?loc - location)
  :duration (= ?duration 2)
  :condition (and 
                 (over all (at_ ?truck ?loc))
                 (over all (f____can-achieve-at ?obj_1 ?loc))
                 (at start (in ?obj_1 ?truck))
             )
  :effect (and
              (at start (not (in ?obj_1 ?truck)))
              (at end (at_ ?obj_1 ?loc))
          )
 )
 (:durative-action board-truck
  :parameters ( ?driver - driver ?truck - truck ?loc - location)
  :duration (= ?duration 1)
  :condition (and 
                 (over all (at_ ?truck ?loc))
                 (at start (at_ ?driver ?loc))
                 (at start (empty ?truck))
                 (at start (f____can-achieve-at ?driver ?loc))
             )
  :effect (and
              (at start (not (at_ ?driver ?loc)))
              (at start (not (empty ?truck)))
              (at end (driving ?driver ?truck))
          )
 )
 (:durative-action disembark-truck
  :parameters ( ?driver - driver ?truck - truck ?loc - location)
  :duration (= ?duration 1)
  :condition (and 
                 (over all (at_ ?truck ?loc))
                 (over all (f____can-achieve-at ?driver ?loc))
                 (at start (driving ?driver ?truck))
             )
  :effect (and
              (at start (not (driving ?driver ?truck)))
              (at end (at_ ?driver ?loc))
              (at end (empty ?truck))
          )
 )
 (:durative-action drive-truck
  :parameters ( ?truck - truck ?loc-from - location ?loc-to - location ?driver - driver)
  :duration (= ?duration 10)
  :condition (and 
                 (at start (at_ ?truck ?loc-from))
                 (at start (link ?loc-from ?loc-to))
                 (at start (f____can-achieve-at ?truck ?loc-from))
                 (over all (driving ?driver ?truck))
                 (over all (f____can-achieve-at ?truck ?loc-to))
             )
  :effect (and
              (at start (not (at_ ?truck ?loc-from)))
              (at end (at_ ?truck ?loc-to))
          )
 )
 (:durative-action walk
  :parameters ( ?driver - driver ?loc-from - location ?loc-to - location)
  :duration (= ?duration 20)
  :condition (and 
                 (at start (at_ ?driver ?loc-from))
                 (at start (path ?loc-from ?loc-to))
                 (at start (f____can-achieve-at ?driver ?loc-from))
                 (over all (f____can-achieve-at ?driver ?loc-to))
             )
  :effect (and
              (at start (not (at_ ?driver ?loc-from)))
              (at end (at_ ?driver ?loc-to))
          )
 )
)
