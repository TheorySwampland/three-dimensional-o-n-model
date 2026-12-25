# 横向 FK 簇在一个磁端的体积下尾

**研究推导，待复核。** 在非负纵场中展开第二色符号。若从一个空间窗按磁权取根，要求根与指定远端同簇，则这个 FK 簇在根窗中的质量一般不会远低于磁场单位。这里允许远端紧贴窗或与窗重合。需要根窗内的纵磁化不大，不要求外部场弱。最后说明与[小角贯穿](../amplitude/angle.md)之间仍缺的量词。

## 单窗与任意远端

先用[局部折扣](fold.md#结论)的有限图、统一振幅、概率窗 $f$ 及该文的假设。在正场 $h$ 下给定绝对值 $r_i=|Y_i|$，取横向符号的零场 Ising FK 图。若用原格自旋单位，耦合为 $J_{ij}r_i r_j$。统一乘振幅时，相应在耦合中除回这份振幅的平方。对每个 FK 簇 $A$ 置
$$
           F_A=\sum_{i\in A} f_i r_i,\qquad
           Y_{y,A}=r_y\mathbf1_{\{y\in A\}} .
$$
允许 $y$ 代表任意非负测试，$Y_{y,A}$ 按线性组合定义。各簇独立给公平符号即恢复 $Y$。若 $K_h(f,y)>0$，按
$$
         \mathbb E_* H(A)=
        \frac{\mathbb E\sum_A F_A Y_{y,A} H(A)}{K_h(f,y)}
$$
定义根簇。则有 $c>0$ 使
$$
             \boxed{\quad \Pr_*(F_A\ge c)\ge c .\quad}              \tag{1}
$$

事实上，按 $y$ 的开路实际接到的 $f$ 标签分类，有
$$
 \langle Y_yY_f^3\rangle_h
     =3\int K_{p,h}(f,f)\,d\mu_{fy,h}
     \le 3(V-d') K_h(f,y),\qquad V=G(f,f).
$$
最后一步用[开路削弱造成的方差损失](fold.md#折叠不等式)。另一方面，按 FK 簇的独立符号，
$$
 \langle Y_yY_f^3\rangle_h
  =3\mathbb E\left[\Big(\sum_A Y_{y,A}F_A\Big)
                              \Big(\sum_A F_A^2\Big)\right]
       -2\mathbb E\sum_A Y_{y,A}F_A^3 .
$$
第一项的乘积平均至少为 $K_h(f,y)K_h(f,f)$。确实，$r$ 的律正关联，由[横向符号的幅度比较](vacuum.md#路径对平方泡图的影响)。给定 $r$ 后 FK 边正关联且随 $r$ 单调，故联合律对 $r$ 和边开闭正关联。这两和均递增。又 $K_h(f,f)\ge V-e^2/2$，可缩小允许的 $e$ 使 $e^2\le d'$。于是 $\mathbb E_* F_A^2\ge3d'/4$。独立公平号展开及逐路上界给
$$
        \mathbb E_* F_A^4
         \le \langle Y_yY_f^5\rangle_h/K_h(f,y)\le 15 V^2 .
$$
Paley–Zygmund 即给 (1)。

## 多尺度结论

换回[多级方差损失](path.md)的三维全格自由 XY、$\beta_\chi$、非零全列前提与记号。根窗为 $C$，原格纵场 $H\ge0$ 在其上产生的磁化至多 $e_* a_R$，$e_*$ 取充分小。$f_C$ 为均匀概率。以下用原单位的 $r_i=|Y_i|$，非负端 $y$ 仍任意。若 $A$ 为以 $f_C,y$ 按上节加权取得的簇，则对每个固定 $N>0$，
$$
  \boxed{\quad
    \Pr_*\left\{\sum_{i\in C\cap A}r_i
                  \le z |C|a_R\right\}
       \le C_N(1+\log(1/z))^{-N},\qquad 0<z<1 .
      \quad}                                                        \tag{2}
$$
先在充分大的有限自由图中陈述，常数不随图增大而变。尺度 $s$ 的允许范围及常数与[单路的结论](path.md)相同。在固定 $z$ 取格距极限只需下文 $k$ 个尺度。对 $z$ 随格距变小时，最末一节说明如何处理格点截断。

## 把横向开路放进 FK 图

对给定 $x,y$ 和 $w\ge0$，记 $W_B=\sum_{i\in B}w_i r_i$，$A_x$ 是 $x$ 所在簇。则
$$
  \mathbb E\left[
     r_xr_y\mathbf1_{x\leftrightarrow y}
                    \prod_{B\ne A_x}\cosh W_B\right]
     \le \int\langle e^{Y_w}\rangle_{p,H}\,d\mu_{xy,H}
     \le \int e^{G_p(w,w)/2}\,d\mu_{xy,H}.                          \tag{3}
$$
第二步在余图上按横向路径配对，每对至多付余图零场二点。第一步只需标准 Ising 的电流到 FK 耦合，这里写出按颜色积分的细节。

固定 $r$，展开 $e^{Y_w}$，给除 $x,y$ 外的每一枚报告腿一个标签。左边的每项要求 $x,y$ 同簇，所有报告腿在其余各簇中出现偶数次。对全部这些端点的 Ising 展开，在每条边取非负整数重数，奇度集由端点奇偶指定。在已有正重数的边上开边，在零重数边上以 $1-e^{-J_{ij}r_i r_j}$ 独立补开。未归一的开边图恰是原 FK 律限制在各簇端点总数为偶数。的确，写 $k=J_{ij}r_i r_j$，固定开边时，奇重数总权为 $\sinh k$，偶重数总权为 $\cosh k-e^{-k}=\sinh k$。闭边只许零重数，付 $e^{-k}$。给定开图，解出边奇偶的数目与端点无关，只要各分量的奇偶可行。空端点时即原 FK 概率。

因此左边事件上，每个横向重数图内 $x$ 必须与 $y$ 实际配对。将各点的横色半边独立均匀配对，再积回振幅及纵色自旋，正是实坐标展开。因为在顶点分别有 $2j,2l$ 枚两色腿时，圆周绝对值积分为 $(2j-1)!!(2l-1)!!/[2^{j+l}(j+l)!]$，两次均匀配对恰把分子消掉。现在只保留 $x,y$ 实际配到这一要求，放开所有其它限制，抽取这条路径即得 (3)。在 $x=y$ 时同样按两枚标号区分。

## 给根簇以外的簇加场

对每个 $x\in C$，在通向 $x$ 的前 $k$ 个窗 $D_j$ 上写
$$
   b_j=f_{D_j}/a_{s(D_j)},\qquad V_j=G(b_j,b_j),\qquad
   F_{B,j}=\sum_{i\in B} b_j(i) r_i,\qquad
   Q_j=\sum_B F_{B,j}^2 .
$$
$w=\lambda\sum_{j<k} b_j$，$\lambda^2=k^{-1/2}$。这里 $\lambda$ 只用于测试 FK 簇，[单路结论 (1)](path.md#读数与结论)中的弱场常数已经固定。记 $c_0$ 为该文证明中对 $\sum_j (G-G_p)(b_j,b_j)$ 的线性下界系数，$c_1$ 为坏集合的指数率。可在选取层比 $L$ 时使其足够大，使所有跨窗二点之和满足
$$
      2\sum_{j<l<k} G(b_j,b_l)\le c_0 k/8.
$$
确实该文的 $c_0$ 在增大 $L$ 时可保持固定。由 (3) 右端和该单路结论，对根 $x$ 与同簇端 $y$ 按 $f_C(x)r_xr_y\mathbf1_{x\leftrightarrow y}$ 归一化取样，得
$$
    \mathbb E_*\left[
       e^{-\lambda^2\sum_j V_j/2}\prod_{B\ne A_x}\cosh W_B\right]
         \le \exp(-7c_0 \lambda^2 k/16)
                  +C\exp(-c_1 k+c_0 \lambda^2 k/16).                 \tag{4}
$$
虽然 $V_j$ 依赖 $x$，该界中使用的是逐项先扣掉自己的二次量，再对根求和。

另一方面，
$$
  \log\prod_{B}\cosh W_B
   \ge \sum_{B,j}\log\cosh(\lambda F_{B,j})
   \ge \frac{\lambda^2}2\sum_j Q_j
                 -C\lambda^4\sum_{B,j} F_{B,j}^4 .                  \tag{5}
$$
为了传到加权取样中，只使用左边在原未加权 FK 律下的下尾。它是递增函数，故对每个固定 $x,y$ 用 FKG，给定根的加权取样只会使其下尾更小。下节证明，在未加权律下，一致于这些支链，有
$$
     \Pr\left\{\log\prod_B\cosh W_B
             <\frac{\lambda^2}2\sum_j V_j-c_0\lambda^2 k/8\right\}
                            \le C_N(1+k)^{-N}.                        \tag{6}
$$

若 $\sum_{i\in C\cap A_x}r_i\le z |C|a_R$，则单个根簇的 $W_{A_x}\le C\lambda z L^{dk}$。取 $k\le c_2 \log(1/z)$，$c_2$ 足够小，使 $W_{A_x}\le1$。除去 (6) 的例外后，小簇事件会使 (4) 的被积量至少为 $\exp(-1-c_0\lambda^2 k/8)$。故其概率至多 $C_N(1+k)^{-N}$。

## 未加权律下的集中

由公平号及横向 Wick，有 $\mathbb E Q_j^p\le\langle Y_{b_j}^{2p}\rangle_H\le C_p$ 对每个整数 $p\ge1$ 成立。故 (5) 中四次项用 $\sum_B F_{B,j}^4\le Q_j^2$ 和任意高阶 Markov 不等式，超过 $c_0\lambda^2 k/16$ 的概率为 $O_N(k^{-N})$。再看第一项。由[磁化和横向核比较](vacuum.md#记号与抽路)及[祖先尺度比较](power.md#随根细分)，
$$
  0\le V_j-\mathbb E Q_j\le C e_*^2 L^{-j\Delta}.
$$
取固定大常数 $M$，令 $A_j=\min(M,Q_j)$，可使 $\mathbb E(Q_j-A_j)$ 一致小于 $c_0/32$。此外 $A_j$ 联合正关联，且
$$
 \begin{split}
 0\le \operatorname{Cov}(A_i,A_j)
  &\le \operatorname{Cov}(Q_i,Q_j)\\
  &\le \langle Y_{b_i}^2Y_{b_j}^2\rangle_H
                      -\langle Y_{b_i}^2\rangle_H\langle Y_{b_j}^2\rangle_H .
 \end{split}                                                          \tag{7}
$$
首个比较因 $Q_i-A_i$ 同样递增。中间比较在固定 FK 图上展开独立符号，所有分量均偶的项保留。再按零场 Wick 上界得到 $2G(b_i,b_j)^2+C e_*^2(L^{-i\Delta}+L^{-j\Delta})$，这项在 $i$ 小时不足，所以下面仅在 $i,j\ge k^{1/2}$ 时使用。此范围可直接采用较弱的
$$
         \operatorname{Cov}(A_i,A_j)
                \le C (L^{-\Delta|i-j|}+L^{-\Delta\sqrt k}).          \tag{8}
$$
舍去 $j<\sqrt k$ 的有界 $V_j$ 至多花 $O(\sqrt k)$，没有必要对这些指标另求间距衰减。

给出高阶集中细节。对两组不交下标及其各自的有界坐标 Lipschitz 函数 $F,G_1$，协方差的绝对值至多为
$$
           \sum_{i,j}\operatorname{Lip}_i(F)
                 \operatorname{Lip}_j(G_1)\operatorname{Cov}(A_i,A_j).
$$
事实上以各自 Lipschitz 常数作系数的线性函数，加上或减去相应函数均递增，四条正关联不等式两两相加即可。取 $2l$ 阶中心矩，按下标元组展开。若有一个下标与其余全部下标相距至少 $k^{1/4}$，则其中心变量可用上述协方差界和 (8)，该项为 $O_l(e^{-c k^{1/4}})$。其余元组按相距小于 $k^{1/4}$ 连边，每个分量至少两项，至多 $l$ 个分量。先选每个分量一个下标，再选其余距它至多 $2l k^{1/4}$ 的下标，故元组数至多 $C_l k^{5l/4}$。于是下尾偏离固定正倍的 $k$ 的概率至多 $C_l k^{-3l/4}$。增大 $l$ 得到 (6)。

## 格点截断

取 $k$ 为 $c_2\log(1/z)$ 和可用总级数的较小者，向下取整。后一数量至少为 $c_3\log R-C_3$。若 $z\ge R^{-2d}$，上述结果即给 (2)。若 $z<R^{-2d}$，用 $r_x\le z |C|a_R$。在单点条件分布中，$x$ 的总外场有界。这里内窗允许的 $H_x$ 自动有界，因为 $m_x(H)$ 不小于只保留该点外场的单点磁化，且可取 $e_*$ 小于固定常数。更直接地，在按 $r_x r_y\mathbf1_{x\leftrightarrow y}$ 加权后，$r_x$ 的下尾由正关联不超过原下尾。圆周 Haar 及有界条件密度给原下尾至多 $C z |C| a_R\le C\sqrt z$。这也覆盖有界格点窗，完成 (2)。

这里 (2) 采用的是**一个窗端和一个任意端**的同簇权。若取样权换成两个硬端之间的同簇权，未必有一枚窗端，因而没有把 (2) 证明到该贯穿簇的中段。小角试验的两端都是硬端，且纵向磁化上界在较小窗中才自动满足。
