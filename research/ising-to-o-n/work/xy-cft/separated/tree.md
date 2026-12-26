# 两份和差变量给出的全阶连通磁矩界

**研究推导，待复核。** 先取有限零场铁磁 XY 图。标签 $1,\ldots,n$ 的位置 $x_i$ 可任意重复，$X_i=s^{1+y_i}_{x_i}$，$y_i=0,1$，$G_{ij}=E[s_{x_i}^1s_{x_j}^1]$。以 $\kappa$ 表联合累积量。奇阶或 $\sum y_i$ 奇时由对称性为零。下面 $n=2m\ge2$，$\sum y_i$ 偶。给任意位向量 $\eta$，写
$$
       W_\eta=\sum_{\pi}\prod_{ij\in\pi}G_{ij},
$$
只对所有边满足 $\eta_i=\eta_j$ 的完美配对求和。$\oplus$ 表逐位模二加。则对**每个** $\sum_i\eta_i$ 为偶数的 $\eta$，
$$
 \boxed{\quad
 |\kappa(X_1,\ldots,X_n)|
       \le C^n m!\,W_\eta .
 \quad}                                                           \tag{1}
$$
配对只按给定的位分组，不要求边端实际自旋坐标相同。选取 $\eta$ 在一个指定的偶数标签子集及其补集中各有奇数个一时，(1) 迫使至少两根跨端。下面还会使许多嵌套子集同时得到增益。

## 先指定符号，再作两份配对

取两独立副本，设
$$
       Y_i=X_i^{(1)}+(-1)^{\eta_i} X_i^{(2)} .
$$
对任一非空标签集 $B$，以 $W_\eta(B)$ 表限制到 $B$ 的同一配对和。要证
$$
      \left|E\prod_{i\in B}Y_i\right|
              \le 2^{|B|} W_\eta(B) .
                                                                    \tag{2}
$$
这一步不要求 $\eta$ 在 $B$ 中有偶数个一。

将两副本角写为 $a+b,a-b$，$a,b$ 用独立 Haar 角积分。每边权展开
$$
       e^{2J_{uv}\cos(a_u-a_v)\cos(b_u-b_v)}
$$
的通常幂级数。设边重数为 $\nu$，$w_\nu=Z^{-2}\prod_e(2J_e)^{\nu_e}/\nu_e!$。写
$$
 I_\tau(\nu)=
    \int \prod_{e=uv}\cos(a_u-a_v)^{\nu_e}
        \prod_{i\in B}f_{\tau_i}(a_{x_i})\,da,
       \qquad f_0=\cos,\quad f_1=\sin ,
$$
$\tau$ 是 $B$ 上的一组位。和差变量逐项是
$$
          Y_i=\pm 2 f_{\eta_i\oplus y_i}(a_{x_i})
                            f_{\eta_i}(b_{x_i}) .
$$
故只需控制 $\sum_\nu w_\nu I_{\eta\oplus y}(\nu) I_\eta(\nu)$。

对给定 $\nu$，有非负数 $c_M(\nu)$ 使
$$
       I_\tau(\nu)=
          \sum_M c_M(\nu)\mathbf1\{\tau_i=\tau_j,\ ij\in M\} .       \tag{3}
$$
$M$ 为 $B$ 的完美配对。确实，把每枚余弦边展开为两个坐标自旋乘积之和，所得每个半边带一个坐标。若某点总度含外腿为奇则为零。否则用单位圆的均匀角矩
$$
   \int \prod_{j=1}^{2d}s^{a_j}\,ds
       =\frac1{2^d d!}\sum_P\prod_{ij\in P}\delta_{a_i a_j}.
$$
此式由标准二维高斯的径向分解即得。每点配对后，闭路独立贡献二，开路两端必须同色，余下的权与 $\tau$ 无关。把所有给定开路端点配对的权相加即为 $c_M$。这个表示也适用于同一点的重复外腿。

现把 $\eta_i=0$ 的标签放第一副本，$\eta_i=1$ 的放第二副本，全部改取第一实坐标。则
$$
 \begin{split}
 &E\!\!\prod_{i\in B:\eta_i=0}s^1_{x_i}\,
  E\!\!\prod_{i\in B:\eta_i=1}s^1_{x_i}\\
 &\hspace{10mm}=\sum_\nu w_\nu\sum_{\delta\in\{0,1\}^B}
                   (-1)^{|\delta|+\eta\cdot\delta} I_\delta(\nu)^2 .
 \end{split}                                                       \tag{4}
