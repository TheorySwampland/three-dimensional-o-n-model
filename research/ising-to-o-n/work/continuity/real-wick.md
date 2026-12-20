# 实向量场的协方差与配对路

考虑有限图、整数 $N\ge1$ 和各点独立的均匀单位球面自旋 $s_i\in\mathbb R^N$，$N=1$ 取均匀符号。给定作用
$$
  \sum_{i<j}s_i^\top L_{ij}s_j-\sum_i s_i^\top B_i s_i+\sum_i h_i^\top s_i,
     \qquad L_{ji}=L_{ij}^\top,\quad
          \|L_{ij}\|_{\rm op}\le J_{ij},\quad B_i=B_i^\top\succeq0 .
$$
$J$ 对称非负，$J,L$ 的对角块取零。所有矩阵和场均为实，不要求各 $h_i$ 落在同一真子空间。记配分为 $Z$，用 $\langle\cdot\rangle$ 表示相应期望。

## 被标记的一条路

按指数级数展开边、二次项和场，用球面矩把各点的 $2k$ 条腿两两配对，每个配对的分母为
$N(N+2)\cdots(N+2k-2)$。另加两个有编号的单腿，在 $i,j$ 各一个。只保留这两腿经配对及普通边彼此相接的项。其间的路可以在原图重复经过同一点，但不许使用场腿或二次项。路上每个边副本改用标量 $J$，不计颜色因子。其余部分完全照原模型收缩。总和除以 $Z$，记为 $K^\circ_{ij}$。此定义允许 $i=j$，包括两腿直接配对。它逐项绝对收敛，例如逐坐标取模后可用各系数绝对值与只含正坐标的球面积分控制。

有
$$
 \boxed{\qquad
         \|\operatorname{Cov}(s_i,s_j)\|_{\rm op}\le K^\circ_{ij}.
       \qquad}                                                       \tag{1}
