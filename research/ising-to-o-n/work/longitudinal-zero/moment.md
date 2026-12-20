# 有限窗投影多项式的指数矩与自由场极限

三维零场最近邻单位球面铁磁，$N\ge3$，固定 $0<\beta<\infty$。取正磁化 $me_X$ 的平移遍历 Gibbs 态 $\nu$，沿[同向非负场的有限图](../continuity/face.md)逼近。取一个含 $e_X$、维数至多 $N-2$ 的内部子空间 $E$。设 $F$ 是任意固定有限窗 $D$ 上 $(\pi_Es_i)_{i\in D}$ 的实多项式。以下 $F_x$ 为平移 $x$ 后的读数。

**定理。** 设 $b$ 支在任一边长 $R\ge1$ 的格点立方体上，$|b_x|\le R^{-5/2}$。有只依赖固定模型和 $F$ 的 $c>0,C<\infty$ 使
$$
           \nu\exp\left(c\left|\sum_x b_x(F_x-\nu F)\right|\right)
                         \le C .                                     \tag{1}
$$
因此任意有限多个这样的中心化读数有联合高斯自由场极限，允许退化，每个读数可选不同的 $E$。对 $S_R(F;f)=R^{-5/2}\sum_x f(x/R)(F_x-\nu F)$，极限协方差为某个半正定矩阵乘 $1/(4\pi|x-y|)$。收敛沿全部实 $R\to\infty$，在强 Schwartz 对偶中依律成立，且有全部混合矩收敛。可同时加入自旋的任意分量。

## 两个有限窗估计

在 $E^\perp$ 中选一个单位轴 $Z$。在 $\nu$ 上乘任意有限多个关于 $\pi_Es$ 的严格正连续对数凹单点权，归一化后的律记为 $\mu$。写
$$
             K_{ij}=\mu(Z_iZ_j),\qquad
             K_{i,A}=\sum_{a\in A}K_{ia}.
$$
核 $K$ 逐项非负，因为在有限逼近中给定除 $Z$ 外的投影，$Z$ 的符号是铁磁零场 Ising。这个条件符号论证还给出，对任意 $m_0\le W\le M_0$ 的连续正投影权，$m_0>0$，
$$
                       K_{ij}^{\mu^W}\le(M_0/m_0)K_{ij}^{\mu}.         \tag{2}
$$
先对给定投影取期望，再用局部极限即可。

设 $F,H$ 为 $E$ 投影多项式，固定支撑分别为 $A,B$。有
$$
 \begin{aligned}
       |\operatorname{Cov}_\mu(F,H)|&\le C_{F,H}
                            \sum_{a\in A,b\in B}K_{ab},\\
       |\operatorname{Cov}_\mu(Z_iZ_j,F)|^2&\le C_F K_{ij}K_{i,A}K_{j,A}.
 \end{aligned}                                                        \tag{3}
$$
这是[两窗分解 (1)](../periodic-threshold/factor.md)和[三窗估计 (2)](../periodic-threshold/triangle.md)的直接应用。格点可重合。它们在过渡到 $\nu$ 时只用有限个读数和权，常数与先前所乘的单点权无关。

