# Permissions: narrative

This file is the story of the permissions chapter. `README.adoc` in this directory carries the detail and the references; this file says what the chapter argues and in what order.

**Not approved.** Rudolph Pienaar asked on 2027-01-01 for "a first stab in paper style with the perspective how this is both posix inspired and where it differs and why/how". This storyboard was drafted by an agent from that sentence and from the ChRIS backend source, without the interview the writing guide asks for. The chapter beside it was drafted in the same pass. Both wait for his reading.

## Spine

ChRIS looks like a POSIX file system to the person using it: users, groups, an owner for every object, a home folder, a superuser, and read and write grants. It is not one underneath. It keeps the vocabulary and changes the mechanism, because its objects live in an object store and are reached through a web API, and because its programs are jobs, which the storage does not know as users. Each departure follows from one of those two facts. A person who administers a ChRIS with POSIX habits will be right about the words and wrong about several consequences.

## Reader

Two readers. The first administers a ChRIS, or is about to, and knows Unix; they want to know what a user, a group and a grant can do, and which of their habits to drop. The second designs the HARBOR components that rest on this model (identity, security, data, federation) and needs to know what the model can and cannot express before asking it to carry a policy.

## Words

Object: a folder, a file or a link file in ChRIS's storage tree. Owner: the one user an object belongs to. Grant: a row that gives one user or one group read or write on one object. Public: a flag on an object that lets anyone read it, signed in or not. The superuser: the account named `chris`. Staff: an account with Django's `is_staff` flag. Feed: a tree of analysis runs with its output folder. Plugin instance: one run of one application.

## Arc

### Introduction

1. Why the chapter exists. Every other chapter that says "a signed-in member of a group" or "the site's policy" leans on this model, and no document sets it out. Source: the identity chapter; decisions 0007, 0016.
2. What POSIX does, in one paragraph: three classes, three bits, search permission on every directory of a path, a process with a user id, a privileged user. Source: POSIX.1-2017 Base Definitions 4.5 and 4.13.
3. What ChRIS is: a web API over a database and an object store, built on Django. Source: CUBE source at a commit.
4. Contribution: the model stated in one place, each rule with its file, set against POSIX rule by rule, with the consequences for an administrator.

### Methods: what is kept

5. Accounts. A name of 4 to 32 characters with no slash or comma; the name is the home folder; it cannot be changed. Created by anyone unless the site turns that off; no deletion through the API. Source: users/serializers.py, users/views.py.
6. The tree. `home/<user>` with `uploads` and `feeds`; `SHARED`, `PUBLIC`, `PIPELINES`, `SERVICES` owned by `chris`. Source: core/apps.py, users/models.py.
7. Owner, groups, links. Every object has one owner. Groups are Django groups. A link file points at a path, as a symbolic link does.
8. The case the chapter follows: one user shares a folder of results with a second user, who adds a file to it. Figure planned.

### Methods: what is changed, and why

9. No search bit. Access is decided on the object alone, never on the folders above it. Why: an object is addressed by its whole path in one request; nothing walks the path. Source: core/models.py `user_can_access_obj`.
10. Grants are a list, not three classes. Any number of users and groups, each with `r` or `w`; `w` includes `r`. Closer to an access control list than to mode bits.
11. Inheritance is a copy, made once. A grant on a folder is written to every object under it at that moment; a new object copies the grants of the nearest folder above it when it is made. A check is then one lookup. Cost: the tree stores what POSIX computes. A move copies nothing and drops nothing. Source: core/models.py `_move_rows`.
12. The folder's owner keeps write on what others put in it. POSIX gives the file to its creator.
13. "Other" is two things: `public`, which includes people not signed in, and the group `all_users`, which is everyone signed in.
14. Two administrators, not one. `chris`, tested by name, may do anything to anything. Staff may manage groups and register applications and compute resources, and gain nothing over other people's files.
15. Programs are not processes with a user id. A run's input paths are checked against the person who asks when the run is created, and again where link files are followed. The container then has no identity at the level of files, and is handed its owner's API token, so through the API it can do whatever its owner can. Source: plugininstances/serializers.py `validate_paths`; services/assembly.py; services/pluginjobs.py; issue 742.

### Methods: objects that are not files

16. Feeds: shared or not, with no read-only grade; a share is write on the feed's folder, and the folder's own grants do not share the feed. A run's output joins the share only when the run is cleaned up. Pipelines: readable by all unless locked. PACS files: read by the group `pacs_users`, written only by `chris`. Every new account joins `pacs_users`.
17. Identity from a directory. With LDAP on, accounts are made at first sign-in, staff comes from a directory group, and group membership follows the directory except for `all_users`.

### Results

18. Nothing has been run. What the chapter reports is a reading of the source at one commit. Planned: the shared-folder case played on a running ChRIS, each row of the comparison table turned into a request and its answer.

### Discussion

19. What an administrator should expect that POSIX would not: hiding a folder does not hide what is in it; a revoked folder grant removes only matching grants below; a share of a feed is a share with write.
20. What the model cannot say today, and HARBOR will ask of it: a grant that expires, a grant per site of origin, a denial, a record of who granted what.
21. Open: why each departure was made. The CUBE session found almost no reason recorded in the history; the reasons the chapter gives are inferences and are marked so.

### Conclusion

22. POSIX in its nouns, an access control list in its mechanism, and at run time a borrowed token in place of a user id. Read it as the second.

## Outside

Who a person is across sites: identity chapter, decision 0003. What protects data at rest and in transit: security chapter. How an operator makes accounts at a HARBOR site: decisions 0007 and 0022, deployment chapter. The mise stack's shell, which presents this model as Unix commands: the mise repository.

## Voice and length

Plain, for a Unix administrator. Present tense for what the source does. About five pages; the comparison table is the centre.

## Sources

- CUBE source, `HARBOR-Medical-AI/ChRIS_ultron_backEnd` at `d4978b1`. Cited by file. Not in bibliography.
- POSIX.1-2017 Base Definitions, sections 4.5 and 4.13. Opened and read. Not in bibliography.
- Django REST framework, permissions guide (`IsAdminUser`). Opened and read. Not in bibliography.
- django-auth-ldap reference (`AUTH_LDAP_MIRROR_GROUPS_EXCEPT`). Opened and read. Not in bibliography.
- To add, not yet opened: Ritchie and Thompson 1974 on the UNIX protection scheme; Saltzer and Schroeder 1975; the POSIX.1e draft on access control lists; NFSv4 ACL inheritance.
