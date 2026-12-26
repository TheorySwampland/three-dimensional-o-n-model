# 稀疏孔的相位积分与无重复路径

**研究推导，待复核。** 单独给出一次有限维积分的比较。每个连通区域只保留一枚圆周相位。它可能有任意大的边界，所以不假定逐个相位的影响行和小于一。用固定相位时的空间局部性，按条件期望的振幅递推。路径每次消去一个相位，随后才对区域表的概率求平均。势允许含多于两体的作用。

## 几何和假设

取三维周期立方格 $\mathbb T$，用最大范数周期距离 $d$，称其站点为盒。给定一份随机盒集 $S$，以固定整数 $R\ge1$ 为邻接距离，记 $S$ 的连通分量为 $\mathcal C$。给定 $S$ 和其余外部数据，令各 $\alpha_C$ 为圆周变量，联合密度正比于 $e^{-\Psi(\alpha)}$，参考为独立 Haar。使用下列条件，$g\downarrow0$，$A,\lambda>0$ 为固定常数。$g^{-A}$ 可吸收任意给定的固定幂次和常数，以下只需一次固定上界。

* 对任意确定盒集 $E$，有
  $$
                   \Pr(E\subset S)\le p_g^{|E|},
                       \qquad p_g=O_m(g^m)\text{ 对每个 }m .       \tag{1}
  $$
  其它条件均在固定外部数据后使用，不要求 (1) 在给定外部的条件律中仍成立。
* 有一批实函数 $F_b(\alpha)$，每个指标 $b$ 有位置盒 $x_b$。每个 $C$ 有一组指标 $\Sigma_C$ 和 $|u_{Cb}|\le1$，使
  $$
          \partial_C\Psi=\sum_{b\in\Sigma_C}u_{Cb}F_b,\qquad
          |\partial_C F_b|
                  \le g^{-A}\sum_{z\in C}e^{-\lambda d(x_b,z)} .    \tag{2}
  $$
  $\partial_C$ 是 $\alpha_C$ 的导数。$\Sigma_C$ 中各指标可派给 $C$ 中一个距离不超过固定常数 $D$ 的盒，每盒至多 $g^{-A}$ 个。只要求对实际读到的指标和这些边界指标有此结论。各函数连续可微。

