# 从六个半空间去掉同一外表的二次以上角谐波

**研究推导，待复核。** 三维自由 XY 在 $\beta_\chi$，有[非零全格距极限](../normalization.md)。取 $q=2\Delta$，由[严格指数](../endpoint/strict.md)有 $1<q<3/2$。用格步坐标，$a_R^2=E[s_0^1s_{Re_1}^1]$，$B_R=R^3 a_R^2$。不加标准柱曲率。考虑一组直径 $O(R)$ 的报告点 $E$，以及一份真记录 $X$。假设 $E$ 能分成有界多份 $E_j$，每份都由一张自己的坐标面将该份与 $X$ 的全部支撑隔开，两边各有 $cR$ 余量。特别可取 $X$ 为一整只内盒的所有真角，$E$ 为围住它的外壳。

各点独立以概率 $p_i\le t/B_R$ 保留，$t\ge1$。读出掩膜及保留真角，参考为相同掩膜加独立 Haar。令 $f$ 是给定 $X$ 的条件密度，$\Pi_1$ 在给定掩膜后只保留**每个点**的频率 $0,\pm1$。有 $c,\xi>0$ 使
$$
      \boxed{\quad
       \|f-\Pi_1 f\|_{L^2(P_X\otimes\gamma)}
                  \le C R^{-c}\qquad (1\le t\le\log^\xi R).
      \quad}                                                       \tag{1}
$$
这里的 $\gamma$ 为报告参考。不要求 $X$ 只是磁场上的记录，允许任意私有降级，特别允许按它已经作出的选择来检验整张报告。对应[单个过去半空间的结论](../channel/half.md#高频只需控制孤立的一枚镜像对)，这里需要处理多份报告之间的同时依赖。

## 独立重抽只有碰撞误差

在[相同内端的两份样本](joint.md#设置)中，记 $Z_i=\eta_i-1$，其中 $\eta_i$ 是单点真角给定相邻点后的条件密度。$\widetilde f$ 表给定 $X$ 后，按照原场的 $\eta_i$ 对所有保留角独立重抽所得的密度。记
$$
       d_i=\int\eta_i(\sigma,\theta)\eta_i(\sigma',\theta)\,d\theta,
                 \qquad
       S=\sum_{i\in E} p_i(d_i-1),\qquad H=\sum_i p_i^2.
$$
$d_i$ 在固定正上下界之间，$H\le C t^2 R^{-3+2q+o(1)}$。由[同条件的任意固定剂量](joint.md#任意固定剂量的正矩)证明中的镜像估计，
$$
                       E e^{2S}\le e^{C(1+t)^C}.                    \tag{2}
$$
具体地，先对各 $E_j$ 用 Hölder，在各份的双样本指数上用条件高斯密度平方的 Jensen，加读其相应的过去面，再按格点奇偶及[单面重抽角](synthetic.md#交替带中的镜像)比较为普通正重叠。最后用[同场镜像 (7)](../channel/overlap.md#同场镜像)。

若 $M$ 没有同时保留最近邻的两个点，$f=\widetilde f$。有 $J(M)$ 条此类邻键时，$f\le C^{J(M)}\widetilde f$，见[相邻点的替换](synthetic.md#先换掉相邻保留点)。于是
$$
 \begin{aligned}
     \|f-\widetilde f\|_2^2
       &\le C E_{\sigma,\sigma'} E_M
                 [\mathbf1_{\{J>0\}} C^{2J}\prod_{i\in M} d_i]\\
       &\le C H^{1/2} e^{C H}\,E e^S .
 \end{aligned}                                                       \tag{3}
$$
第二步将 $\prod d_i$ 归一倾斜到保留概率至多 $C p_i$ 的独立表。其邻键碰撞概率至多 $C H$，$E_M C^{4J}\le e^{C H}$，按匹配分组即可。故由 Cauchy 得 (3)。

## 只需二次张量

以 $P$ 表 $L^2_0$ 在频率 $\pm1$ 上的正交投影，$Q=1-P$。令
$$
       S_1=\sum_i p_i\langle P Z_i(\sigma),P Z_i(\sigma')\rangle .
$$
有 $E e^{2S_1}\le E e^{2S}$，因为两边都是条件高斯报告密度的平方积分，前一份只是后一份的正交投影。由 Parseval，
$$
 \begin{aligned}
      \|\widetilde f-\Pi_1\widetilde f\|_2^2
       &=E\left[\prod_i(1+p_i(d_i-1))-
              \prod_i(1+p_i\langle P Z_i(\sigma),P Z_i(\sigma')\rangle)
                                                                  \right]\\
       &\le C e^{C(1+t)^C}\left(H+\|S-S_1\|_2\right).              \tag{4}
 \end{aligned}
$$
实际将两个乘积分别换成 $e^S,e^{S_1}$，因各信号模有界，逐样本相对误差至多 $C H$。剩下用 $|e^x-e^y|\le |x-y|(e^x+e^y)$。

对一份 $E_j$ 取向量 $V=(\sqrt{p_i}\,Q Z_i:i\in E_j)$，写 $\mathcal A_j$ 为分开该份的整张面和它的过去。则
$$
 \begin{aligned}
   E\langle V(\sigma),V(\sigma')\rangle^2
        &= E\big\|E[V\otimes V\mid X]\big\|_{\rm HS}^2\\
        &\le E\big\|E[V\otimes V\mid\mathcal A_j]\big\|_{\rm HS}^2
          \le C H+C R^{-c_1}.                                      \tag{5}
 \end{aligned}
$$
说明最后一步。相同格点和邻接格点的块由 $V_i/\sqrt{p_i}$ 的有界范数直接付 $C H$。对不同且不邻接的 $i,l$，给定其余点，两个角独立且密度正是 $\eta_i,\eta_l$。故相应块的核为
$$
        \sqrt{p_i p_l}\,(Q\otimes Q)\,
              f_{i,l\mid\mathcal A_j} ,
$$
$f_{i,l\mid\mathcal A_j}$ 为两个真角给定过去的密度，这里投影也消去常数。对所有此类块求范数平方，只是该份真角报告在 $\mathcal A_j$ 条件下、支撑恰有两个点且两处均为高谐波的平方和的至多两倍。因此由[过去面高频尾 (7)](../channel/half.md#高频只需控制孤立的一枚镜像对)得 (5)。若保留率不等，直接把 Parseval 非负系数中的概率压到共同最大值。各 $E_j$ 可在所用面后补成一只固定倍数的盒。

每个 $E_j$ 已在自己的分隔面上取得 (5)，而 $S-S_1$ 正是这些内积在**同一对条件样本**上的总和。由三角不等式和 (3)、(4)，取 $\xi$ 足够小，所有指数代价至多 $R^{o(1)}$，证得 (1)。这里未在已经给定其它各份真角后再套用单面估计。
