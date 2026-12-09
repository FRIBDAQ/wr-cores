fetchto = "../../ip_cores"

files = [ "gen_x_mhz.vhd", "sync_clk_generator.vhd", "cts_top.vhd",
          "mpsoc.bd", "mpsoc_map.vhd",
          "cts_spi_master.vhd",
        ]

modules = {
    "local" : [
        "../../",
    ],
    "git" : [
        "https://ohwr.org/project/general-cores.git",
        "https://ohwr.org/project/urv-core.git",
    ],
}
