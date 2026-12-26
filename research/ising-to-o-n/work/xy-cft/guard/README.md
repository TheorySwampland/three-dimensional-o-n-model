# 真角保护切分

取三维最近邻铁磁 XY 在 $\beta_\chi$ 的零场自由态。各项均为研究推导，待复核。不假定全格距极限 W。

| 编号 | 推导与依赖 | 结论 |
|---|---|---|
| G1 | [上半壳振幅](amplitude.md)，用[上半图分支](../../ising-ii/screen.md)和对数 Fourier 截断 | 余面两端的平均纯态熵不超过常数乘 $1+I(X:Y\mid M)+I(XY:T\mid M)$。$T$ 只读上半图 |
| G2 | [矩形与圆盘](square.md)，用 G1、[X411](../twoleg/ramp.md) 和[两圈测量](../entropy/collar.md) | 预读任意一张平面真角子表后，两侧未测块的平均量子互信息至多 $C(1+R/w)$。位置任意，读数按实际律平均 |
| G3 | [有限尖端](cone.md)，用 G1、G2 的经典分离 | 到远端距离至少为 $c$ 倍的最近尖端距离加最小间隙时，费用至多 $C_{c,k}[1+\log(L/d)]$ |
| G4 | [固定方向的完整条带](strip.md)，用 G2–3、[Ising II 四项切分](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Entropy/Partition/Sum.lean#L59)、[条带率有限](../modular/mean.md) | $i_\nu(w)\le C/w$，$\lvert R i_\nu(zR)-D^{-2}J_\nu(DR,D^2R,zR)\rvert\le C_z/D$。在[物理空间](../armmotion/physical.md)识别轴向率，仍未等同于磁空间的率 |
| G5 | [方环闭口](ring.md)，用 G2、[开缝恒等式](../entropy/slit.md) | $N(a)\le C(1+a/s)+4G(a/16,2s)$。若用[直边薄口](../armmotion/window.md)的费用 $L$，则 $N(a)\lesssim\sqrt{1+L(\log(a/16))}$。G4 不依赖这项 |
