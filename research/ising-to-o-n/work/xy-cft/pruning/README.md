# 真实纵场下的预删与换端

三维最近邻自由 XY 在 $\beta_\chi$ 的原格推导，均待复核。W 是[全格距磁极限](../normalization.md)，H 是[标准柱曲率界](../../os/vector/twist.md)。$M_1$ 与[单根硬端](../screening/single.md)同域，$\Lambda_L$ 为[普通桥命中常数](../wire/hard.md)。

* P1 [同场预删 (1)–(2)](field.md#在真实场中预删)把纵场腿间的路与真空圈一同按时间删除。有限图换序保留删除事件，H 给局部保护。依赖[先读场路](../pole/unmarked.md)、[条件圈](../winding/soup.md)、[场路保护](../wire/field.md)及[远圈保护](../fractal/protect.md)。
* P2 [局部命中改为单个一荷硬端 (3)](field.md#一荷硬端的费用)控制 $x$ 到实际场的路，右侧仍取同场横向核，允许远处另加任意非负时间剂量。依赖 P1、[两端角转动](../../lee/phase/angle.md)、[全对齐比较](../../ising-ii/annulus/twist.md)。不带时间剂量时只用场路保护与角比较。
* P3 [两臂换端 (1)](transfer.md)给 $\Lambda_{\le R}\lesssim_{\epsilon,\theta}M_{\le\theta R}^{2+\epsilon}$，依赖 P2、[两路共同访问](../kelvin/field-cut.md)、[保留真实配偶](../tilt/mixed.md)、[双窗及一访](../wire/pair.md)与[已有的对数幂上界](../fractal/series.md)。与[横色 FK 路线](../screening/single.md)给出的一致有界等价互补。
* P4 [一端完整的普通桥 (1)–(2)](window.md)只要求在与端窗隔开的厚带上，以真实总质量为单位，极限时间无零原子。这与固定剂量正场检验 U 等价。依赖 P2、P3、[带场一访](../wire/field.md)、[窗内单点](../arm/point.md)、[远处预删](../fractal/protect.md)、[固定剂量等价](../screening/layer.md)和[反向相对下尾](../screening/time.md)。

P2 至 P4 取 W、H。尚未从二者推出 P4 的无零原子。已有[单端正锥下尾](../arm/weakcone.md)在端窗与时间带间留隙时仍有固定误差。

* P5 [稀疏余图的正曲率 (1)–(2)](residual.md)。W、H 下，若 U 失效，则可用至多 $N^\sigma$ 条同号普通腿接入纵场，使一座固定比例的硬盒对该场仍有正曲率，周围体窗磁化却低于 $C a_s N^{-A}$。$\sigma>0$ 可任意小，$A$ 可任意大，几何比例随后固定。余图污染的 $s/N$ 盒数有严格低于二的幂界。反向在 U 下排除所有同类确定余图。依赖[同场插入](../marked/aperture.md)、[硬接线阶乘界](../smoothing/ladder.md)、[一枚活动腿](../report/gate.md)、[单路覆盖数](../aperture/factorial.md)及[逐窗加场](../screening/layer.md)。
* P6 [两个场同时低磁化 (1)、(8)](bilateral.md)在 P5 的余图给目标加有限场，再以原场为起点用同号插入。允许任意大的预定负幂控制整个分离环上的联合磁化，仍保留两场相对角曲率的正下界。由此还控制插入普通剂量前后整个角配分的 Fourier 系数之差。依赖 P5、[同号配对](../marked/aperture.md)、[相位比较](../../lee/phase/rayleigh.md)与[混合压强](../../lee/phase/angle.md)。
* P7 [稀疏诱导环 (1)](dilute.md)从 P6 在两幽灵点的增广图用[最佳分区](../kelvin/bond.md)与[完整邻域二点](../arm/transfer.md)，推出若 U 失效，必有体积分数趋零而接线曲率有正下界的原格诱导环。用更短的环收口，保留一张确定图的所有小平移。尚未排除这种稀疏图。

* P8 [断开事件的分数打包 (1)–(5)](packing.md)用逐边相对熵证明 Ising 的 $-\log(1-T)$ 可以按边打包，其中 $T$ 为两端符号关联。对 XY 的两色条件符号也成立，P7 的反例必须在两套振幅上给出很不相同的传递。依赖[随机簇单调性](../../os/vector/bridge.md)、[振幅条件律](../../embedding/gram.md)、[相对角零点](../../lee/phase/angle.md)。尚无需要的振幅转移。
* P9 [同时缩片的自由二点 (1)–(2)](row.md)仅用[绝对时间切口](../pressure/ghost.md)和 Ginibre，给任意图上两两单独缩片到同时缩片的行和上界。

* P10 [任意补图净流的条件特征函数 (1)–(5)](current.md)用[全对齐](../../ising-ii/annulus/twist.md)与 P7。若 U 失效，能在同一稀疏环中放任意多份小平移图，使实际端荷与任一份图外的全部净流在总变差下分别趋于独立。尚不能合并各份的条件资料。
* P11 [相位半圈与后验余弦 (1)–(4)](parity.md)把[整流格分数打包](../screening/theta.md)所缺的 Fisher 下界减为一枚奇偶测试。若一份离散高斯先验中两种余弦的后验条件均值有非负协方差，所需比较即成立，尚缺一般证明。

* P12 [原图的条件磁矩 (2)–(5)](posterior.md)将两份角的高斯边观测改成单张 XY 的同图观测。若两个余弦的后验条件均值有非负协方差，则全图的一荷投影不低于子图真实二点的平方。已得森林情形，还缺有圈图。
* P13 [高斯边读数的半径 (1)–(4)](radius.md)在 P12 的单角实验只读半径，精确得到普通铁磁细分图。半径满足 FKG，添边给同一套旧半径随机序。剩余的固定半径项只涉及细分图每条边的一枚半边角差。
* P14 [同一真实图的后验正弦 (1)–(5)](sine.md)把[双角观测的条件正交分解](../comparison/phase.md)用于 P12 的单角实验，得到不需 H 的分数打包。若 U 失效，P7 的稀疏图自身在全观测下有正的正弦预测，但同一位置放进完整环测量时预测须趋零。

* P15 [条件反射与共同转动 (1)–(4)](reflection.md)从 P14 控制子图观测中两份端角差的全部非零总荷。U 若失效，完整环在某些仍能独自传递正曲率的稀疏图上作边观测，对同时移动两端角差的读数律在总变差下趋近相同。该式包含相反端角，依赖 H、[角零点](../../lee/phase/angle.md)与[相位比较](../../lee/phase/rayleigh.md)。