这里仅用活动空间的多项式，另一种取得 (3) 的方法是先用[余维二协方差支配](../ising-ii/lorentz.md#任意分量数的协方差支配)和[三标号估计 (1)](../periodic-threshold/triangle.md#结论)。将每个多项式写成若干正仿射因子乘积的线性组合，每个因子 $1\pm u\cdot s_i/2$，$u$ 为 $E$ 中单位方向。对一个乘积 $W$，
$$
           \operatorname{Cov}_\mu(H,W)=\mu W\,(\mu^W H-\mu H).
$$
逐因子加入，望远镜求和把 $W$ 换成一次读数。第一式对另一组也这样作，所有中间附加权只付 (2) 的固定常数。若 $\dim E\le N-3$，三标号估计还可直接用[多留一根轴的证明](../os/vector/escape.md#逐点的响应界)。

下面给出任意固定多项式 $F$ 的表示。对每个符号 $\sigma=\pm1$ 存在有限多个上述仿射因子乘积 $W_{\sigma,l}$，以及非负数 $c_{\sigma,l}$ 和实数 $c_{\sigma,0}$，使
$$
             \sigma F=c_{\sigma,0}+\sum_l c_{\sigma,l} W_{\sigma,l}.
                                                                        \tag{4}
$$
确实，对任一单项式 $L_1\cdots L_n$，展开全部 $2^n$ 个 $\prod_{j=1}^n(1+\epsilon_j L_j/2)$，按标号取带符号平均即得到该单项式乘 $2^{-n}$，而普通平均为一。给每个系数加足够大的共同常数，可把负系数全部消掉。固定 $F$ 后，(4) 中的权都有共同的正下界和有限上界，支撑均可取为 $D$。

## 稀疏扰动的确定性上界

设 $\Lambda$ 为包含所有 $x+D$ 的边长 $O_F(R)$ 的立方体。记
$$
         g(i,j)=(1+|i-j|)^{-1},\qquad h(i,j)=\sqrt{g(i,j)} .
$$
由[最大相关](../continuity/maximal.md)，未改动时 $K_{ij}\le C_0 g(i,j)$。在若干点 $x$ 各插入 (4) 中的一份平移权 $W_x$，记中心列表为 $\mathcal A$。令 $r=R^{1/4}$。假定列表满足

* 每个 $i\in\Lambda$ 的距离 $r$ 以内至多一个中心，按重数计。
* 对每个 $i\in\Lambda$，$\sum_{x\in\mathcal A:\,|x-i|>r} h(i,x)\le\delta$。

当 $\delta$ 取充分小的固定值，存在固定 $B$ 使在任何这样的插入后，对所有 $i,j\in\Lambda$ 均有
$$
                             K_{ij}\le B g(i,j).                       \tag{5}
$$

用插入总数归纳。记 (2) 对一个权的常数上界为 $C_1\ge1$。对给定 $i,j$，把距离二者之一不超过 $r$ 的至多两个权留在最后。若其余权逐个加入，则加入前已可用归纳假设。一次改动由 (3) 给出
$$
 \begin{aligned}
        |K^{\mu^{W_x}}_{ij}-K^\mu_{ij}|
          &\le C B^{3/2}\sqrt{g(i,j)g(i,x)g(j,x)}\\
          &\le C' B^{3/2}g(i,j)\big(h(i,x)+h(j,x)\big).
 \end{aligned}
$$
首式已用固定窗内距离变化只改常数，次式由三角不等式。按第二个假定求和，再用 (2) 加入最后至多两个权，所得上界为
$$
                C_1^2(C_0+2C' B^{3/2}\delta)g(i,j).
$$
先取 $B>2C_1^2 C_0$，再使 $\delta$ 充分小，即闭合归纳。每对 $i,j$ 都可单独选择加入次序，因为乘积与顺序无关。

## 指数倾斜中的随机插入

写 $T=\sum_x b_x(F_x-\nu F)$，先取 $0\le s\le c$，考察概率律 $\nu_s\propto e^{sT}\nu$。由 (4)，除去常数，倾斜因子为
$$
             \prod_{x,l}\exp\big(s|b_x|c_{\sigma_x,l} W_{x,l}\big),
                       \qquad \sigma_x=\operatorname{sign} b_x .
$$
跳过 $b_x=0$ 的项。先取 $\nu_s$ 下的自旋，再条件独立产生均值为 $s|b_x|c_{\sigma_x,l}W_{x,l}$ 的 Poisson 数。给定全部计数，其后验恰是 $\nu$ 乘这些计数指定的各个权，因 Poisson 指数抵消了倾斜。对任何给定自旋，各点的总计数可由相互独立、均值 $C_F cR^{-5/2}$ 的 Poisson 数同时从上支配。

说明前一节两个假定以充分高的概率成立。以下常数均与 $s,b$ 无关。若首项失败，则有一对中心相距不超过 $2r$，允许同点出现两次。用 Poisson 的二次阶乘矩及支撑体积上界，失败概率至多
$$
                       C R^3(1+r)^3R^{-5}=O(R^{-5/4}).
$$
对第二项，在任一固定 $i$ 处，截去距离 $r$ 以内的项后，余和的期望至多 $C c$，因为 $\sum_{|x-i|\le C R} h(i,x)=O(R^{5/2})$。每个中心的系数至多 $r^{-1/2}$，用指数参数 $\sqrt r$，由 $e^u-1\le(e-1)u$ 对 $0\le u\le1$ 有
$$
  \Pr\left(\sum_{|x-i|>r}h(i,x)>\delta\right)
       \le \exp\big(-\sqrt r\,(\delta-C' c)\big),
$$
和按随机中心计重。固定 $c$ 足够小，再对 $O(R^3)$ 个 $i$ 求和，总失败概率仍为 $O(R^{-5/4})$。

在成功事件上，每个子列表也满足 (5)。从 $\nu$ 开始逐个加入指定的权。由 (3) 第一式，每次对 $\mu F_x$ 的改变量绝对值至多 $C g(x,y)$，其中 $y$ 是该次插入中心。因此
$$
             |\mu T|\le C R^{-5/2}\sum_{y\in\mathcal A}\sum_x g(x,y)
                         \le C R^{-1/2}|\mathcal A|.
$$
在失败事件上只用 $|T|\le C\sqrt R$。列表期望长度至多 $C c\sqrt R$。对给定计数的后验取平均，得到
$$
             \left|\frac{d}{ds}\log \nu e^{sT}\right|
                   =|\nu_s T|\le C c+C R^{1/2}R^{-5/4}\le C'.
$$
积分至 $c$，并对 $-T$ 同样计算即得 (1)。有界尺度可直接调整常数。

## 联合极限

(1) 给[直线段定理 (3)](line.md#单位窗上的全部矩)的所有固定阶界。任一空间反射像也满足同样的界，有限实线性组合用三角不等式，加入自旋分量用[纯态高斯支配](../continuity/ergodic.md)。[空间反射与自由场极限](line.md#局部读数的空间反射)两节在已有这些矩界后只用固定局部性、最大相关与空间反射正性，故逐项给出本页开头的联合收敛。特别地，指示二进子盒的测试也有联合收敛。
