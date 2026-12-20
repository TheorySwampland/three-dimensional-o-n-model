# 二点裁剪后的远场谱

取任意有限零场铁磁单位球面模型，分量数 $N\ge2$。记 $X$ 为第一坐标。固定不同两点 $i,j$ 和与两点不交的非负场列 $D$，在场 $tD$ 下写
$$
   M(t)=\langle X_i+X_j\rangle_{tD},\qquad
   c(t)=\langle X_i X_j\rangle_{tD},\qquad t\ge0 .
$$
这里只需要实源的前两个次数，分别在两个点把指数裁剪为一次因子。这样在[三元矩阵束](../dimer-hit/cubic/pencil-cumulant.md)中，局部块严格为二阶，并能从固定中心的一条键直接得到谱的定向偏差。

## 有限图的二阶表示

存在 $\ell^2$ 中一个趋于零的实数列 $(g_n)$，以及实二维列 $v_n$，$\sum_n \|v_n\|^2<\infty$。允许有限列及零值。令
$$
 \begin{aligned}
    J&=\begin{pmatrix}\sqrt{c(0)}&0\\0&-\sqrt{c(0)}\end{pmatrix},\\
    P_t&=J-\sum_n\frac{t^2 g_n}{1+t^2g_n^2} v_n v_n^{\mathsf T},\qquad
    Q_t=\sum_n\frac{t}{1+t^2g_n^2} v_n v_n^{\mathsf T}.
 \end{aligned}
$$
则
$$
 \boxed{\begin{aligned}
    &\operatorname{Tr}P_t=0,\quad \operatorname{Tr}Q_t=M(t),\quad
       Q_t\succeq0,\quad\operatorname{Tr}(P_t Q_t)=0,\\
    &c(t)=\tfrac12\operatorname{Tr}(P_t^2)+\det Q_t .
 \end{aligned}}                                                       \tag{1}
$$
特别有
$$
      \sqrt{c(0)}-\sqrt{c(t)}
              \le\sum_n\frac{t^2 g_n}{1+t^2 g_n^2}\,(v_n)_1^2.          \tag{2}
$$
因为 $\tfrac12\operatorname{Tr}(P_t^2)\ge (P_t)_{11}^2$。对每个 $g>0$，$g_n=g$ 和 $g_n=-g$ 两组上的 $\|v_n\|^2$ 之和相同，由 $\operatorname{Tr}P_t=0$ 的极点留数可知。

### 裁剪和取极限

保留两个变量 $x,y$，目标为
$$
     F(x,y)=\mathbb E_0[(1+\mathrm i x X_i)(1+\mathrm i x X_j)
                                     \exp(\mathrm i y X_D)] .
$$
先把 $i,j$ 的变量分开，使用[锥管多项式逼近](../continuity/cone-source.md)。该实稳定逼近可同时将全部时间变量反号，因为各非零单项式的总次数为偶数。令其它点的变量为 $yD_k$，允许实边界特化为零。在两个局部变量上分别截留到一次再等同为 $x$。截留保持实稳定性。确实，若 $f$ 是其中一个变量的多项式，其余变量取上半平面值，且 $f(0)\ne0$，则 $f'(0)/f(0)$ 的虚部非正。于是 $f(0)+z f'(0)$ 在 $\operatorname{Im}z>0$ 不消失。这里实点特化的多项式在其它上半平面变量处非零，由 Hurwitz 及整个常数项非零得出。

