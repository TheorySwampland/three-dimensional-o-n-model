# 同时给出一批自旋和高斯报告

**研究推导，待复核。** 把[分隔集上的 Gram 阵](../continuation/ising/gram.md)与[共同报告](../onset/mode.md)放进同一个半正定矩阵。这既允许开路上有两种同时施加的限制，又给出了在指定外场下对各色协方差取平均的比较。这里每个被保留的块仍要求只用一列空间窗。

## 图与两个比较

取 $N\ge3$，$S$ 含 $d$ 个点，$D$ 由若干互不连边的块 $D_j$ 组成。$S$ 和各块内起初有任意铁磁耦合。取 $u_j\ge0$ 支于 $D_j$，$v_j\in\mathbb R^k$ 两两内积非负，$a_j\in\mathbb R^d$。令 $U=\sum_j u_j v_j^\top,\ A=UU^\top$。以 $\sigma$ 表 $S$ 上各自旋组成的 $d\times N$ 矩阵，增加作用
$$
          \sum_{i,l\in D} A_{il}s_i\cdot s_l
              +\sqrt2\sum_j (a_j^\top\sigma)\cdot s_{u_j}.
$$
第一项按有序对，包括自步。下取 $k+d\le N-1$，允许两种作用中的一种为空。

先在 $\sigma$ 也是真实自旋的零场全图上取 $a_j\ge0$。记 $V$ 为整图单轴协方差的两倍，$K$ 为单桥核在 $D$ 上的限制，只允许开路走各块内部原有的边。真空仍含全部作用，见[禁步约定](../onset/mode.md#有限图)。则
$$
 \boxed{\quad K\succeq(L^{-1}+A)^{-1},\qquad
              L=V_{DD}-V_{DS}V_{SS}^{-1}V_{SD} .\quad}              \tag{1}
$$
也可将 $\sigma$ 固定为任意给定的实矩阵，此时 $a_j$ 可以有号。$K$ 照样只保留各块内部的直接桥，真空用给定实场。置
$$
       \bar V_{il}=\frac2N \sum_{\nu=1}^N
                  \operatorname{Cov}(s_i^\nu,s_l^\nu)
                         \qquad(i,l\in D).
$$
则
$$
          \boxed{\quad K\succeq(\bar V^{-1}+A)^{-1}.\quad}           \tag{2}
$$
尤其在每点单独成块时，(2) 允许任意 $d$ 维实场。相比[只取横向色](background.md#结论)，(2) 能在 $k\ge2,d\ge1,k+d=N-1$ 时使用，但这里的协方差必须取各色的平均，块上的场也有额外的比例要求。

## 仿射 Gram 阵

引入 $k\times N$ 实报告 $Y$，按独立标准高斯为底，原来 $D$ 上的新增作用换成
$$
       \sqrt2 \sum_j b_j^\top Z s_{u_j},\qquad
            Z=\binom{Y}{\sigma},\qquad b_j=\binom{v_j}{a_j}.
$$
用 $P=ZZ^\top/2$。矩阵 $P$ 的右下块在 (1) 只固定对角为 $1/2$，在 (2) 整块固定。后一种情形可先令 $\sigma$ 的行独立，最后由连续性取限。

两种情形中 $P$ 的密度都正比于
$$
   e^{-\ell(P)}\det(P)^{(N-k-d-1)/2}\prod_j F_j(b_j^\top P b_j,0).
$$
以未固定的仿射坐标为参考，$\ell$ 包含左上块的迹和 $S$ 上作用的相反数，是仿射函数。这由对 $Z$ 所有行先取标准正态的 Gram 密度，再给定右下块的对角或全部得到。对 (2)，条件于右下块和条件于实际的 $\sigma$ 所得的 $P$ 同律，因为 $Y$ 在所有颜色上同时旋转不变。

在块 $D_j$ 上令 $F_j(x,h)=\mathbb E_j^0\exp(x z_{u_j}+\bar z_{u_j}+h z_{f_j})$，用 $z=s^1+\mathrm i s^2$，$f$ 为任意实窗，$f_j$ 为其限制。取 $x_j=b_j^\top P b_j$ 和 $h=0$，置
$$
  r_j=\partial_h\log F_j,\quad
  A_j=-\partial_x^2\log F_j,\quad D_j'=-\partial_h^2\log F_j,
                            \qquad m=\sum_j r_j b_j .
$$
由[有号方向](../continuation/ising/rank.md#带符号的内部方向)，$A_j,D_j'\ge0$ 且 $(\partial_x r_j)^2\le A_jD_j'$。因 $P$ 在所取坐标上仿射，密度负对数的 Hessian 至少为 $\sum_j A_j\nabla x_j\nabla x_j^\top$。于是[矩阵加权方差式](../continuation/ising/gram.md#一个矩阵加权的方差界)给
$$
                \min_c\mathbb E |m-c|_P^2
                               \le\mathbb E\sum_j D_j' x_j .         \tag{3}
$$
矩阵次序按[共同报告的分解](../onset/mode.md#gram-矩阵与节省)，在仿射切片中将 $P^{1/2}m'$ 写成列为 $P^{1/2} b_j (\partial_x r_j)/\sqrt{A_j}$ 的矩阵和行为 $\sqrt{A_j}\nabla x_j^\top$ 的矩阵之积。零分母作零。可在 $\operatorname{tr}P+\operatorname{tr}P^{-1}$ 的大子水平集先对势加小正二次项再取限，积分由高斯尾及有界自旋控制。若切片为单点，(3) 直接成立。

令 $\mathbf X_i=\sqrt2 s_i$，用 $Z^\top c$ 回归整列 $\mathbf X_f$。给定 $Z$ 的条件均值是 $Z^\top m$。其条件方差矩阵的迹取平均为
$$
                    N K(f,f)-2\mathbb E\sum_j D_j' x_j .
$$
这是[接到场腿和直接接合两项](../onset/mode.md#共同报告)按各色求和。平均时高斯场只在真空中收回新增作用，直接接合部分禁用两类步。由 (3)，
$$
                \frac1N\min_c\mathbb E|\mathbf X_f-Z^\top c|^2
                                               \le K(f,f).
$$
给定自旋以后 $Y$ 是 $U^\top\mathbf X$ 加独立标准噪声。在 (1) 先回归掉全部 $\sigma$ 再用 $Y$，所得左边就是 $(L^{-1}+A)^{-1}(f,f)$。在 (2)，所有自旋均值都落在固定各行 $\sigma$ 的线性张成中，因为固定这些行的正交群仍保持该律，所以先用 $\sigma$ 去均值后同一计算给 $(\bar V^{-1}+A)^{-1}(f,f)$。

## 物理逆磁核的主子阵

在 (1) 中各点单独成块，给出任意零场有限铁磁图的 $S$。使用[有限图的记号](graph.md)，若
$k(D)+|S|\le N-1$，则有
$$
          M_{DD}\succeq\operatorname{diag}_{i\in D}
                    (K_i(|u_i^*|^2)^{-1}-|u_i^*|^2-\alpha+1-\lambda_i)
                    \succ0 ,
$$
其中 $u_i^*$ 指在 $D$ 内的 Gram 分解向量，$K_i$ 为所引稿 (2) 的单次停留。事实上此处 $L^{-1}=(V^{-1})_{DD}$，只保留该次停留就给所列对角核。余量只在 $D$ 内计入分解的自步，不需要给分隔点也选择自步。