$$
因为 $\cos(a+(-1)^{\eta_i} b)=\cos a\cos b-(-1)^{\eta_i}\sin a\sin b$。代入 (3)，固定两张配对 $M,M'$。保留的 $\delta$ 在 $M\cup M'$ 每个连通分量 $A$ 上为常数，$|A|$ 必为偶数。所以 (4) 中两配对权的乘数为
$$
                       \prod_A (1+(-1)^{\sum_{i\in A}\eta_i}) .
$$
这是非负数。当 $I_{\eta\oplus y}(\nu) I_\eta(\nu)$ 中同样的配对权出现时，只看第二张配对 $M'$。它的每条边两端均有相同的 $\eta$，故每个 $A$ 中 $\eta$ 总数为偶，乘数至少为一。无须 $\eta$ 在第一张配对上也守恒。于是
$$
    \sum_\nu w_\nu I_{\eta\oplus y}(\nu) I_\eta(\nu)\le
      E\!\!\prod_{i\in B:\eta_i=0}s^1_{x_i}\,
      E\!\!\prod_{i\in B:\eta_i=1}s^1_{x_i}
       \le W_\eta(B)
$$
末步用[同色 Wick 界](../../os/cluster.md#分量不等式)。这就证明了 (2)。

## 在连通矩中使用

由两副本独立和 $\sum_i\eta_i$ 偶，
$$
         \kappa(Y_1,\ldots,Y_n)=2\kappa(X_1,\ldots,X_n).
$$
左侧按集合分划 $\mathcal P$ 展开，取绝对值，代入 (2)，只需控制
$$
 \sum_{\mathcal P} (|\mathcal P|-1)!\prod_{B\in\mathcal P} W_\eta(B)
       =W_\eta\sum_{r=1}^m (r-1)!
                                  \left\{\begin{matrix}m\\r\end{matrix}\right\}
       \le 2^{m-1}m!\,W_\eta .
$$
等号由先固定整张配对再分组其 $m$ 条边得到。末式将各块排序，用 $m$ 条边的排列及相邻处是否切开计数。得到 (1)。每个点可以先乘任意非负单位，$G_{ij}$ 相应乘两端的单位。对实坐标磁窗 $X_i=\sum_x p_i(x)s_x^{1+y_i}$，只须在 (1) 中用
$$
                 G_{ij}=\sum_{x,z}|p_i(x)p_j(z)|G(x,z).
$$
这是因为先对标签位置按绝对权求和，每条配对边独立积分。由同样步骤，(1) 可在自由耗尽及任何磁矩收敛列上取极限。

## 所有尺度同时过割

任取正数 $d_{ij}$ 使 $G_{ij}\le d_{ij}^{-2\Delta}$，$\Delta>0$。不要求三角不等式。以 $d_{ij}$ 为边长取最小生成树 $T$，令 $d_*=\max_{ij\in T}d_{ij}$。则
$$
 \boxed{\quad
 |\kappa(X_1,\ldots,X_n)|\le
          C^n n!\, d_*^{-\Delta}\prod_{ij\in T} d_{ij}^{-\Delta}.
 \quad}                                                           \tag{5}
$$
等价地，对任意正的二点上盖 $H_{ij}$ 取最大乘积生成树，右端为
$C^n n!\sqrt{(\min_T H_{ij})\prod_T H_{ij}}$。上盖有零时可由正数逼近。

事实上，由齐次性可设所有 $d_{ij}\ge1$。设 $L_\tau$ 是 $\tau$ 同类配对的最小 $\sum_{ij}\log d_{ij}$，只取偶位向量。则
$$
           W_\tau\le (2m-1)!!\,e^{-2\Delta L_\tau}.
$$
对全部偶位向量均匀取 (1) 的几何平均，只需证
$$
        E_\eta L_\eta\ge
            \tfrac12\left(\log d_*+\sum_{ij\in T}\log d_{ij}\right).
$$
固定 $1\le t<d_*$，以 $d_{ij}\le t$ 连边，写 $c(t)$ 为连通分量数。每个分量 $A$ 都是非空真子集。在任一 $\eta$ 同类配对中，若 $|A|$ 为奇则至少一腿外出。若 $|A|$ 为偶，$\sum_{i\in A}\eta_i$ 以概率 $1/2$ 为奇，此时两种位值各有奇数条腿，至少两腿外出。因此即使配对依赖 $\eta$，每个 $A$ 的外出腿数期望仍至少一。跨分量的边长都大于 $t$，故长于 $t$ 的配对边数期望至少 $c(t)/2$。按 $dt/t$ 积分。树中长于 $t$ 的边恰有 $c(t)-1$ 条，因而
$$
      \int_1^{d_*} c(t)\,\frac{dt}{t}
                   =\log d_*+\sum_{ij\in T}\log d_{ij}.
$$
这给所需估计。最后 $m!(2m-1)!!=2^{-m}n!$，得 (5)。

以三维幂律协方差 $|x-z|^{-2\Delta}$ 为例。对单位总变差有界、公共半径 $h$、绝对密度至多 $C h^{-3}$ 的磁窗，取 $d_{ij}\asymp |x_i-x_j|\vee h$。则 $d_*$ 至少是整团直径与 $h$ 的较大者乘 $c/n$。故由 (5) 得
$$
   |\kappa(X_1,\ldots,X_n)|\le
      C_\Delta^n n!\,(\operatorname{diam}\{x_i\}\vee h)^{-\Delta}
                       \prod_{ij\in T}(|x_i-x_j|\vee h)^{-\Delta},
                                                                    \tag{6}
$$
这里常数也依赖给定窗界，$0<2\Delta<3$。对互异点分离核可令 $h\downarrow0$。无须柱曲率、球壳分隔或真场转移紧性。

## 能够指定的额外过割

对某一个非空真偶子集 $A$，可以将 $\eta$ 限在 $\sum_{i\in A}\eta_i$ 奇的偶位向量中。如此 $A$ 及其补集在每张配对中均至少有两腿外出。对任一非空真子集 $B$，只要 $B\ne A,A^c$，其在 $\mathbb F_2$ 上的指示向量不在常数向量与 $\mathbf1_A$ 的张成空间内，故位和在 $B$ 上仍均匀。于是 (5) 的证明对其余所有分量原样有效。当 $A$ 本身在 $t_0<t<t_1$ 始终是连通分量时，(5) 还可乘 $(t_0/t_1)^\Delta$，补集也始终是连通分量时可乘 $(t_0/t_1)^{2\Delta}$。

## 二值自旋

零场铁磁 Ising 同样有 (1) 与 (5)。取两份独立自旋 $\sigma,\sigma'$，给定 $E=\{x:\sigma_x=\sigma'_x\}$。则 $\sigma$ 在 $E,E^c$ 上为独立的加倍耦合 Ising 自旋。于是
$$
 E\prod_{i\in B}\frac{\sigma_{x_i}+(-1)^{\eta_i}\sigma'_{x_i}}2
   = E\!\left[\prod_{i\in B}\sigma_{x_i}
      \,\mathbf1\{x_i\in E\ \Longleftrightarrow\
                                 \eta_i=0\text{ 对所有 }i\in B\}\right].
$$
按 $E$ 条件化，磁词期望非负。令 $P(\eta)$ 表示右端。分副本取值的同一矩为
$$
 E\prod_{i\in B:\eta_i=0}\sigma_{x_i}\,
 E\prod_{i\in B:\eta_i=1}\sigma_{x_i}
       =\sum_{\delta\in\{0,1\}^B}(-1)^{\delta\cdot\eta}P(\delta).
$$
要看此和支配 $P(\eta)$，可将每个条件 Ising 图按边的双曲正弦余弦展开，或直接用两副本幂级数。具体地，把两份边权逐边按总重数 $\nu_e$ 展开。在 $\sigma'_x=(-1)^{b_x}\sigma_x$ 下，每个重数正的边要求两端 $b_x$ 相等，且各点边度与外腿数之和为偶。故固定 $\nu$ 后，$\delta_i=b_{x_i}$ 正好在每个有边连通分量及孤立点上取相同值，各值有相同的非负权，且每个分量含偶数个标签。对每个带标签分量求和仍给 (4) 中的非负乘数，$\delta=\eta$ 可出现时该乘数至少一。得到 (2)，后续累积量和树的证明不变。一般 $O(N)$ 还需要替代 (3)–(4) 的同类比较。