所得实稳定多项式 $F_m(x,y)$ 在零点归一，复紧集上收敛到 $F$。将其按总次数齐次化。沿 $(1,1,0)$ 双曲，因为最高齐次部分实稳定且在正正交象限不消失，而实变量沿 $(1,1)$ 同时平移时只有实根。按[三元 Lax 定理](https://arxiv.org/abs/math/0304104)，存在实对称矩阵 $B,C$ 使
$$
   F_m(x,y)=\frac{\det(C+xB+y(I-B))}{\det C},\qquad 0\preceq B\preceq I .
$$
最后的序来自最高齐次部分在正正交象限不消失。

最高齐次部分 $\det(xB+y(I-B))$ 的 $x$ 次数就是 $B$ 的秩，故秩至多二。写 $B=E E^{\mathsf T}, I-B=H H^{\mathsf T}$，其中 $E$ 只用两列，不足补零。用 $\det(I+AB)=\det(I+BA)$ 改写为
$$
  F_m(x,y)=
  \det\left[I+
     \begin{pmatrix}x I_2&0\\0&yI\end{pmatrix}
     \begin{pmatrix}J_m&T_m\\T_m^{\mathsf T}&G_m\end{pmatrix}\right],
 \qquad
 \begin{pmatrix}J_m&T_m\\T_m^{\mathsf T}&G_m\end{pmatrix}
        =(E,H)^{\mathsf T} C^{-1} (E,H).
$$
分别用正交基使 $J_m,G_m$ 对角。二阶对数导数给
$$
 \|J_m\|_{\rm HS}^2\to2c(0),\qquad
 \|G_m\|_{\rm HS}^2\to\mathbb E_0 X_D^2,\qquad
 \|T_m\|_{\rm HS}^2\to\mathbb E_0[(X_i+X_j) X_D].
$$
第一项同时用了 $F(x,0)=1-c(0)x^2$，故按降序 $J_m\to J$。把 $G_m$ 的对角元按模递减排列，补零后逐项取极限，得 $\ell^2$ 列 $(g_n)$。$T_m$ 对应各列也可逐项取极限。

在 $y=-\mathrm i t$ 作 Schur 补，得
$$
   \frac{F_m(x,-\mathrm i t)}{F_m(0,-\mathrm i t)}=
       \det[I_2+x(J_m+\mathrm i t T_m(I-\mathrm i tG_m)^{-1}
                                                   T_m^{\mathsf T})] .
$$
右侧矩阵二次项的极限须保留 $g=0$ 处可能额外的质量。具体地，对 $T_m$ 的各列 $v$ 取和 $\sum vv^{\mathsf T}\delta_g$，其中 $g$ 是对应的 $G_m$ 对角元。其总迹一致有界且支撑在共同紧集，故可取弱收敛子列。零点之外每个紧集只涉及一致有限多项，因此可能的额外质量只在零点，是一个半正定二阶矩阵，写成至多两列外积和即得所声称的表示。实际 $M(t)\le2$ 还将排除任何零点质量。

取极限即有
$$
          1+\mathrm i x M(t)-x^2 c(t)
                           =\det[I_2+x(P_t+\mathrm i Q_t)].
$$
比较一次、二次系数即得 (1)。

## 普通自由中心

取三维最近邻，固定 $\beta>0$，假设最大平移不变态磁化 $m_*=0$。记 $\pi$ 为唯一平移不变态，$\eta$ 为普通自由立方盒 $Q_L$ 精确中心沿一列的局部极限。若 $\eta\ne\pi$，由[共端点星边的有限削弱](../switch/spoke.md#选取有限削弱)，可取固定的有限削弱 $J_{uv}=\beta p_u p_v$ 与固定近邻键 $ij$，使
$$
           \eta_p(s_i\cdot s_j)>\pi_p(s_i\cdot s_j).
$$
下标 $p$ 指该固定的局部重权。各有限图均先作这一改动，再用
$$
           D=\frac{\log^2 L}{L}\mathbf1_{Q_L\setminus\{i,j\}}.
$$
每个固定 $t>0$ 时的局部极限是 $\pi_p$，因为[正场去边](../embedding/association/damping.md#按无限体积磁化确定自由盒的场)适用于全盒的该场，删除两处场与有限削弱都是一致有界局部重权，删除场本身趋于零。特别 $M(t)\to0$。每个盒采用 (1) 的任一表示。则对任意固定 $K>0$，
$$
 \boxed{\quad
 \liminf_{L\to\infty}\sum_{|g_n|>K}
          \frac{(v_n)_1^2}{g_n}
             \ge \frac{\sqrt{\eta_p(s_i\cdot s_j)}
                         -\sqrt{\pi_p(s_i\cdot s_j)}}{\sqrt N}>0 .
       \quad}                                                         \tag{3}
$$
事实上 (2) 取 $t=1$，小谱部分至多 $KM(1)$，其余部分用 $1/g_n$ 替代 $g_n/(1+g_n^2)$ 的总误差至多 $M(1)/K$。两个态都正交不变，所以端点的 $c$ 分别趋于所用点积的 $1/N$ 倍。若改用 $(v_n)_2^2$，左侧的和逐盒恰变号，因为正负 $g$ 的总迹相等。

### 可通过局部极限读取的谱量

定义 $R(t)=P_t-J$，$q(t)=\operatorname{Tr}Q_t$。由 (1)
$$
      \|P_1\|_{\rm op}\le \sqrt{c(1)},\qquad
      \|J\|_{\rm op}=\sqrt{c(0)}.
$$
于是 (3) 左侧的有符号和在每个固定 $K>0$ 下有统一界。取子列还可使它作为矩阵
$$
      \sum_{|g_n|>K} g_n^{-1}v_n v_n^{\mathsf T}
$$
收敛到同一无迹实对称矩阵 $B$，与固定的 $K$ 无关。确实它与 $-R(1)$ 的误差按迹范数至多 $(K+1/K)q(1)$。有
$$
      \tfrac12\operatorname{Tr}(J-B)^2=\pi_p(s_i\cdot s_j)/N,
$$
其中 $J$ 取极限值，因 $Q_1\to0$。所以必须是有符号的谱量持续不消失。无符号的比较为
$$
      \int_0^1 M(t)\,\frac{dt}{t}
        = \sum_{g_n\ne0}\frac{\arctan|g_n|}{|g_n|}\,\|v_n\|^2 .
$$
这正是[原有单点积分](../embedding/association/center.md)的两点版本。该总量若不趋零，仍有正负谱之间的抵消问题。只要能证明每个固定近邻点对、每个有限削弱都可取上述表示使矩阵 $B$ 不能满足 (3)，就得到普通自由中心全列收敛。本页尚未完成这一步。
