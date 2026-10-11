// 𒁀𒀀𒊒𒌝.
#include <rime_api.h>
#include <iostream>
#include <string>

int main(int argc, char** argv) {
  if (argc != 5) return 2;
  RimeApi* api = rime_get_api();
  RIME_STRUCT(RimeTraits, traits);
  traits.user_data_dir = argv[1];
  traits.shared_data_dir = argv[2];
  traits.app_name = "rime.enmerkar_test";
  traits.min_log_level = 2;
  api->setup(&traits);
  api->initialize(&traits);
  RimeSessionId session = api->create_session();
  if (!session || !api->select_schema(session, "enmerkar")) {
    api->finalize();
    return 3;
  }
  api->set_option(session, "ascii_mode", False);
  bool found = false;
  bool accepted = api->simulate_key_sequence(session, argv[3]);
  RIME_STRUCT(RimeCommit, commit);
  if (api->get_commit(session, &commit)) {
    std::cout << "COMMIT\t" << commit.text << '\n';
    found = std::string(commit.text) == argv[4];
    api->free_commit(&commit);
  }
  RimeCandidateListIterator it = {};
  if (api->candidate_list_begin(session, &it)) {
    int count = 0;
    while (api->candidate_list_next(&it) && count++ < 2000) {
      if (std::string(it.candidate.text) == argv[4]) found = true;
      if (count <= 10)
        std::cout << "CANDIDATE\t" << it.candidate.text << '\n';
    }
    api->candidate_list_end(&it);
  }
  api->destroy_session(session);
  api->finalize();
  return accepted && found ? 0 : 1;
}
