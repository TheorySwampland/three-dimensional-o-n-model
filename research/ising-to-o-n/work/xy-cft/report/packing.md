# 必经概率的平方和与同一几何上的两份根簇

**原格条件推导，待复核。** 沿用[必经盒](pivot.md)的三维最近邻自由 XY、$\beta_\chi$、W、H、非负纵场、给定的削弱和任意目标 $S$。下文去掉中心落在一条线上的限制。保留根到各盒距离至少 $cs$、每盒 $D_i\subset z_i+Q_{C_0t}$ 和中心的直径上界 $C_0s$，写 $J=s/t\ge1$，$a_s$ 是全格零场的一色二点的平方根。$\gamma>1/2$ 是[小接线](../smoothing/pin.md)的一致指数，可以减小。记
$$
 p_i=a_s^{-1}E[r_x\mathbf1_{I_i}],\qquad
 d_{ij}=\max(t,|z_i-z_j|_\infty),
$$
此处 $p_i$ 专指归一化必经概率，不指另行给定的自旋振幅。所有期望及上界也可对根的位置取一份确定的概率平均，各根均需满足上述距离条件。

## 固定几何

设对所有 $L\ge1$ 和任意格点 $z$ 有
$$
      \#\{i:z_i\in z+Q_{Lt}\}\le A L^d,\qquad
                    2\gamma<d<4\gamma,\qquad A\ge1 .
$$
若有更好的维数可先增大到此区间。则对 $\alpha<2\gamma/d$，$\alpha>1/2$，有
$$
 \boxed{\qquad
     p^*_n\le C_\alpha A^\alpha n^{-\alpha},\qquad
     \sum_i p_i^2\le C_\alpha A J^{-\gamma(2-1/\alpha)} .
 \qquad}                                                            \tag{1}
$$
星号取递减重排。特别可取 $d=2$，不需要中心有任何光滑参数化。

