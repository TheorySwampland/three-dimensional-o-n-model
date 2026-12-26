# 固定点异态要求每一号的无穷路可靠度趋一

**研究推导，待复核。** 三维最近邻，$N=2,3$，$m_*(\beta)=0$，$\eta$ 为任意与 $\pi$ 互奇的 Gibbs 态。固定单位轴 $e$，记 $X_i=e\cdot s_i$，$\sigma=\pm1$。沿此轴取[实际符号图](subspace.md)。给定全体自旋后，符号 $\sigma$ 的各边独立，开边率为
$$
         1-\exp(-w_{ij}),\qquad
         w_{ij}=2\beta(\sigma X_i)_+(\sigma X_j)_+ .
$$
两种符号用的正权边不相交。取 $\kappa>0$ 为 [XY 的同向磁化幂](../interface/stiffness.md#结论)或[三分量的单轴外图幂](rate.md)。不要求存在正密度的异常集。

## 给定自旋后的失败率

在 $Q_R$ 外的诱导图中，记 $A_R^\sigma$ 为从其外邻集 $S_R$ 没有符号 $\sigma$ 无穷开路的事件。令 $p_R^\sigma(s)$ 为给定全体自旋后的失败概率。则
$$
  \boxed{\qquad
        \liminf_{R\to\infty}
                    \frac{-\log p_R^\sigma(s)}{\log R}\ge\kappa
                        \qquad\eta\text{ 几乎处处}.
  \qquad}                                                         \tag{1}
$$

固定格点 $o$。给定[外部记录](contact.md#只给定外部记录)。在 $A_R^\sigma$ 上，把 $-\sigma$ 作为正向，内部为单轴可用图，此时 $o$ 加权入无穷簇概率等于沿该正向的磁化。对 $R\ge2|o|_\infty+2$，以 $o$ 为中心取半径 $\lfloor R/2\rfloor$ 的内盒。保留外部符号图及其余垂直投影后仍是同类。因此
$$
   \widehat\eta_e\big[|X_o|\mathbf1_{\{o\leftrightarrow\infty
                        \text{ 且符号为 }-\sigma\}}
                                      \mathbf1_{A_R^\sigma}\big]
                                           \le C R^{-\kappa}.
$$
给定自旋后，两个指示用不相交的独立开边，故左端等于 $\eta(a_o^{-\sigma}(s)p_R^\sigma(s))$，其中 $a_o^{-\sigma}$ 为第一项的加权条件概率。对 $R=2^l$ 将上式乘 $R^\kappa/l^2$ 后求和，几乎处处所得级数有限。由 [Goel 定理 9.1 的 XY 结论](https://doi.org/10.5281/zenodo.25484460)和[三分量单轴识别](hemisphere.md)，实际图正负无穷簇几乎必然共存。因此 $\eta$ 几乎每份自旋上，总有某个 $o$ 的 $a_o^{-\sigma}>0$。先对所有固定 $o$ 取可数交，再对这样的 $o$ 应用上述级数。无穷开路在离开更大盒的最后一次仍要经过相应外邻，故 $p_R^\sigma$ 不增，得到 (1)。

## 可以事后选择的割

在 $Q_R^c$ 内，任一有限边割 $F$ 若能截断 $S_R$ 到无穷远的全部路，则
$$
                           \sum_{a\in F}w_a\ge-\log p_R^\sigma(s).
$$
条件于自旋后让该割全关即可，所以这里的割可看过全部自旋再选。亦可只截断正权路。由 (1)，两种号的正权支撑各有至少 $c\log R$ 条两两顶点不交的无穷路。最大流最小割先在有限盒外壁使用，以每点度数至多六从边割转到点割，再以局部有限性取相容前缀。

在任意小的增开图上也能允许看过**全部增开结果**再选割。取 $R=2^l$，给定自旋，将各边的强度改成 $(1+\delta_l)w_{ij}$，其中 $0<\delta_l\le1$ 是任一事前指定的序列。仍逐边独立，记增开图为 $\omega_l$。不同 $l$ 可任意耦合。则几乎必然对所有充分大的 $l$，这一图从 $S_R$ 向无穷远至少有
$$
          \boxed{\qquad
              \frac{c\log R}{1+\log(1/\delta_l)}
                 \quad\text{条顶点不交的无穷开路}.
          \qquad}                                                  \tag{2}
$$
特别地，固定任一增量都得到对数阶，取 $\delta_l=1/l$ 仍有 $c\log R/\log\log R$。后者使用一列随起点尺度增量趋零的图。

事实上，从增开图独立删边可得到原图，一条已开的正权边在此步关闭的概率为
$$
     \frac{e^{-w}(1-e^{-\delta_l w})}{1-e^{-(1+\delta_l)w}}
                                       \ge c_\beta\delta_l .
$$
将原图失败率再条件到 $s,\omega_l$，得到 $p'_l$。在上节的 $a_o^{-\sigma}$ 加权级数中可以把 $p_R^\sigma$ 换成 $p'_l$，因条件于自旋后平均不变。因此 $-\log p'_l\ge(\kappa-o(1))\log R$。所选割上已开边全部再关的条件概率至少为 $(c_\beta\delta_l)^{|F\cap\omega_l|}$，从而得 (2)。

## 一批截口上的实际开边

不增开时可对给定自旋后选定的一批割直接计数。固定 $b<\infty$，对每一份 $s$ 和 $R=2^l$ 可测地选择至多 $R^b$ 个两两不共边的有限割 $F$，各自都截断 $S_R$ 到无穷远的正权路。则对联合样本几乎必然，所有充分大的 $l$ 上，这批割中的每一个都有至少 $c_{b,\beta,\kappa}\log R$ 条**实际开边**。

写 $W_F=\sum_{a\in F}w_a$。各割全关的事件独立，其并包含在 $A_R^\sigma$ 内。故
$$
             \sum_F e^{-W_F}\le-\log(1-p_R^\sigma(s)).
$$
给定 $s$ 后，对 $N_F$ 为该割实际开边数和任意 $t>0$ 有
$$
    \mathbb E(e^{-t N_F}\mid s)
       =e^{-W_F}\prod_{a\in F}(1+e^{-t}(e^{w_a}-1))
                \le e^{-(1-\epsilon)W_F},\qquad
                     \epsilon=C_\beta e^{-t}.
$$
取 $t$ 足够大，以 Hölder 对所有割求和，有
$$
     \Pr(\exists F:N_F\le c\log R\mid s)
       \le R^{tc+b\epsilon}
                       [-\log(1-p_R^\sigma(s))]^{1-\epsilon}.
$$
先使 $b\epsilon<\kappa/8$、$\epsilon<1/4$，再使 $tc<\kappa/8$，由 (1) 右端在二进尺度上可和。故断言成立。特别可取 $R$ 至 $2R$ 间所有立方壳的穿边，或由自旋事后选出的互不共边的曲面。

以上将[给定异常样本后的连通可靠度](../interface/turn.md#固定轴)推广到了仅有异态假设的情形。仍没有把 (2) 的对数下界传给实际开边图中**看过全部开闭后**再找的最小割。以最外割控制候选数时要验证割内侧通到起点的可达性，不能把这一检验放在只给定外侧数据的同向化比较里。
