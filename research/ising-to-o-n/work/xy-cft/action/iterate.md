# 反复换向把两片记录的体积因子降到对数

**原格定理，研究推导待复核。** 三维自由 XY 的 $\beta_\chi$，用[整数角动量记录](flow.md)。把两片间的开迹换向用在每一个量子矩阵元上，迭代以后取对角，得到乘积概率表的正和与可估计的余项。结论涉及全部经典记录的信息，不需要压强条件。

## 结论

取任意两个不交的非空有限点集 $A,B$。以 $G$ 为等时磁二点矩阵，$K=G_{AB}$，令
$$
  V=2+|A|+|B|,\qquad
  b=\|K\|_{\rm HS}^2,\qquad
  D=\sqrt{\|G_{AA}\|\,\|G_{BB}\|}\,\|K\|_{\rm HS}.
$$
$\|\cdot\|$ 为欧氏算子范数。若 $D\le V^{-\gamma}$，$\gamma>0$ 任意固定，则
$$
     \boxed{\qquad
         I(n_A:n_B)\le C_\gamma D^2\log(eV/D).
             \qquad}                                                 \tag{1}
$$
$K=0$ 时右端作零。若 $D$ 只知小于充分小的绝对常数，不带幂次前提，另有绝对常数 $c,C>0$ 使
$$
           I(n_A:n_B)\le C D^2\log(eV/D)+ C V e^{-c/D}.              \tag{2}
$$
这里没有先前记录。一般先前记录后的有限次展开见下文。

例如两条距离至少 $cR$ 的直带，长度至多 $C R$，宽度至多 $C R^\alpha$，均可转动及取任意子集。取[严格磁幂](../../large-charge/magneticpower.md)的 $0<\eta<1/2$。有
$$
       I(n_A:n_B)\le
             C_\alpha R^{-2[\eta-(2-\eta)\alpha]}\log(2R),
                \qquad 0\le\alpha<\frac{\eta}{2-\eta}.               \tag{3}
$$
事实上 $b\le C R^{-2(\eta-\alpha)}$。两份内部算子范数按行和至多为 $C R^{\alpha(1-\eta)}$，因以每点为中心，半径 $s\ge1$ 的圆盘内点数至多为 $C\min(s^2,s R^\alpha)$，可按二进环求和。代入 (1) 并用小 $D$ 时 $D^2\log(eV/D)$ 的单调性即可。若两组中一组含任意固定个点，另一组含 $O(R^2)$ 个点，则上界 $b=O(R^{-2\eta})$ 虽小，内部行和可能使 $D$ 不小。本页没有取得一般的点到整面小量。

## 对全部矩阵元作换向