确实，先在任意 $n$ 枚中心上重复[最小生成树估计 (4)](pivot.md#沿最小生成树分配环带)。对固定 $i$，按距离取二进档，在 $L\asymp(n/A)^{1/d}$ 处截断，得
$$
             \sum_{j\ne i}(t/d_{ij})^{2\gamma}
                          \le C A^{2\gamma/d} n^{1-2\gamma/d}.
$$
当 $n<A$ 直接用 $n$ 即可。于是将该子族的必经盒数记为 $N_n$，按树叶逐次求和，
$$
    a_s^{-1} E[r_x N_n^m]
       \le C_m n \big(A^{2\gamma/d}n^{1-2\gamma/d}\big)^{m-1},
                 \qquad a_s^{-1} E[r_x\mathbf1_{N_n>0}]\le C .
$$
取最大的 $n$ 项用 Hölder，得到第一式，先用指数 $(2\gamma/d)(1-1/m)$，再和常数上界取小，取 $m$ 足够大。另一方面，单独出现一个 $I_i$ 已要求在 $D_i$ 外的固定小倍 $s$ 范围穿过一只环带。由[单色条件环带 (2) 的证明](pivot.md#给定环带外记录)只取一次穿越，再单独给根的 $cs/4$ 盒计费，有
$$
                        \max_i p_i\le C J^{-\gamma}.                \tag{2}
$$
小倍率直接用根的单臂。合并两个上界，前 $A J^{\gamma/\alpha}$ 项用 (2)，尾部用 $\sum n^{-2\alpha}$，得 (1)。

还有只用两枚盒的形式。对任意 $L\ge1$，
$$
 \boxed{\quad
      \sum_i p_i^2\le C\sup_i
       \left[J^{-\gamma}\#\{j:d_{ij}\le Lt\}
                      +\sum_{j:d_{ij}>Lt}(t/d_{ij})^{4\gamma}\right].
 \quad}                                                             \tag{3}
$$
的确，在 $a_s^{-1}r_x\mathbf1_{N>0}\,dP$ 下取事件指示的二阶矩矩阵 $K$。它的总测度至多为常数，故 $p p^{\mathsf T}\preceq C K$。$K_{ij}\le\min(p_i,p_j)$，另有 $K_{ij}\le C(t/d_{ij})^{4\gamma}$，因为在两枚盒的合并树上两个叶子均要取两簇。以行和估计矩阵范数即得 (3)。原有增长条件下也可在 (3) 取 $L=J^{1/4}$ 得到 $C A J^{-\gamma+d/4}$。

## 随机几何与两个根

先固定一张步长 $t$ 的三维网格或任一确定性候选集，要求在半径 $Lt$ 盒内至多有 $C_0 L^3$ 个中心，$L\ge1$。中心合计直径仍为 $C_0s$ 以下。在观察两份根簇前，先依正测度 $\nu$ 选出一批中心 $\mathcal D$，总质量至多为常数，允许同时给出点集、削弱、外场等。两次抽样各自遵照上一节的条件。设候选中心中任意 $k$ 枚不同点组成集合 $B$ 时，
$$
      \nu\{\mathcal D\supset B\}
          \le C_k\prod_{\{i,j\}\in\mathscr T(B)}
                                        (t/d_{ij})^\beta,
                  \qquad 0<\beta<3,\quad \beta+4\gamma>3 .          \tag{4}
$$
树为这些点上的最小生成树。这里只需每个固定 $k$ 的常数。可用任一生成树的乘积，因为最小生成树的乘积最大。条件选择后两份归一化必经概率分记 $p_i,p'_i$。两份根簇给定所选资料后独立时，乘积即为同时必经的归一化振幅权。对每个 $0<\zeta<2\gamma-(3-\beta)/2$，
$$
 \boxed{\quad
    \int \sum_{i\in\mathcal D}
        (p_i^2+(p'_i)^2+2p_i p'_i)\,d\nu
                            \le C_\zeta J^{-\zeta}.
 \quad}                                                             \tag{5}
$$
若 $3-\beta\le2\gamma$，此处另要求 $\zeta<\gamma$。特别，取 $\beta=2\gamma$、$1/2<\gamma<3/4$ 时，$\zeta<3\gamma-3/2$ 已有正余量。

事实上，取 $\max(2\gamma,3-\beta)<d<4\gamma$，置 $A$ 为满足上一节计数条件所需的最小常数，至少取一。对任意固定 $\epsilon>0$ 和正整数 $n$，
$$
                           \|A\|_{L^n(\nu)}\le C_{\epsilon,n}J^\epsilon .
                                                                      \tag{6}
$$
先只看一枚半径 $Lt$ 的格盒，计其中入选数 $M$。将 $M^m$ 展开，去掉重复编号后按 (4) 逐树求和。最末点费用 $C L^3$，逐叶的费用至多 $C L^{3-\beta}$，因为 $\beta<3$。于是
$$
                 \int M^m\,d\nu\le C_m L^{3+(m-1)(3-\beta)} .
$$
半径可选 $1,2,4,\ldots$ 倍 $t$，只须至 $O(s)$，盒心只用步长 $t$ 的网点，常数可略增。每档至多 $C J^3$ 座。先选 $m\ge n$ 使 $m(d-3+\beta)>\beta$，对 $(M/L^d)^m$ 求和，得到 $\int A^m\,d\nu\le C_m J^3$。再令 $m>3/\epsilon$ 即得 (6)。在 (1) 先让 $d$ 充分接近所许下端，再令 $\alpha$ 充分接近 $2\gamma/d$，用 (6) 后仍能取上述 $\zeta$。两次单份界相加及平方和比较即给 (5)。证明还说明 (5) 的非负被积式可用任意固定阶矩的范数。只知道入选总数的一阶平均时尚未使用此结论。

如果只需两份同时必经的有界小幂代价，可直接在给定几何后用[一份树积 (4)](pivot.md#沿最小生成树分配环带)两次。与 (4) 合并，每条树边给 $4\gamma+\beta>3$，故共同必经数的每个固定阶矩在两份根振幅及 $a_s^{-2}$ 的归一化下至多为 $C_m J^3$。取 Hölder 能付任意小幂。(5) 利用小概率上盖 (2)，给出了下降幂。
