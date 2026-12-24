# 全轴去均值报告下未接场路径的极点

**研究推导，待复核。** 固定有限整数 $N\ge3$，取三维最近邻铁磁单位球面模型[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$，假设 W，沿[可积二荷牛顿纪录](../plateau/selector.md) $R$。先在充分大的有限偶周期图上作试验，再先送热力学极限。取进一步子列
$$
       c_R=\frac{b_R}{\sqrt2\,g_R}\to c,\qquad
               0\le c\le\frac{N}{N+2}<1 .
$$
最后的严格间隙由[同点两腿](../symmetric/loss.md#单点的两根普通腿)及[同点荷方向](../symmetric/root.md#结论)给出，也见[负谱 (1)](band.md#三种磁源和一份无场四点矩阵)。这一页的试验在有限图上所有普通耦合均非负。对随机实场后的未接场路径，得到一项发散的必要条件。

## 试验与结论

取光滑非负紧支 $f$，$\int f=1$，写
$$
       n=R^3,\quad v_i=f(i/R),\quad a_R=n^{-1}\sum_i v_i,\quad
       F_i=\frac{v_i}{n\sqrt{g_R}\sqrt{a_R}},\quad
       Q=\operatorname{diag}v-\frac{vv^{\mathsf T}}{n a_R}.
$$
$Q$ 半正定且杀死常数，以下只在包含 $v$ 支撑的固定比例盒上使用。每点实向量 $\mathbf S_i=\sqrt2\,s_i$，单实轴写 $X_i$。对所有实轴独立加标准高斯噪声 $\xi$，给出真实高斯报告
$$
             O=\sqrt{t/(n g_R)}\,Q^{1/2}\mathbf S+\xi .
$$
$t>0$ 固定。给定 $O$ 后，仍是单位球面上的铁磁模型。原图额外加
$$
       \sum_i h_i\cdot\mathbf S_i+
                         t\sum_{i<j}F_i F_j\,\mathbf S_i\cdot\mathbf S_j,
          \qquad h=\sqrt{t/(n g_R)}\,Q^{1/2}O .
$$
确实似然的二次项在对角线只给常数。用[实向量场的未接场核](../../continuity/real-wick.md#被标记的一条路)，后验图以所有正边（含新增边）为普通边，标记路不允许接场，按 $X$ 的单位记该核为 $U_O$，即所引页的 $2K^\circ$。则
$$
       0\le\mathbb E\operatorname{Var}(X_F\mid O)
                \le\mathbb E U_O(F,F),\qquad
       \mathbb E\operatorname{Var}(X_F\mid O)
                \le\langle X_F^2\rangle\to V=G(f,f).
$$
第一项用三角不等式及 $F\ge0$，第二项为全方差。尽管条件方差有上界，$U_O$ 的同一磁窗均值必须在有限的 $t$ 发散。

令 $G(x)=1/|x|,\ \mathcal L=G^{-1}=-\Delta/(4\pi)$，以 $f$ 兼表乘法算子。置
$$
               V_t=\langle f,(\mathcal L+c t f)^{-1}f\rangle .
$$
则
$$
     \boxed{\quad
          \liminf_R\mathbb E U_O(F,F)
                   \ \ge\ \sum_{k=0}^\infty t^k V_t^{\,k+1}.
           \quad}                                                     \tag{1}
$$
右侧在 $tV_t\ge1$ 时无穷。若 $c=0$，取 $t\ge 1/V$ 即可。若 $c>0$，以 $B=\sqrt f\,G\sqrt f$ 写
$$
          t V_t =\langle\sqrt f, t B(I+c t B)^{-1}\sqrt f\rangle
                            \uparrow 1/c>1\qquad(t\to\infty).
$$
$B$ 是非负紧算子，其零空间由 $\sqrt f\,u=0$ 刻画，因为牛顿核严格正定。故 $\sqrt f$ 正交于零空间，得末式。$t$ 可按 $N$ 和 $f$ 预定而不依赖 $c$，只须在上端 $N/(N+2)$ 使用同一式子。

## 标记路只保留自己的新增边

记 $\Pi_l$ 为**原图**零场下同端 $F,F$ 的 $l$ 条指定配对桥联合测度，不归一化。每条桥有向，$T_i^a$ 是第 $a$ 条在 $i$ 的[实际时间](../traceaxis/active.md#普通链的绝对时间)，末态平方半径为 $q_i=1-\sum_a T_i^a$。令 $E_k$ 为 $k+1$ 条桥中，第 $a$ 条终点与第 $a+1$ 条起点总是不同，$1\le a\le k$。给定 $O$ 的标记路可以按经过的新增边副本数 $k$ 拆开。平均后的第 $k$ 项正好为
$$
   \boxed{\quad
    t^k\int \mathbf1_{E_k}
       \exp\!\left\{-t\sum_i
             \left(\frac{v_i}{ng_R}-F_i^2\right)
                                  \sum_{a=1}^{k+1} T_i^a\right\}\,
                         d\Pi_{k+1}.
      \quad}                                                        \tag{2}
$$

具体地，对每一枚 $i\to j$ 的新增边，将其拆成一条旧桥的终点和下一条旧桥的起点，分别取 $F_i,F_j$。在单位自旋下的边系数为 $2tF_iF_j$，新添两枚实轴端点因含 $\sqrt2$ 正好支付二，余下 $t$。沿旧的全程顺序逐段读桥，上一段的终点在拆分前选出这条边，拆分后与一枚终端配对，两种方式在该点的腿数和扣量完全相同。下一点的入边半腿成为下一段的起端。故已走过的边、停留和剩余平方半径均无需改动。每次选出一个普通边副本消去相应重数的阶乘因子，拼接后各段的编号和朝向由原标记路确定，不除以 $k!$。$E_k$ 正是拼回时的无自边限制。此说明也可用[有序停留的切分](../polar/batch.md#逐项恒等式)逐处核对，允许零步段。

真实报告平均以标准高斯作参考。似然对角常数保留在标记路之外，它是
$$
     \exp\!\left[-t\sum_i\left(\frac{v_i}{ng_R}-F_i^2\right)\right].
$$
其余后验配分与标记路分母相消。在剩余自旋取 $\sqrt{q_i}\,\mathbf S_i$ 的配分中，平均 $h$ 的指数所加项为
$$
       t\sum_i\left(\frac{v_i}{ng_R}-F_i^2\right)q_i
            -t\sum_{i<j} F_i F_j\sqrt{q_i q_j}
                                 \,\mathbf S_i\cdot\mathbf S_j .
$$
第二项消去**余图上**的全部新增边。第一项乘回前面的常数即为 (2) 中的杀死因子。各条路保留的余图配分为正，所以可按正项积分，见[带削弱参数的路](../../continuity/noisy-path.md#一条带削弱参数的路)的相同处理。

对于固定 $k$，$\Pi_{k+1}(E_k^c)=o(1)$。确实将每对要求相等的终点取为 $i$，用所有腿同色的普通 Wick 上界。两枚相等标签互接时付 $C_k\sum_i F_i^2=O_k(1/(ng_R))$，另接时付 $C_k\sum_i F_i^2 V(i,F)^2=O_k(1/n)$，因一次普通响应在此盒中至多 $C\sqrt{g_R}$。$V(i,F)$ 在本段指普通单轴二点。又因 $\sum_a T_i^a\le1$，(2) 中指数的 $F_i^2$ 项也可去掉，只损失一致的 $o(1)$。

## 固定数目旧桥的实际时间

写 $L_a=\sum_i v_i T_i^a/(n b_R)$，$\alpha=1/\sqrt2$。有
$$
       \lim_R\int e^{-t(b_R/g_R)\sum_{a=1}^l L_a}\,d\Pi_l
                                                     = V_t^{\,l}     \tag{3}
$$
对任意固定 $l\ge1$ 成立。这里补充从经验时间到固定桥数的步骤。先将 $F$ 除以原图磁窗的真实标准差，极限等于使用 $f/\sqrt V$。固定 $j\ge l$，归一后 $\Pi_j$ 的质量趋一；其前 $l$ 根编号的边缘与归一后 $\Pi_l$ 的总变差趋零。确实给定这 $l$ 条桥后，额外 $j-l$ 条在当前余图上的总质量相对于一的平均绝对误差趋零，由[弱端末图 (2)](../unmarked/extra/weak.md#结论)取所有端均为同窗即可。

按[经验时间矩 (5)](../polar/moment.md#经验时间矩)，先作格距极限、再送 $j\to\infty$ 时，前 $l$ 个标号的联合时间矩趋于独立乘积，各自第 $d$ 阶矩为
$$
                \frac{d!\alpha^d}{V}\langle f,G(fG)^d f\rangle .
$$
这组矩有 $d!\,C^d$ 界，唯一确定概率律。固定阶双重极限中可用更高矩去尾。于是由上一段的边缘比较，原来固定 $l$ 的联合分布也有这份极限。各自的 Laplace 变换在剂量 $s\ge0$ 处等于
$$
                 \frac1V\langle f,(\mathcal L+\alpha s f)^{-1}f\rangle .
$$
小正剂量直接由级数，随后按正半轴解析延拓。取 $s=t\lim b_R/g_R$，再乘回 $V^l$ 即得 (3)。

(2) 因而每一固定项都趋于 $t^k V_t^{\,k+1}$，按非负性即得 (1)。全论证没有使用增边后任一热力学态的选择。

若只观测一根轴，新增正边只在该轴上，另一根未动轴的精确二点只用旧边传播，不能将其作为这里 $U_O$ 的值。这里使用所有实轴，因而后验平均超出真实磁协方差的情形不能由单一被动轴排除。本页尚未给出 $\mathbb E U_O$ 的反向上界。
