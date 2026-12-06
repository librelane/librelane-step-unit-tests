def handle(step):
    unannotated = step.state_out.metrics["timing__unannotated_net_filtered__count"]
    assert unannotated == 0, f"Found {unannotated} unannotated nets in circuit with module-path SPEFs"
