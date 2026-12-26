# 全正单臂与分隔层的实色路

三维最近邻 XY 取 $\beta_\chi$ 零场自由态，不识别有序阈值。研究推导，待复核。W 指[非零全格距磁极限](../normalization.md)。

| 编号 | 结论 | 依赖及范围 |
| --- | --- | --- |
| W1 | [逐标签的删路预算](marker.md)。积分任意磁矩的损失，恰等于接场显式腿数的权减去沿整张场表的导数。允许整套局部指数读数 | [实色抽路](../arm/vacuum.md)、Ginibre。有限铁磁图，非负纵场 |
| W2 | [整层内的活端](front.md)。在单臂的高纪录上，仍保留正比例磁化的任一到达步只花分隔层的面积预算。若齐次场在所列单侧区间有一次上界，坏纪录迫使全部活端的磁化都很小，即使整套体窗读数几乎不变 | W1、W、[局部同号界](../amplitude/split.md)。未对活端前缀使用要求图完整的相对界 |
| W3 | [任意弱端到正场的余程](continuation.md)。完整小窗上的归一响应 $J$ 给出归一平均时间的 $C_\rho J^\rho$ 上界和截断平均的 $cJ^2$ 下界。W2 中续路的平均时间对全部仍完整的前方小窗同时很小 | W、[换位](../amplitude/face.md)、[弱腿上矩](../arm/weak.md)、[横向极大值](../antibubble/maximum.md)、[两次计时](../antibubble/remote.md)及[时间衰减](../arm/damping.md)。下界需一、二荷窗下界。W1、W2 只用于整层应用 |
| W4 | [双弱端的一访与高阶](pair.md)。完整小窗内普通桥的任意固定高阶归一时间由自身一访控制，允许端点在窗内或为自由场点，故正场余程可在无窗下界时保留任意阶的相对上界。有二荷窗下界时 W3 的截断均值至少为 $c_\delta J^{1+\delta}$ | W、[双窗合并](../fractal/diagonal.md)、[两枚弱端](../../non-gaussianity/fourarm/pair.md)、[局部矩](../amplitude/external.md)及[首次停下](../pressure/ghost.md)。末项另用 W3 的换腿 |
| W5 | [一端控制的低阶](anchor.md)。一枚任意弱端，另一端为完整近点或有一荷下界的共同场点，则普通桥的一访保留在有固定比例二荷时间的路上，且控制一段低于一次的矩 | W4、[差向开迹](../../large-charge/dipole.md)、[普通桥低阶时间](../pressure/mass.md)及[一根外腿的裂腿](../pressure/holder.md)。共同场点读完整增广桥 |
| W6 | [双弱端的一访分布](root.md)。$h_i=C(2i-x-y)$ 在完整小窗的每个内点不少于其平均的固定倍，且相对大小为 $t$ 的任意子集最多承载 $C_\zeta t^\zeta$ 比例，可取任意 $0<\zeta<1-2D_2/3$ | W4、[共同标记转向](../../large-charge/jointgate.md)、[分离项的未用坐标](../../non-gaussianity/fourarm/sparse.md)及[严格二荷指数](../endpoint/coincidence.md)。只用 W |
| W7 | [双弱端的相对低阶时间](low.md)。去掉 W5 中另一端的条件，仍有 $\int Z^p\lesssim_p\int Z$ 对全部 $p>1-\kappa$ 成立，$\kappa>0$。有固定比例二荷时间的路之质量与归一一访总量可比 | W4、W5 中的有限图式及 W6。只用 W。增广图读完整桥 |
| W8 | [双窗合并的反向与横向损失](loss.md)。双窗同号响应与普通桥造成的两点亏损均可反控归一一访。新增固定剂量场时，横向核的下降、同号磁矩及归一一访可比 | W4、W6、W7、[正场实路](../arm/vacuum.md)。两座体窗可分开，新增剂量有固定上界 |

尚需排除这些磁化很小的活端。齐次正场估计见[重复配对的条件方差](../antibubble/scale.md)与[正场频率比较](../conductance/frequency.md)。
