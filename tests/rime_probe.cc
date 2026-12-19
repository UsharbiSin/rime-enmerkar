// 𒁀𒀀𒊒𒌝.
#include <rime_api.h>
#include <iostream>
#include <string>

int main(int argc, char** argv) {
  if (argc != 4) return 2;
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
  const std::string keys(argv[3]);
  bool accepted = keys.size() == 1
                      ? api->process_key(session, keys.front(), 0)
                      : api->simulate_key_sequence(session, keys.c_str());
  if (!accepted)
    std::cout << "PASSTHROUGH\t" << keys << '\n';
  RIME_STRUCT(RimeCommit, commit);
  if (api->get_commit(session, &commit)) {
    std::cout << "COMMIT\t" << commit.text << '\n';
    api->free_commit(&commit);
  }
  RIME_STRUCT(RimeContext, context);
  if (api->get_context(session, &context)) {
    if (context.composition.preedit)
      std::cout << "PREEDIT\t" << context.composition.preedit << '\n';
    api->free_context(&context);
  }
  RimeCandidateListIterator it = {};
  if (api->candidate_list_begin(session, &it)) {
    while (api->candidate_list_next(&it)) {
      std::cout << "CANDIDATE\t" << it.candidate.text << '\n';
      std::cout << "COMMENT\t"
                << (it.candidate.comment ? it.candidate.comment : "") << '\n';
    }
    api->candidate_list_end(&it);
  }
  api->destroy_session(session);
  api->finalize();
  return 0;
}