在其余点可给定任意[角动量记录](flow.md#同一张图上的和差定向) $g$，记条件约化矩阵为 $M=\rho^g_{AB}$，$P=\rho^g_A\otimes\rho^g_B$。这一节写 $k_{ij}=k_{ij}(g)$。以 $L_i$、$R_i$ 分别表示矩阵左乘、右乘 $z_i$，$\bar L_i,\bar R_i$ 用 $\bar z_i$ 替代。它们在角动量基上仅为矩阵元的置换，彼此对易。置
$$
 \mathcal U=\sum_{i\in A,j\in B} k_{ij}
      [(L_i+R_i)(\bar L_j+\bar R_j)+(\bar L_i+\bar R_i)(L_j+R_j)].
$$
以 $\preceq$ **只表示逐矩阵元比较**。则
$$
    M\preceq P+\mathcal U M,\qquad
    M\preceq\sum_{l=0}^{N-1}\mathcal U^lP+\mathcal U^N M
                    \qquad(N\ge1).                                  \tag{4}
$$
事实上用[跨片开迹的反向](flow.md#撤去跨片开迹)，第一张图在 $A,B$ 上取任意固定的上、下标 $v,w$，指定的散度为上点 $v$、下点 $-w$。第二张图上、下标都取 $x$ 并求和。差方向仍在四组端点外配平。没有跨片开迹时，反转所有两端均在 $A^\pm$ 的迹，将两份上标中的 $A$ 部分互换，下标也如此。对 $x$ 求和并放开限制得 $P_{v,w}$。

若有跨片开迹，按无向编号选一条。若从 $i^+$ 出发，反向后第一份的上标在 $i$ 处减一，得到左乘 $z_i$ 的读数。若从 $i^-$ 出发，下标在 $i$ 处加一，得到右乘 $z_i$ 的读数。在终点用相反的平移。第二份求和后只剩 $k_{ij}$。反向可逆，故按端点和方向求和给第一式。迭代时 $\mathcal U$ 保持非负矩阵元，遂得第二式。这里各项仍为迹类。由[有限表收敛](flow.md#真平面)，(4) 对无限自由平面的条件矩阵也成立。

令 $Z=\sum_{i,j} k_{ij} z_i\bar z_j$，则对 $Q=M,P$，
$$
              \operatorname{Tr}\mathcal U^l Q
                        =4^l\operatorname{Tr}[Q(Z+\bar Z)^l].
                                                                    \tag{5}
$$
这是因为取迹后所有右乘算子可移至左侧，其余算子均为自旋乘法。特别 $\operatorname{Tr}\mathcal U P=0$，由两边各自的旋转不变性。这也可由条件态位于固定总角动量扇区，再取局部偏迹看出。

## 幂次上界

现在先前记录为空。于是 $k_{ij}=G(i,j)$。对每个 $l\ge1$，
$$
       0\le\operatorname{Tr}\mathcal U^l Q
                      \le [C l(D+b)]^l,\qquad Q=M,P.                \tag{6}
$$
事实上 $|Z|^{2l}$ 的磁单项式系数非负。按[复 Wick 上界](../../loop/overlap.md#极点以内)，其期望由圆复高斯向量 $u=(u_A,u_B)$ 的相同矩控制，协方差为 $G$ 或 $\operatorname{diag}(G_{AA},G_{BB})$。高斯读数为 $u_B^* K^\top u_A$，均值为 $b$ 或零。它中心化后的 $2l$ 阶范数至多 $C l D$。具体地，写 $u_A=C_A v,\ u_B=C_B v$，$v$ 为标准圆高斯，复二次型的矩阵 $C_B^* K^\top C_A$ 的 Hilbert–Schmidt 范数至多 $D$。对厄米实部和虚部分别对角化，所得中心化变量为
$\sum \lambda_r(|v_r|^2-1)$，$\sum\lambda_r^2\le D^2$。在 $|s|\le1/(2D)$ 处其矩母函数至多为 $\exp(2s^2 D^2)$，用每一项的指数分布即得。故该 $2l$ 阶范数界成立。由 (5) 和 Hölder 得 (6)。

## 给乘积项加标号

回到任意先前记录。记 $p$ 为 $M$ 的对角概率表，
$$
    b_l=\operatorname{Tr}\mathcal U^lP,\quad
    r_N=\operatorname{Tr}\mathcal U^N M,\quad
    B_0=\sum_{l=1}^{N-1}b_l+r_N.
$$
在 (4) 的对角上，每个 $\mathcal U^lP$ 是至多 $(8V^2)^l$ 个非负乘积表之和。确实每个移位词都分别对 $A,B$ 的左、右标号平移，再取对角。对角数非负是因为各原矩阵元非负，不需每个移位词给半正定矩阵。给每个词一个标号 $\lambda$，余项 $\mathcal U^N M$ 的对角表单独用一个标号。记这些表为 $q_\lambda$，$q=\sum q_\lambda$，有 $p\le q$，$\sum q=1+B_0$。

取联合律 $p_\lambda=p q_\lambda/q$，零分母处略去。它相对 $q_\lambda/(1+B_0)$ 的散度为 $D(p\Vert q/(1+B_0))\le\log(1+B_0)$。在这份联合律下，令 $u_l$ 为第 $l$ 组的总概率，$u_N$ 为余项概率，故 $u_l\le b_l,\ u_N\le r_N$。链式公式给
$$
 I_p(n_A:n_B)\le H(\lambda)+\log(1+B_0)
                         + u_N H(n_A\mid\text{余项}).               \tag{7}
$$
事实上先在互信息一端添加标号。给定标号后每个非余项的条件互信息至多为相对该标号归一乘积表的散度。按标号概率加权求和由上述联合散度控制。余项上只估单侧熵。

有
$$
   H(\lambda)\le
       \sum_{l=1}^N H_2(u_l)+
                     \sum_{l=1}^{N-1} l u_l\log(8V^2),
$$
因为组号可由 $N$ 个指示给出。对余项以各点 $e^{-|n_i|}$ 归一后的乘积作参考，Cauchy 给出
$$
    u_N H(n_A\mid\text{余项})\le C V u_N
              +\sqrt{u_N}\sum_{i\in A}(\mathbb E_p n_i^2)^{1/2}.
                                                                    \tag{8}
$$
(4)、(5)、(7)、(8) 均不要求先前记录与两端有间隙。

## 选择迭代次数

无先前记录时，[单点角动量尾](volume.md#任意短边界)给 (8) 的上界 $C V\sqrt{u_N}$。$0<D\ll1$ 时，$b\le D^2$，取足够小的固定 $c_0>0$，
$N=\lfloor c_0/D\rfloor$。由 (6)，$r_N\le e^{-c/D}$。又 $b_1=0$，在 $2\le l<N$ 可取
$$
                 b_l\le C D^2 l^2 4^{-l}.
$$
代入 (7)、(8)，用 $H_2(s)\le s\log(e/s)$，得到 (2)，指数常数可适当减小。若有 $D\le V^{-\gamma}$，则 $V\le D^{-1/\gamma}$，指数项吸收到 (1)。余下有界 $V$ 且 $D$ 有固定正下界的情形由单点熵界即可。$D=0$ 时 (4) 的对角直接给出独立。

比较 (4) 并未把逐矩阵元支配当作算子序。在 (7) 中出现乘积概率表依赖于取角动量对角的步骤。尚不能用 (7) 直接估计完整量子因子的互信息。