取任意两个固定位置的读数，若某一位置不属可读范围，就把下式左侧置零。允许另乘任意随机权 $W$，只依赖外部且 $\mathbb E|W|^2\le g^{-A}$。则任意固定 $m$ 都有
$$
 \boxed{\quad
  \mathbb E\left[|W|\,|\operatorname{Cov}_\alpha(F_b,F_{b'})|\right]
               \le C_m g^m e^{-\lambda' d(x_b,x_{b'})}
 \quad}                                                            \tag{3}
$$
其中 $\lambda'>0$ 固定，$\mathbb E$ 只对外部取。常数和 $g$ 的门槛与环面大小无关。取更小的 $\lambda$ 不影响假设，以下可设 $0<\lambda\le1$。相位都积分掉后，这就是作用二阶导数中另加的协方差项的界。

## 用条件振幅控制一个协方差

固定外部，省略其符号。对一组自由相位 $U\subset\mathcal C$，$\mathbb E_U$ 表示固定其余相位取条件期望。给定有界读数 $F$，记
$$
   a_i(U)=\sup_{\substack{V\subset U\setminus\{i\}\\
                     \text{固定其它相位}}}
      \operatorname{osc}_{\alpha_i}\mathbb E_V F ,
       \qquad \operatorname{osc} h=\sup_{s,t}|h(s)-h(t)| .
$$
这里 $i$ 是一个分量，允许 $V$ 为空。它控制在任一逐枚揭露顺序下，该枚揭露能造成的条件均值变化。如果 $H$ 只读 $U$ 中的集合 $J$ 及固定的外部相位，则
$$
         |\operatorname{Cov}_U(F,H)|
                \le\|H\|_\infty\sum_{i\in J}a_i(U) .                \tag{4}
$$
确实可先对这组相位作条件，再按任一顺序逐个揭露。每个差的绝对值至多是上述振幅。

对 $F_b$ 取 $J_l$ 为 $U$ 中与以 $x_b$ 为心半径 $l$ 的盒球相交的分量。将 $U\setminus J_l$ 中的角置零，给出函数 $F_b^{(l)}$，以 $F_b^{(-1)}$ 表全部自由角置零。由 (2)，
$$
      \|F_b^{(l)}-F_b^{(l-1)}\|_\infty
          \le C g^{-A}(1+l)^2 e^{-\lambda l}\qquad(l\ge0).
$$
因为新接入的各分量距中心至少 $l$，所有分量的盒互异，求和可用球外完整格点的指数尾。条件中固定的角不变。将每个差代入 (4)，有
$$
   |\operatorname{Cov}_U(F,F_b)|
       \le C g^{-A}\sum_{i\in U} e^{-\lambda d(x_b,i)/2}a_i(U).
                                                                    \tag{5}
$$
$d(x,i)$ 取到该分量内盒子的最小距离。这里不要求先将 $\Psi$ 分解为成对的相互作用。

## 消去一个相位

现在 $F=F_{b'}$。对任意 $V\subset U\setminus\{i\}$ 有
$$
       \partial_i\mathbb E_V F
          =\mathbb E_V\partial_i F
                   -\operatorname{Cov}_V(F,\partial_i\Psi).
$$
取绝对值，积分经过长度至多 $2\pi$ 的圆弧。对后一项按 (2) 和 (5) 求和，且 $a_j(V)\le a_j(U\setminus\{i\})$，故
$$
       a_i(U)\le b_i(x_{b'})
                     +\sum_{j\in U\setminus\{i\}}
                             b_{ij}a_j(U\setminus\{i\}) ,           \tag{6}
$$
其中可取 $\delta=\lambda/2$ 及固定 $A_1$ 使
$$
 \begin{aligned}
       b_i(x)&=g^{-A_1}\sum_{z\in i} e^{-\delta d(x,z)},\\
       b_{ij}&=g^{-A_1}\sum_{z\in i,z'\in j}e^{-\delta d(z,z')} .
 \end{aligned}
$$
从边界键回到对应盒最多付 $e^{\delta D}$。不论 $b_{ij}$ 多大，(6) 右侧剩余的自由相位组都严格缩小。在 (5) 中代入该递推，得到
$$
   |\operatorname{Cov}_\alpha(F_b,F_{b'})|
    \le\sum_{k\ge1}\ \sum_{i_1,\ldots,i_k\ {\rm 互异}}
      b_{i_1}(x_b)b_{i_1 i_2}\cdots b_{i_{k-1}i_k}b_{i_k}(x_{b'}).
                                                                    \tag{7}
$$
$k=1$ 时没有中间因子。特别若没有保留相位，右边为零。

## 将大分量计入概率

将 (7) 每一项按确定的有序连通点集 $i_j$ 枚举，保留它们两两不交的限制直到取完期望。置 $n_j=|i_j|$。由 Cauchy–Schwarz 及 (1)，每一项的随机指示乘 $|W|$ 平均至多
$g^{-A/2}\prod_j p_g^{n_j/2}$。展开 $b$ 的和，记一项中所有跨分量及首尾的距离和为 $D_1$，则
$$
               d(x_b,x_{b'})\le D_1+R\sum_j n_j .
$$
从指数中提出 $e^{-\delta d(x_b,x_{b'})/2}$，保留一半跨分量的指数，代价至多 $\prod_j e^{\delta R n_j/2}$。接下来可去掉互异及不交限制，只会放大非负和。对每个分量，先进点按上一出点的指数核求和，和一致有界。给定进点，含该点的大小 $n$ 连通集至多 $C_R^n$ 个，由按生成树往返至多 $2n$ 步可见。出点再有至多 $n$ 种选择。于是除提出的空间指数外只剩
$$
       C g^{-A_1-A/2}
          \sum_{k\ge1}\left(
             C g^{-A_1}\sum_{n\ge1}n\, C_R^n
                           e^{\delta R n/2}p_g^{n/2}\right)^k .
$$
此和比 $g$ 的任意幂小。证得 (3)。全程只用所有指定坏盒同时出现的概率上界，不需要独立性或外场为零时的相位混合。
