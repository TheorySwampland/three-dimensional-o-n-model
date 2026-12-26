# 无磁化发散点的冻结自由距离有对数幂增益

研究推导，待复核。沿用[冻结自由距离](mass.md)。三维最近邻，任意固定有限 $N\ge2$，$\beta\in\mathcal D_N$，$m_*(\beta)=0$。以 $\pi$ 表示真零场平移不变态，$G,g,X_l$ 如[近线性尺度计数](../../../ising-to-o-n/work/periodic-threshold/chord.md#结论)。取 $a=1,2$，$r_i$ 为固定 $a$ 维投影长度。给定记录后，在 $B$ 上取边强 $t r_i r_j$ 的自由单位 $a$ 分量图，点积为 $C_{B,t}^r(x,y)$，记
$$
                  d_{B,t}(x,y)=-\log C_{B,t}^r(x,y).
$$
这是[满足三角不等式的距离](mass.md#平移不变态中的轴向距离)，扩大 $B$ 或提高 $t$ 不增。

## 结论

在 $Q_{2R}$ 上以原逆温 $b$、向量场表 $h$ 和任意确定外自旋 $\tau$ 抽记录。置
$$
                S=(R^{-1}+|b-\beta|+\|h\|_\infty+(\beta-t)_+)^{-1}.
$$
存在 $\kappa>0$，使得 $S$ 充分大时，对每个 $0<p<3a$，
$$
 \boxed{\qquad
      \log\sup_\tau\mathbb E^\tau_{b,h}
       \max_{\substack{x\ne y\\x,y\in Q_R}}
           \left(\frac{r_x r_y}{C_{Q_{2R},t}^r(x,y)}\right)^p
                  \le C_p\,\frac{R}{(\log S)^\kappa}.
       \qquad}                                                       \tag{1}
$$
不带分子 $r_x r_y$ 时，$0<p<a$ 有同一上界。此处只在已经确定平移不变之后使用[Barez 的平移不变分类](https://hexagonmath.org/pdf/2612.07648v1#page=1)。关键是先在 $\pi$ 下找出一列有定量改进的轴向步长，最后一步再同时处理全部外界。

## 把全格核限制到多项式大的盒

取[任意点集输运](../sampling/sparse.md)中的正数 $\theta,c$，本页记 $c_{\rm H}=c$，取固定整数 $K$ 使 $K\theta>3$。若 $\Lambda=Q_{R^K}$，$x,y\in Q_{2R}$，则
$$
          0\le \frac aN G(x-y)
                   -\mathbb E_\pi[r_x r_y C_{\Lambda,\beta}^r(x,y)]
                     \le C R^{-K\theta}.                           \tag{2}
$$
事实上 $\pi$ 给定其余投影后的条件图是自由全格图，见[条件二点式 (6)](mass.md#无磁化发散点)。在 $\Lambda$ 用实际外邻半径、全正外方向为上界。符号图用 Griffiths 或两份符号的和差展开，圆周用[任意外角比较](../../../ising-to-o-n/work/continuity/order.md#正边界的极端性与四单位电荷)，各边强不必齐次。

写 $m_i^+$ 为此齐向图的单位方向均值。符号图从自由到全正时二点的增量至多为 $m_x^+m_y^+$，由非负场 GHS 对截断二点的比较。圆周图也一样，把点积写成两倍横向二点加同号二腿。横向二点随场增强不增，而同号二腿至多为 $m_x^+m_y^+$，见[圆周局部导数](../disorder/average.md#角模型的局部导数)。这就把 (2) 的上界归于 $\mathbb E_\pi r_x m_x^+\le C R^{-K\theta}$。

最后这个平均对符号图见[正边界平均 (5)](../sampling/sparse.md#正边界符号的平均)。对圆周的理由如下。缩小到 $x+Q_j$，$j=\lfloor R^K/2\rfloor$，仍用实际外邻长度，内部均值不降，因为可以在这层外邻加无穷强同向场。令 $B=Q_{\lfloor j/2\rfloor}$。按平移不变性，可在所有 $i\in B$ 平均 $i+Q_j$ 中的中心值，再缩到公共的 $B$。在 $B$ 的齐向核上给各处加 $u r_i$ 场，用对数配分割线。与实际全格条件核的边缘比较只需对数误差 $Cj^2$，对记录用 Jensen 及[棋盘增压 (3)](../sampling/sparse.md#在指定位置加场)，故
$$
               u\,\mathbb E_\pi r_x m_x^+
                           \le C(j^{-1}+u^{1+\alpha}).
$$
取 $u=j^{-1/(1+\alpha)}$，即得所需 $\theta=\alpha/(1+\alpha)$。

## 有正概率省掉长距离的尺度

称二进 $R$ 合格，若 $X_{2R}\ge\sqrt2 X_R$。每个充分大的 $L$ 和任一固定 $P>1$，区间
$$
                            [L^P,L^{10P}]                            \tag{3}
$$
中均有合格的 $R$。否则从下端到上端至多按半次幂增长，而在下端可用三次幂粗界，与上端的 $X_r\ge c r$ 矛盾。

合格时 $g(R)\ge c X_R/R^3$，因为新加的壳上每个二点至多为 $g(R)$。取一固定小数 $\xi<1/100$，记 $U=Q_{\lfloor\xi R\rfloor}$，$V=R e_1+U$。把 $\xi$ 取足够小，则
$$
                       G(y-x)\ge c X_R/R^3
                       \quad (x\in U,\ y\in V).                    \tag{4}
$$
这是[轴向平移一步的估计](../../../ising-to-o-n/work/periodic-threshold/chord.md#一轴向读数和标签链)。在轴点的小固定比例邻域中，每步误差至多 $C g(\lfloor c'R\rfloor)/R$，且 $g(\lfloor c'R\rfloor)\le C X_R/R^3$。

仍用 $\Lambda=Q_{R^K}$，取
$$
                  B=\sum_{x\in U,y\in V}r_x r_y C_{\Lambda,\beta}^r(x,y).
$$
由 (2)、(4)，$\mathbb E_\pi B\ge c_\xi R^3 X_R$。另有 $\mathbb E_\pi B^2\le C(R^3 X_R)^2$，因为 $B$ 不超过放大为全格冻结图后 $U\cup V$ 的全部有序点对和，后者用[条件 Jensen 及原图四阶矩](mass.md#无磁化发散点)。这里用 $X_{4R}\le C X_R$。故以至少某个固定 $p_0>0$ 的概率，可以在看过记录后选 $x\in U,y\in V$ 使
$$
                        d_{\Lambda,\beta}(x,y)\le C\log R .          \tag{5}
$$

## 较短的步长能同时上估每一段

定义
$$
           A(l)= l^{-1}\mathbb E_\pi d_{Q_{l^K},\beta}(0,le_1).
$$
由单边上界 $d(i,j)\le C+\ell_i+\ell_j,\ \ell_i=\log(1/r_i)$ 及[单点指数矩 (4)](mass.md#平移不变态中的轴向距离)，有 $A(l)\le C$。固定足够大的 $P$，例如 $P>100(K+1)/c_{\rm H}$。对 (3) 中任意 $R$，以下取 $l=L$。存在 $\gamma>0$，使除去 $\pi$ 概率 $O(R^{-10})$ 的部分，对所有 $x,y\in Q_{2R}$ 同时有
$$
                d_{\Lambda,\beta}(x,y)
                     \le A(l)|x-y|_1+C R^{1-\gamma}.              \tag{6}
$$

先取任一条固定的轴向段，长度 $m\le4R$，分成 $k=\lfloor m/l\rfloor$ 个长 $l$ 的步和一段余步。每一步用始端为中心、半径 $l^K$ 的盒中自由距离，余步用单位边。若 $k<R^{1/2}$，在 $\max_{Q_{2R}}\ell_i\le C_0\log R$ 上总和为 $O(R^{1/2}l\log R)$。该最大值条件由单点指数尾只损失 $O(R^{-12})$，包括所有余步的代价估计也只用同一事件。

若 $k\ge R^{1/2}$，把每步距离截到 $C_1 l\log R$，由同一最大值条件不会实际截去。截后 $k$ 步之和除以 $kl$ 得测试 $F$，其 $\pi$ 均值至多 $A(l)$。设 $T$ 是这 $k$ 个支撑盒的并，$n=|T|$ 满足 $k\le n\le C k l^{3K}$。每点至多属于 $C l^{3K}$ 个盒。故改变一处自旋使 $F$ 改变至多 $C l^{3K}\log R/k$。若事件 $F>A(l)+R^{-\gamma}$ 的概率超过 $R^{-24}$，取事件条件化，所付熵至多 $24\log R$。于是在 $T$ 上用[任意点集 Hamming 输运 (2)](../sampling/sparse.md#结论)，该条件化使均值变化至多
$$
             C l^{6K}\log R\,(\log R/k)^{c_{\rm H}} .
$$
由 $l\le R^{1/P}$，取 $\gamma$ 充分小可使右边严格小于 $R^{-\gamma}$，矛盾。于是所有轴段可同时取并。用三根轴依次相接，可得首项系数恰为一的 (6)。各支撑盒都在 $\Lambda$ 中，不要求它们互不相交。

## 递推

在 (5) 的事件上，按 (6) 从零走到 $x$，再由 $y$ 走到 $Re_1$，两端所需的格距和至多 $6\xi R$。其余情况直接用 (6) 走整段。坏事件上用单位步之和的二阶矩 $O(R^2)$。合并即有
$$
             A(R)\le [1-p_0(1-6\xi)]A(l)+C R^{-\gamma}             \tag{7}
$$
对 (3) 中所有合格的 $R$ 成立。取足够大的 $l_1$，依次选
$l_j^P\le l_{j+1}\le l_j^{10P}$ 中一个合格值。因 $\log l_{j+1}\le10P\log l_j$，(7) 给出某个 $\delta>0$ 使
$$
                             A(l_j)\le C(\log l_j)^{-\delta}.        \tag{8}
$$
这里选择幂次分离的尺度，因而只获得对数幂改进。

## 回到任意外自旋

在 (1) 中可将 $t$ 降至不超过 $\beta$。取 $l$ 为 (8) 中不超过 $S^{1/P}$ 的最大值，则 $l\ge S^{1/(10P^2)}$。记 $Q'=Q_{\lfloor3R/2\rfloor}$。对三根轴同时有
$$
       \frac1{|Q'|l}\sum_{z\in Q'}
          d_{z+Q_{l^K},t}(z,z+le_i)
                      \le C(\log S)^{-\delta} ,                    \tag{9}
$$
只需去掉概率 $C\exp(-c R^3/S)$ 的事件。说明如下。

先比较 $\pi$ 下的期望。固定半径时，有限图的二点分子和配分都是 $t$ 的非负系数幂级数，故各自对数关于 $\log t$ 凸。求分子的对数导数，在 $\beta/2\le t\le\beta$ 用至 $2\beta$ 的割线，其上界为
$C(l^{3K}+d_{z+Q_{l^K},\beta/2}(z,z+le_i))$。确实在 $\beta/2$ 用二点乘配分作分子的下界，在 $2\beta$ 用配分作上界即可。配分的对数导数直接有 $C l^{3K}$ 上界。故均值从 $\beta$ 改到 $t$，(9) 左端至多增加 $C l^{3K}/S$。

再把每一步距离截到 $C_2 l\log S$。该平均的单点 Hamming 代价至多为 $C l^{3K}\log S/R^3$。若某事件在实际外界下的概率至少为 $\exp(-R^3/S)$，其条件律相对 $\pi$ 在 $Q_{2R}$ 的熵至多为 $C R^3/S$，见[冻结压强比较 (4)](box.md#冻结压强的统一逼近)中的外界代价。于是截后均值的变化至多为 $C l^{3K}\log S\,S^{-c_{\rm H}}$。这比 (8) 的上界小，故 (9) 对截后表成立。

截去的部分用单位步，除以 $l$ 再对 $Q'$ 平均后，至多是
$$
      \frac C{R^3}\sum_{z\in Q_{2R}}(\ell_z-C_3\log S)_+ .
$$
其中 $C_3$ 可随 $C_2$ 增大。单点条件指数矩给出每项取固定小正指数后的条件均值至多 $1+C S^{-2}$。逐点迭代知上式超过 $1/S$ 的概率至多为 $\exp(-cR^3/S)$。这就得到 (9)，同一论证可要求 $\sum_{Q_{2R}}\ell_z\le C R^3$。

最后用[六路分摊 (10)](mass.md#六路分摊与逆矩)，在该证明中取 $\varepsilon=(\log S)^{-\delta/4}$，小窗半径 $l^K$，步长 $l$，单步平均费用用 (9)。这时 $l^K=o(\varepsilon R)$，中间三段平均费用至多
$$
              C\varepsilon^{-3}\big[R(\log S)^{-\delta}+l\big]
                         \le C'\varepsilon R .
$$
同端六路的内点系数仍至多 $1/3$，近距离仍用短路。故好事件的逆矩对数至多 $C_p\varepsilon R$，坏事件概率至多 $C e^{-c R^2}$，能吸收较高阶的单位步粗界。由此得到 (1)，可取 $\kappa=\delta/4$。
