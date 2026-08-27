{
 description = "Lab Harness — AI Voice-Control Drone (STM32 FC + Pi 5/RK3588)";

 inputs = {
 nixpkgs.url = "github:NixOS/nixpkgs/nixos-unstable";
 };

 outputs = { self, nixpkgs }:
 let
 pkgs = import nixpkgs { system = "x86_64-linux"; };
 in {
 devShells.x86_64-linux.default = pkgs.mkShell {
 buildInputs = with pkgs; [
 python311
 python311Packages.pyyaml
 python311Packages.pyserial
 python311Packages.pydantic
 python311Packages.paramiko
 python311Packages.requests
 python311Packages.websockets
 python311Packages.pytest
 python311Packages.pytest-asyncio
 cargo
 rustc
 rustfmt
 clippy
 probe-rs
 openocd
 git
 ];
 };
 };
}
