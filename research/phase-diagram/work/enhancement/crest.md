# 共形记录的活动中性词必落在首标量

研究推导，待复核。取[真球实现及三以下低带](hull.md)的共形磁聚点，实分量二点为 $|x-y|^{-2\Delta}$，$Z=(\Phi^1+\mathrm i\Phi^2)/\sqrt2$。记 $d,c_\varepsilon,\varepsilon$ 为[首内部单态 (1)](../flat/first.md#结论)。本页另依赖[独立真球面的同步正核](duet.md)。把[XY 的记录定号](../scalar/unit.md)移到真球面上，先说明适用于有限带的符号检验。

## 整个有限带的定号

设 $w$ 是径向空间中内部 $O(2)$ 不变、实的、去真空有限带向量。取两份磁场的外积，约定 $\Omega\wedge w=(\mathbf1\otimes w-w\otimes\mathbf1)/\sqrt2$。假定其在无穷远处对[基本同步正读数](../../../ising-to-o-n/work/xy-cft/oddgain/neutral.md#以角度半和差作正核)的配对非负。具体地，基本差取
$$
           W'_q-W_q,\qquad W_q=\Re\prod_i Z^{\sigma_i}(x_i),
                  \quad \sigma_i=\pm1,\quad\sum_i\sigma_i=0 ,
$$
在互离小窗内以非负权积分。可另乘任意固定个[同步因子 (2)](duet.md#有限图结论)的两侧乘积，点组彼此互离，原角写法为使用 $Z^{\sigma_i}(x_i)(Z')^{\sigma_i}(x_i)$ 或 $Z^{\sigma_i}(x_i)(Z')^{-\sigma_i}(x_i)$ 的同步积分。允许所有有界球内的这些读数。则
$$
                              w\in\mathbb R_+\,\varepsilon .         \tag{1}
$$

核对[有限带检验 (1)–(9)](../../../ising-to-o-n/work/xy-cft/oddgain/control.md)在本场下所需的输入。给定 $A$ 为有限带中去真空的内部单态，假设对所有普通磁腿的互离中性表 $W$，
$$
 H(A,\varepsilon;W)=m(W)\langle A;W;\varepsilon\rangle
        -\langle A;W;\Omega\rangle\langle\Omega;W;\varepsilon\rangle
                              =0,\qquad m(W)=E W .                 \tag{2}
$$
分离配对可用[真球有限矩](hull.md#结论)并在各处用比间隙小的球代表。由内部反射，单个 $W$ 也可读作带号复词。加入一对正负普通腿 $\rho^{2\Delta}Z(z+\rho n)\bar Z(z)$，同时对新增的一对作正负交换平均。取相对位置的自旋二及 $\rho^3$ 项。非真空的反号偶层均高于一；非标量层最低为二。因此两因子同时出非真空时，在此能带只能各出标量，不能给自旋二。单因子的标量二级后裔也高于三。自旋一能量二的初级若为内部反射奇，在两种正负标号的平均中相消；若为反射偶，作为内部单态，它同两枚同色磁腿的系数为零，由交换对称及自旋一的奇性，故其平移后裔也无贡献。于是只剩[真应力的唯一初级 (1)](../flat/normal.md#结论)，系数非零。特别这里不需要预先分类所有能量二的流。

由此，[首标量的平移检验](../../../ising-to-o-n/work/xy-cft/oddgain/control.md#取真应力再绕一个端点读通量)逐项适用。单应力 Ward 给出 $H(A,P_i\varepsilon;W)=0$，其中 $P_i$ 是平移升算子，迭代得
$$
                            H(A,\varepsilon(y);W)=0
$$
于所有互离位置。对 $W$ 中一枚位置 $x$，取 $y=x+\rho n$，乘 $\rho^d$ 并取一次球谐。由[最低磁层 (1)](../flat/radial.md#结论)，荷一中到 $\Delta+1<2$ 为止的自旋一只有 $P_i Z$。单态向量与磁腿融合的该项系数为 $c_\varepsilon d/(2\Delta)$，见[首标量融合 (6)](../../../ising-to-o-n/work/xy-cft/oddgain/control.md#首标量可以在任一磁腿旁测试)或直接比较三点函数。因此
$$
             m(W)\nabla_x\langle A;W;\Omega\rangle
                     -\langle A;W;\Omega\rangle\nabla_xm(W)=0 .
$$
不要求所有高荷的逐点正性。每份普通腿中性表的 $m(W)$ 在某一开集非零，取若干异号近对即可，点对归一后首项均为真空。故这两函数的商在一个开集为常数，交叉相乘后由分离解析性延至全互离域。共同缩小各点，$A$ 与真空正交使常数为零。中性表的张成性给 $A=0$。


现固定含 $\varepsilon,w$ 的内部单态实有限带 $E\perp\Omega$。按[正核的相对邻域 (8)–(9)](../../../ising-to-o-n/work/xy-cft/oddgain/control.md#同步正核含有首标量的整个相对邻域)取一对正负磁窗作基本差，在 $r\downarrow0$ 时先用磁单位再乘 $c r^{-d}$，$c>0$ 选成恰好准备 $\Omega\wedge\varepsilon$。强收敛由首层单重及正三点给出。在固定外环再乘 $\dim E$ 个各用一个实参数 $t_j$ 的同步因子，两列参数相同。所得读数投到 $\Omega\wedge E$ 是固定次数的向量多项式，所有系数都有极限，因为在中间切球外的同步因子及有限带端都可作二阶测试。极限在 $t=0$ 的值为 $\Omega\wedge\varepsilon$，第 $j$ 列导数与 $\Omega\wedge A$ 的配对为
$$
                      2\int k_j H(A,\varepsilon;W_j) .
$$
由 (2) 后的结论，选互离小窗及实权 $k_j$ 就能使导数可逆。先在开环内选点，线性独立不受充分小的扰动影响，然后积分。故充分小的**固定** $r$ 时，全部正读数的投影已含 $\varepsilon$ 在 $E$ 中的一个相对邻域。若 $w$ 有高于 $d$ 的分量，最高能量分量就能在该邻域上取异号。把读数扩到很大球，在无穷远取配对时最高层主导，矛盾。首层的符号由中心读数确定，证得 (1)。

## 原格记录

下面取[真实整球记录 (3)–(4)](../relay/strong.md#保留整球记录)和[有限矩传递 (1)–(3)](../relay/power.md)的好参数。$P_x$ 仍指活动复自旋，$\Pi_l$ 是给定欧氏开球 $B_l$ 外全部真实自旋的条件期望。取支于 $Q_s$ 的[活动中性正词](duet.md#有限图结论)减全格期望为 $U$，词数和权可变，要求 $\|U\|_\infty\lesssim s^A$ 及所引整球记录的起始矩。置
$$
                 D(l)=\|\Pi_l U\|_2,\qquad V=U/D(R) .
$$
设 $R/s\to\infty$，在某个 $0<\rho<3$ 有
$$
    \max\Big\{s^\rho,\ \sup_{s\le l\le R}l^\rho D(l)\Big\}
                               \le C R^\rho D(R).
$$
所用整球结论是 $\Pi_{a R}V$ 对每个固定 $a>0$ 在真实磁耦合上强二阶预紧，任一联合极限 $v_a$ 属于球面共同记录，在更大球外投影到对应的 $v_b$。用到分离点核时还用每个固定 $p$，$\Pi_{a R}V$ 的 $p$ 阶范数有界，以及普通磁腿 $P_x$ 在半径 $aR$ 的局部预测及其一阶位置差分有 $C_{a,p}\sqrt{g_R}$ 及 $C_{a,p}\sqrt{g_R}/R$ 上盖。这里的差分将两个腿投到同一个当地球外。磁腿的各阶版本直接用有限矩传递，取 $s=1,b(l)=\sqrt{g_l}$，整面反射范数为 $\sqrt{g_{2l}}$，起始矩由有界性给出。

沿一条共形磁聚点列，以 $g_R=E P_0\bar P_{R e}$ 为定标的平方，则
$$
 \boxed{\begin{aligned}
             d&\le\rho,\qquad
                \frac{D(aR)}{D(R)}\ \longrightarrow\ a^{-d},\\
     \frac{E[U\,\Re(P_x\bar P_y)]}{D(R)g_R}
             &\ \longrightarrow\
          c_\varepsilon\,\frac{|u-v|^{d-2\Delta}}{|u|^d|v|^d}
            \qquad(x/R\to u,\ y/R\to v).
 \end{aligned}}                                                     \tag{3}
$$
末式要求 $0,u,v$ 互离。并且 $v_a$ 按半径拉回单位球就是 $a^{-d}\varepsilon$。

实际证明中先用所有正有理半径。给 $v_a$ 按各自半径拉回的向量 $w_a$，由[真球等距](hull.md#结论)
$$
             w_b=(a/b)^{\mathsf D}w_a\qquad(0<a<b).
$$
又有 $\|w_1\|=1,\ \|w_a\|\le C a^{-\rho}$ 对 $a\le1$ 成立。故 $w_1$ 属于能量至多 $\rho$ 的有限带，$w_a=a^{-\mathsf D}w_1$。内部不变性及去真空均保留。

把 $V'-V$ 与任意离原点正距的基本差及同步因子一起测试。[两份独立真副本 (1)](duet.md#有限图结论)取两个差，给非负配对。先用足够小球外的 $\Pi_{aR}V$ 换去 $V$，由[真实磁场同步插入](duet.md#极限磁场的同步插入)及球外预测强收敛取得极限。球反演把磁腿换成同号的磁腿乘正数，逆变换的体积因子亦正。可先限实光滑小窗的有限乘积，所有权按各自的位置变量推前，尤其同步变量只取一次体积。因为 $a$ 可任意小且 $w_a=a^{-\mathsf D}w_1$，就得到无穷远的 $\Omega\wedge w_1$ 对任意有界球内正读数的非负配对。避开极点即可完成上述近邻构造和伸缩。由 (1)，$w_1=\varepsilon$。

范数对一般半径用单调夹逼。对分离的固定磁窗，强二阶极限已定值。把三处各自换成小比例互离球外的预测，由最近邻条件独立不改期望，逐处用上述矩及差分和 Hölder 得归一核的等度连续。于是窗可缩到点，首标量三点律给 (3) 末行。这个过程同样适用于任意固定数的分离磁腿。