$$
通常的铁磁图 $L_{ij}=J_{ij}I,\ B_i=0$ 中，$U_{ij}=N K^\circ_{ij}$ 正是插入 $s_i\cdot s_j$ 且两腿相连的归一化权。取 $N=2$ 即[圆周估计 (3)](../embedding/association/probe-root.md#任意有限铁磁-xy-图)。即便一般矩阵会使若干项为负，(1) 仍保证 $K^\circ_{ij}\ge0$。若在每个点有一根单位轴 $e_i$ 满足 $B_i e_i=0,\ e_i\perp h_i$ 及 $L_{ij} e_j=J_{ij}e_i$（含反向），则 $K^\circ_{ij}=\langle(e_i\cdot s_i)(e_j\cdot s_j)\rangle$。此时 (1) 取等，与[留一根轴](last-axis.md)一致。

## 一个相位

用[张量 Wick 比较](../dimer-hit/color-wick.md)的实矩阵版本。取 $d=N,\ C_0=I,\ D=I/\sqrt2$。先核对其中的相位条件。给定 $v\in\mathbb C^N$，要取对称收缩 $\Omega$ 使
$$
              \Omega\bar v=v,\qquad \|(I+\Omega)/2\|_{\rm HS}\le1 .
$$
若 $\operatorname{Re}v=0$，取 $-I$ 即可。否则取
$$
   u=\frac{\operatorname{Re}v}{|\operatorname{Re}v|},\quad
   z=u^\top v,\quad
   \Omega=-I+(1+z/\bar z)uu^\top .
$$
在实向量 $u$ 的方向，$\Omega$ 的特征值为 $z/\bar z$，在其正交补上 $v$ 的分量纯虚，特征值 $-1$ 正好换号。故第一个条件成立。第二个只需 $|1+z/\bar z|\le2$。这一步对维数没有奇偶要求。

具体写出所用比较。设 $H_{a\ell}$ 是实 $N$ 阶矩阵，$A_{a\ell}\ge\|H_{a\ell}\|_{\rm op}$，记 $C=AA^\top$。令 $g_\ell$ 为独立标准实 $N$ 维高斯，置
$$
   X_a=2^{-1/2}\sum_\ell H_{a\ell}g_\ell,\quad
   F_S(b)=\mathbb E\prod_{a\notin S}|X_a+b_a|^2,\qquad F=F_\varnothing .
$$
把 $g$ 换成标准圆复高斯变量 $\zeta$，在张量积多项式上先作用 $\exp(\sum_{\ell,k}\partial_{\zeta_{\ell k}}^2/2)$ 再取复高斯范数平方，得到的正是 $F_S$。事实上两份因子内部的配对来自各自的指数，跨两份的配对来自圆复高斯积分，三类边的协方差都是单位阵，这就是实高斯 Wick 公式。将 $H_{a\ell}$ 写成 $A_{a\ell}$ 乘一个收缩，张量比较给出
$$
  F\,|\partial_d\partial_e\log F|
     \le 2\sum_{a,b'} |d_a|\,|e_{b'}|
          \sum_{\gamma:a\to b'} C_\gamma F_{V(\gamma)} .              \tag{2}
$$
方向 $d,e$ 是实向量表，$F>0$。$\gamma$ 走互异的槽，$C_\gamma$ 为边的乘积，删去的 $V(\gamma)$ 包括两端。两端相同只取长度零。

## 由实高斯回到球面

在自旋作用中暂以 $x_i=R_i s_i$ 代替 $s_i$，独立半径平方的 Gamma 形状为 $m+N/2$，率为 $m$，其中 $m$ 为充分大的正整数。等价地，使用 Lebesgue 测度和权重 $\prod_i |x_i|^{2m}e^{-m|x_i|^2}$，再乘原作用的指数。记
$$
   M=\operatorname{diag}(mI+B_i),\quad
   G=(M-L/2)^{-1},\qquad C=(mI-J/2)^{-1}.
$$
有分解 $G=HH^\top,\ C=AA^\top$ 且逐块 $\|H_{i\ell}\|_{\rm op}\le A_{i\ell}$。确实取
$$
   H=M^{-1/2}\big(I-M^{-1/2} L M^{-1/2}/2\big)^{-1/2},\qquad
   A=m^{-1/2}(I-J/(2m))^{-1/2}.
$$
由开方级数逐项比较即可，特别地 $\|G_{ij}\|_{\rm op}\le C_{ij}$。

每点取 $m$ 个槽，$\pi(a)$ 为槽所在点。用 $H,A$ 的对应块行重复 $m$ 次应用 (2)，即槽权 $C^\#_{ab}=C_{\pi(a)\pi(b)}$。完成平方，新的配分为
$$
          Z_m(h)=c_m e^{h^\top G h/4}F(b),\qquad
                       b_a=(Gh)_{\pi(a)}/2 ,
$$
$c_m>0$ 与 $h$ 无关。于是沿 $h_i,h_j$ 各一单位方向的对数混合导数绝对值不超过
$$
     \frac{C_{ij}}2+\frac1{2F}
        \sum_{a,b'} C_{i,\pi(a)}C_{\pi(b'),j}
                      \sum_{\gamma:a\to b'} C^\#_\gamma F_{V(\gamma)} .
                                                                      \tag{3}
$$

**识别标记路。** (3) 正好是半径随机版的 $K^\circ_{ij}$。可直接给每槽加变量 $t_a$，在高斯积分中将全部平方改成
$\exp(\sum_a t_a |x_{\pi(a)}|^2)$ 后取 $[\prod_a t_a]$。记 $T$ 为点对角阵，$T_{ii}=\sum_{\pi(a)=i}t_a$。为只读标记路，给两个端点引入一个形式标量源 $\rho$。两枚 $\rho$ 腿只能互连，经过普通边时用 $J$，不得经过 $B$，但遇到 $T$ 插入时仍照常经过。配对其余部分的维数不变。因此标记给原高斯生成函数附加的二次系数为
$$
           \tfrac14 \rho^\top(mI-J/2-T)^{-1}\rho .
$$
这只是从两个端点出发的开路级数，可对 $J/2+T$ 作几何展开。每次经过高斯配对给 $1/(2m)$，普通边给 $J$，二次插入给 $2T$，二次型的两个端点有因子 $1/2$。未标记部分仍用 $N$ 维高斯及原矩阵作用。故没有增加任何闭圈的迹。对 $\rho_i,\rho_j$ 求导并取上述系数，再除以无标记配分。常数矩阵项为 $C_{ij}/2$。其余项来自
$$
        (mI-J/2-T)^{-1}=C+CTC+CTCTC+\cdots.
$$
平方自由取系数迫使沿途所用的槽各异，未用槽给 $F_{V(\gamma)}$，逐项得到 (3)。

最后 $R_i^2$ 依概率趋于一。固定图中，将普通边和二次项的每个坐标取模，以足够大的标量支配原坐标和被标记的边权，再求和，可用正正交象限内的球面坐标绝对值展开控制。具体地，每组配对的矩阵收缩至多按每条边矩阵元的绝对值上界、每条腿 $N$ 种标记求和，因而可由统一取单个坐标、放大每个系数至多固定 $N$ 次幂后的偶矩展开控制。总和至多
$C_1(1+\sum_i R_i^2)\exp(C_2\sum_i R_i^2)$。在充分大的 $m$ 上此界的二阶矩一致有界。无标记积分、二次导数及带路积分均传到单位半径，证明 (1)。

## 反射图和二阶球谐

以下取 $N\ge2$，$L_{ij}=J_{ij}I,\ B_i=0,\ h_i=0$。设图由两份互为反射的有限图沿公共顶点集 $S$ 粘合，两半内点间没有跨边，允许任意铁磁的面内边。记反射为 $\theta$。在同一侧的内点 $x,y$ 插入 $s_x\cdot s_y$，按实向量配对展开。两外腿必彼此相连。用 $P_{xy}(S)$ 记连路访问 $S$ 的总权除以原配分，故总质量的分母不含插入，$P_{xy}(S)\le\langle s_x\cdot s_y\rangle$。当 $x=y$ 时它是普通根闭迹的触面概率。

写 $A:B=\operatorname{tr}(A^\top B)$，并置
$$
    D(x,y)=\tfrac12(s_x s_y^\top+s_y s_x^\top)
                               -\tfrac1N(s_x\cdot s_y)I .
$$
有
$$
 \boxed{\begin{aligned}
    P_{xy}(S)^2
        &\le \frac N{N-1}\langle D(x,y):D(\theta x,\theta y)\rangle,\\
    P_{xx}(S)^2
        &\le \frac{N\langle(s_x\cdot s_{\theta x})^2\rangle-1}{N-1}.
 \end{aligned}}                                                       \tag{4}
$$
更一般地，给定非负向量 $f,g'$，第一行两边的 $P,D$ 可同时按权重 $f_x g'_y$ 在同侧求和后再平方或收缩，右侧第二个 $D$ 用镜像组合。特别是 $N=2$ 时第二行恰为[二荷关联](../embedding/association/probe-root.md#反射图)。

给定 $S$ 上的自旋，以 $\mu$ 表示左侧条件律。记 $M=\mu(s_x s_y^\top)$，$g=\operatorname{tr}M$。取单位向量 $e$ 平行于 $\mu(s_x)$，零均值时任选。对 $e^\perp$ 内每个单位 $v$，(1) 给 $v^\top M v\le U_{xy}/N$。在正交基上求和，
$$
  g-U_{xy}\le
    \frac{N}{N-1}\big(ee^\top-I/N\big):\mu D(x,y)
          \le\sqrt{\frac N{N-1}}\,\|\mu D(x,y)\|_{\rm HS}.             \tag{5}
$$
平均左边正好给 $P_{xy}(S)$，因在条件模型中排除外场腿就是排除触面。余图仍照原配分平均。条件独立和反射给出
$\mathbb E\|\mu D(x,y)\|_{\rm HS}^2=\langle D(x,y):D(\theta x,\theta y)\rangle$，即得 (4)。对乘积权的版本，以 $\sum f_x s_x,\sum g'_y s_y$ 代替两支自旋，以第一支之条件均值选择 $e$，逐项使用 (1) 后按相同乘积权求和即可。


此外对全部 $N\ge1$，在前述反射图上，
$$
       0\le P_{xy}(S)\le \langle s_x\cdot s_{\theta y}\rangle .        \tag{6}
$$
确实，取迹给
$g-U_{xy}\le\mu(s_x)\cdot\mu(s_y)$，再用条件独立即可。等价地，反射图上从 $x$ 到 $y$ 的普通配对路中，完全不碰镜面的部分至少为同侧与反侧二点之差。这一方向不需要假设任意两条键正关联。
