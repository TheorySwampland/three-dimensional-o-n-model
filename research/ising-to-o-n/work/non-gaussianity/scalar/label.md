# 不同轴施加不同时间势时的删量与磁密度

**研究推导，待复核。** 取[换轴](orbit.md)的 $N\ge3$、W、可积纪录。固定 $1\le k<N$，前 $k$ 轴各有光滑非负紧支时间窗 $v_i$，其余 $r=N-k$ 根取 $v_j=0$。本页 $Q_X(w)=\alpha\int w{:X^2:}/2$ **含** $\alpha$。记 $\mathcal G_b$ 为从 $\mathcal G_0$ 以 $e^{-Q_X(b)}/Z(b)$ 倾斜的高斯律，其中 $Z(b)=\mathcal G_0(e^{-Q_X(b)})$。$b$ 是空间窗，可有符号，凡用到的归一因子均有限。

本页使用[一轴平方耦合](../exceptional/balance.md)和[一轴张量倾斜](../exceptional/auxiliary.md)的思路，允许窗之间既不相同也不成比例。除密度下界外，第一个未定条件矩有一个只依赖标签重复次数的因子。

## 旋转不变的联合律

先在有限图用[分轴正核](orbit.md#删除量的近零指数)耦合新旧场 $Y,X$ 以及各轴删量 $S_i$，$i>k$ 时 $S_i=0$。物理二次张量记作 $D,D'$，撇号为新图。$\mathbb P$ 为任一共同聚点。各磁窗及删量都有固定高矩。对任意无迹对角矩阵窗 $A$，
$$
            D_A-D'_A=\sum_{i\le k}S_i(A_{ii}),\qquad
                        Y_j=X_j\quad (j>k).
                                                                    \tag{1}
$$
写 $E_i,E'_i$ 为新旧余张量在 $e_ie_i^{\mathsf T}-I/N$ 方向上的读数，前者属旧场。由 (1)，对 $P=\{k+1,\ldots,N\}$ 和 $i\le k$，
$$
 \begin{aligned}
    U_i+S_i
       &= Q_{X_i}+E_i-r^{-1}\sum_{j\in P} E_j,\\
    U_i&= Q_{Y_i}+E'_i-r^{-1}\sum_{j\in P} E'_j .
 \end{aligned}                                                       \tag{2}
$$
均作为分布等式。选以下任一份极限内倾斜，所得概率律记作 $\mathbb P_b$。

* 一般余核时，置 $b=N^{-1}\sum_i v_i$，$A=\operatorname{diag}(v_i-b)$。要求 $M=\mathbb E e^{D_A}$ 在同一方向的强度一附近有限，取权 $e^{D_A}/M$。固定诸窗后同时乘充分小剂量就满足要求，见[余场的指数矩](../frequency/residual.md#阶乘增长)。
* 余核 $K-2\alpha^2G^2=0$ 时，允许任意固定剂量，另选任意使各 $Z(b-v_i)$ 有限的 $b$，包括 $b=\sum_i v_i$。取权 $\exp(\sum_i Q_{X_i}(v_i-b))/\prod_i Z(b-v_i)$。此时所有余项恒零，(2) 就是 $Q_{X_i}=Q_{Y_i}+S_i$。

两种选择均有以下性质。

1. 旧各磁轴是相互独立的 $\mathcal G_{b-v_i}$，并且与全部旧余张量独立。第一种是[磁场和余项独立](../frequency/residual.md#等式)的直接应用，第二种按定义。
2. 新场 $(Y,E')$ 及删量表 $(S_i)$ 的联合律在同时旋转新场和新余张量而**保留原来的每一枚删量标签**时不变。事实上第一种权按 (1) 分成 $e^{D'_A}$ 与删量因子，前者恰好抵消[换轴 (4)](orbit.md#换轴)的密度比。第二种权写成 $\exp(\sum_i Q_{Y_i}(v_i-b))$ 与删量因子的积，指数的无迹部分同样消去密度比，迹部分旋转不变。
3. 任意 $r$ 根新正交轴均有独立 $\mathcal G_b$ 律。这些轴内的所有无迹余张量组成的向量与该组磁场独立。只须旋转到 $P$，用 (1) 及未动坐标的全部无迹格点二次式不变。对 $P$ 内的非对角项也可直接逐点看出。
4. 给 $k$ 个标签任意指定互异的 $k$ 根新轴 $\sigma(i)$，写 $P'$ 为其余 $r$ 根。将 (2) 的 $U_i$ 换成
$$
           U_{i,\sigma}=Q_{Y_{\sigma(i)}}+
                          E'_{\sigma(i)}-r^{-1}\sum_{j\in P'} E'_j .
$$
则 $(U_{i,\sigma}+S_i)_{i\le k}$ 和 $P'$ 内全部无迹余张量合起来与 $Y_{P'}$ 独立。对原始指派按 (2) 和性质 1 即知，一般指派用性质 2。

上述律下的固定高矩可由未倾斜时的高矩和所取权的略大于一阶矩得到。在第二种选择，每个固定高斯二次型的指数有限即仍有略大于一的矩，由紧算子的最高正特征值严格低于极点。

## 可以同时保留的删量

给定 $d$ 根新磁轴 $Y_B$，$1\le d\le r$，写 $\mathcal E'_B$ 为其内部无迹余张量表。任意 $m\le r-d$，任意标签 $i_1,\ldots,i_m\in\{1,\ldots,k\}$，允许重复，对光滑紧支实窗 $w_\ell$ 和有界可测 $H$，
$$
  \boxed{\quad
       \mathbb E_b\!\left[H(\mathcal E'_B)\prod_{\ell=1}^m S_{i_\ell}(w_\ell)
                                                    \mid Y_B\right]
           =\mathbb E_b\!\left[H(\mathcal E'_B)
                                   \prod_{\ell=1}^m S_{i_\ell}(w_\ell)\right].
           \quad}                                                    \tag{3}
$$
证明按 $m$ 同时对所有 $B$ 归纳。零阶为性质 3。一般时取 $P'\supset B$，使用性质 4 中的乘积
$$
            H(\mathcal E'_B)\prod_{\ell=1}^m
                        (S_{i_\ell}+U_{i_\ell,\sigma})(w_\ell) .
$$
展开后若有 $s<m$ 个删量，则余下每个 $U$ 提供一枚磁平方或余张量差的线性组合。每个差至多需要增加一根轴，因为可在 $B$ 内固定一根轴为中介将两轴之差拆开。所以每项可在某个 $B'\supset B$ 上使用归纳，$|B'|+s\le d+m\le r$。磁平方只取 $B$ 外的轴。先给定 $Y_{B'}$ 投掉删量及余张量，再由性质 3 投掉磁平方，得这些项在给定 $Y_B$ 后均为常数。可先截断不断增加的余张量因子再用高矩撤截断。扣去这些项得到 (3)。

## 第一个未定阶的标签系数

这一节取余核为零的版本，$m=r-d+1$。记 $n_i=\#\{\ell:i_\ell=i\}$，另在 $B$ 外选 $m$ 个互异轴 $j_1,\ldots,j_m$，并写 $Q^\circ_j=Q_{Y_j}-\mathbb E_{\mathcal G_b}Q$。则
$$
 \boxed{\begin{aligned}
   &\mathbb E_b\!\left[\prod_{\ell=1}^m S_{i_\ell}(w_\ell)\mid Y_B\right]
                      -\mathbb E_b\prod_{\ell=1}^m S_{i_\ell}(w_\ell)\\
        &\qquad=(-1)^m\left(\prod_{i\le k} n_i!\right)
                  \mathbb E_b\!\left[
                       \prod_{\ell=1}^m Q^\circ_{j_\ell}(w_\ell)\mid Y_B
                                 \right].
 \end{aligned}}                                                      \tag{4}
$$
因此两个不同标签各用一次和同一标签用两次时，首个未定项相差二倍。$k=1$ 还原[一轴首项](../exceptional/first.md)。右边的未条件化均值为零，因为 $d\ge1$，故 $m\le r$。

为证 (4)，固定任意有界中心化 $F(Y_B)$。记 $T$ 为 $F$ 乘右侧全部 $m$ 个不同轴的中心化平方的均值，不带符号和阶乘。由性质 2，$T$ 与 $B$ 外互异轴的具体选法无关。对 $m$ 归纳，把
$$
             \mathbb E_b F
                \prod_{\ell=1}^m
                   (S_{i_\ell}+Q^\circ_{\sigma(i_\ell)})(w_\ell)=0
$$
按取的是 $Q^\circ$ 还是 $S$ 展开。若所取 $Q^\circ$ 的标签有重复，则用到的新增轴数严格小于 $Q^\circ$ 个数。按 (3) 以及性质 3 该项为零。若取 $Q^\circ$ 的槽集为非空 $I$ 且标签互异，$|I|<m$，则将 $B$ 扩大相应的 $|I|$ 根轴，$F$ 乘这些 $Q^\circ$ 后仍中心化。用归纳，该项为
$$
            (-1)^{m-|I|}\prod_{i\le k}
                         (n_i-\mathbf1_{\{i\in i(I)\}})!\ T ,
$$
$i(I)$ 指 $I$ 所用的标签集。$|I|=m$ 且标签全异时也给 $T$，包括归纳起点的 $m=1$。对固定的非空标签集 $J$，槽的选法有 $\prod_{i\in J} n_i$ 种，故总和为 $(-1)^{m-|J|}(\prod_i n_i!)T$。对所有出现的标签的非空子集求和再取负，就得到空槽集项为 $(-1)^m(\prod_i n_i!)T$。这证明 (4)。

## 不同势的联合磁密度下界

若 $k\le(N-1)/2$，记 $\nu_{\mathbf v}$ 为未作本页倾斜时，删后的全部 $k$ 根有势轴边缘。在上述任一许可范围内，均有
$$
        \frac{d\nu_{\mathbf v}}
              {d(\bigotimes_{i=1}^k\mathcal G_{v_i})}
                              \ge c(\mathbf v,b)>0                  \tag{5}
$$
在整个磁场上几乎处处成立。下界与窗数无关。用 $B=\{1,\ldots,k\}$，由换权公式，左边恰为
$$
      C\,\mathbb E_b\left[
        \exp\left\{ \sum_{j>k} Q_{Y_j}(b)
                   -\sum_{i\le k}E'_i(v_i)
                   -\sum_{i\le k} S_i(v_i-b)\right\}\mid Y_B\right],
$$
其中 $C$ 是起始倾斜的归一常数 $M$ 或 $\prod_i Z(b-v_i)$，再乘 $\prod_{i\le k}Z(v_i)/Z(b)^k$。这是按 (1) 或零余核时的 (2) 改写原权的倒数，再把 $B$ 内各磁轴自身的高斯密度改回 $\mathcal G_{v_i}$。由于 $k+1\le r$，给定 $Y_B$，第一和的均值为 $r\mathbb E_{\mathcal G_b}Q(b)$，余张量和的均值为零（将每个 $E'_i$ 写成与各轴之差的平均，使用性质 3 和旋转），第三和的均值由 (3) 为常数。条件 Jensen 即得 (5)。所有常数也可由原高斯积分及原始倾斜中的余项均值计算，因为 (2) 的期望已给出 $S_i$ 的均值。

(5) 只给密度的下界。即使在零余核的任意有限剂量版本中，(4) 的共同磁乘积也还没有被消去。
