def roofline(operations, traffic_bytes, peak_ops, bandwidth):
    if min(operations,traffic_bytes)<0 or min(peak_ops,bandwidth)<=0:
        raise ValueError("invalid workload or hardware")
    compute=operations/peak_ops
    memory=traffic_bytes/bandwidth
    return {"seconds":max(compute,memory),"compute_seconds":compute,"memory_seconds":memory}
