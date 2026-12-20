# Q1　以远端二点归一化的能量插入

本页建立大分量窗口用到的局部方程和再微分估计。先在任意有限图零场铁磁球面模型上计算，$N\ge4$。写 $C_{ij}=s_i\cdot s_j,\ g_{ij}=\langle C_{ij}\rangle$，$J_{ij}$ 为指数中的边强。以下为研究推导，待复核。

## 一　四腿估计中的分量数

用不同分量 $X,Y$，置
$$
 W_{ai|bj}=\langle X_a X_i Y_b Y_j\rangle,\qquad
 B_{ai|bj}=g_{ai}g_{bj}-N^2 W_{ai|bj}.
$$
对任意四点（允许重合）有绝对常数 $C$ 使
$$
 \boxed{\quad |B_{ai|jk}|+
      |\operatorname{Cov}(C_{ai},C_{jk})|
      \le\frac C N(g_{ai}+g_{aj}+g_{ak}).\quad}                   \tag{1}
$$

固定 $s_i=e_X$，记 $K,H$ 为 $a,b$ 两点在此条件下单个横向二点与纵向协方差。端点若为 $i$，取相应协方差和 $K$ 都为零。由[固定单点的纵横支配](window.md)，
$$
 g_{ab}=g_{ai}g_{bi}+H+(N-1)K,\qquad |H|\le K .
$$
于是 $g_{ai}g_{bi}\le g_{ab}$，$K\le g_{ab}/(N-2)$。给定一般 $s_i$，条件二阶张量等于 $KI+(g_{ab}-NK)s_i s_i^{\mathsf T}$。将其 $XY$ 元乘 $X_iY_i$ 后平均得
$$
 W_{ai|bi}=\frac{g_{ab}-NK}{N(N+2)},\qquad
 B_{ai|bi}=\frac{2g_{ai}g_{bi}+N(K-H)}{N+2}\le C g_{ab}/N .
$$
由[四腿正半定式 (1)](../continuity/cut.md)，$|B_{ai|bj}+B_{aj|bi}|\le C g_{ab}/N$。将 $i,j,k$ 轮流与 $a$ 固定，三种配对中任两个之和都受控，解出单项。再由四分量指标的正交平均，
$$
 \operatorname{Cov}(C_{ai},C_{jk})=-B_{ai|jk}
           +N(W_{aj|ik}+W_{ak|ij}),
$$
得 (1)。特别地，任何两条测量边的协方差绝对值至多 $C/N$。

## 二　允许插入长边的局部方程

在均匀三维环面上写 $\beta=Nb$，$b$ 在固定正紧区间。在不含远端 $a$ 的窗中（含原点）允许加任意非负边 $t_{jl}$，令 $t_j=\sum_l t_{jl}$。设
$$
 m=g_{0a}>0,\quad w_i=g_{ia}/m,\qquad
 R_{jk}=\frac N m\operatorname{Cov}(C_{0a},C_{jk}),\qquad
 D_j=\mathbf1_{j=0}+b\sum_{l\sim j}R_{jl}.
$$
$D$ 只对原近邻求和。假设窗内 $w_i\le C$，则 (1) 给 $|R|,|D|\le C'$（计算 $D$ 处要有一圈余地），且 $R$ 对称，$R_{jj}=0$。记
$$
 \delta_j=N-6\beta+\beta\sum_{l\sim j}g_{jl}.
$$
用正格点 Laplace 算子 $\mathcal L$，在下节的再微分条件下有
$$
 \boxed{\quad
 b\mathcal L_j R_{jk}
   = \mathbf1_{j=0}w_k-D_j g_{jk}
       -\partial_{J_{jk}}D_j+
               O\left(\frac{1+|\delta_j|+t_j}{N}\right).
 \quad}                                                          \tag{2}
$$
偏导保持 $b$ 不动，将 $jk$ 当作独立附加边，求导时分母 $m$ 也变化。

确实，对 $C_{jk}$ 在 $j$ 用球面分部积分，先乘 $C_{0a}$，再减去未乘时的等式乘 $m$。由
$\Delta_{s_j} C_{jk}=-(N-1)C_{jk}$（$j\ne k$）和
$\nabla_{s_j} C_{jk}\cdot\nabla_{s_j} C_{jl}=C_{kl}-C_{jk} C_{jl}$ 得
$$
 \begin{aligned}
 (1-1/N) R_{jk}
   &=\sum_l \frac{J_{jl}}N
     \left(R_{lk}-g_{jl}R_{jk}-g_{jk}R_{jl}
                    -\frac N m\kappa(C_{0a},C_{jk},C_{jl})\right)\\
   &\quad+\mathbf1_{j=0}
           (w_k-w_j g_{jk}-R_{jk}/N).
 \end{aligned}
$$
最后一项只在 $j=0$ 用到 $w_j=1$。这里 $\kappa$ 是三阶联合累积量。括号也等于
$R_{lk}-(N/m)\operatorname{Cov}(C_{0a},C_{jk}C_{jl})$。为处理附加边，先留出其累积量项。对所有 $l$，
$$
   \frac N m\kappa(C_{0a},C_{jk},C_{jl})
       =\partial_{J_{jk}} R_{jl}+R_{jl}R_{jk}/N.
$$
故更精确地，若不另估累积量，(2) 右端还要加
$$
              -\sum_l(t_{jl}/N)\partial_{J_{jk}} R_{jl}.            \tag{3}
$$
下节的条件给 $|\partial_{J_{jk}}R_{jl}|\le C$，这时 (3) 已含在 (2) 的误差内。$j=k$ 时直接用 $R_{jj}=0$ 及对角常量的零导数，(2) 也成立。

原图无附加边时另有精确式。写 $g(a)=g_{0a}$，此时 $\delta_j=\delta$ 不依赖 $j$，则
$$
            \boxed{\quad
            \beta\frac{\mathcal Lg(a)}{g(a)}=2-\delta-D_0
                       \qquad(a\ne0).\quad}                         \tag{4}
$$
对 $C_{0a}$ 在原点分部积分即得，或由[原点恒等式 (4)](window.md)代入协方差。

## 三　闭合迭代用的实区间导数估计

令 $L=\log(2N)$。在当前实图及增添一条 $jk$ 边强 $s\sqrt N$、$0\le s\le c_0$ 后的所有图中，假设窗内 $w\le C$，$m\ge N^{-22}$。$c_0>0$ 为足够小的绝对常数。取 $A$ 为 $D_j$ 或窗内的 $R_{jl}$。若有与 $s$ 无关的 $|A_*|\le C$ 使 $|A(s)-A_*|\le d$，则
$$
 \boxed{\qquad
 |\partial_{J_{jk}}A|\le C\frac{L^2}{\sqrt N}(d+N^{-10}) .
 \qquad}                                                         \tag{5}
$$
在 $R_{jl}$ 上取 $A_*=0,d=C$ 即补齐 (2)。在 $D_j$ 上将利用这一估计随 $d$ 缩小而改进。允许原图没有 $jk$ 边。

先说明负方向的实指数界。钉住 $s_j=e_X$ 后 $C_{jk}=X_k$，对 $X_k$ 加任意实场，仍是实同轴场模型。由[有符号同轴场的协方差支配](../longitudinal-zero/chord.md#有限图)有
$\operatorname{Var}X_k\le\langle Y_k^2\rangle\le1/(N-1)$，最后一步用横向旋转。因此原图上 $Z=\sqrt N(C_{jk}-g_{jk})$ 满足
$\mathbb E e^{sZ}\le e^{Cs^2}$ 对一切实 $s$ 成立。$j=k$ 则 $Z=0$。由此在固定复圆盘 $|s|\le 2c_0$ 上，$|\mathbb E e^{sZ}-1|\le1/2$，任意有界自旋读数的复倾斜均值解析且一致有界。

为避免除以小二点在复域的值，使用函数
$$
               f(s)=(A(s)-A_*)\,m(s)/m(0).
$$
约去 $m(s)$ 后它在上述圆盘解析，且 $|f|\le C N^{23}$。在实段 $[0,c_0]$ 由 (1) 有 $|\partial_s\log m|\le C/\sqrt N$，故 $|f|\le C d$。在零处截 Taylor 到 $C_1 L$ 阶，按 Cauchy 估计，实段上尾项至多 $N^{-10}$，一次导数在零处完全保留。区间上多项式的 Markov 导数界给
$|f'(0)|\le C L^2(d+N^{-10})$。也可将区间换成 $[-1,1]$，在 $\cos(j\pi/n)$ 上插值，端点导数权重绝对值之和为 $n^2$（符号交替，用 $T_n(\cos t)=\cos(nt)$ 取等）。减去 $m$ 的导数再除以 $\sqrt N$ 得 (5)。

## 四　扰动预算

实际使用时，设 $N$ 充分大，初始 $m\ge N^{-21}$，窗内 $w\le C$。在窗内加总强至多 $C_2\sqrt N L$ 的非负边，对所有 $i$ 同时用 (1)，沿增加过程 $\max_i g_{ia}$ 的上右导数（对总强）至多为其本身乘 $C/N$。因此每个 $g_{ia}$ 改变量至多初始 $m$ 的 $O(L/\sqrt N)$ 倍，$w_i$ 也只变 $O(L/\sqrt N)$。任意 $g_{jk}$ 改变量同阶。若原图 $\delta=O(1)$，则 $(1+|\delta_j|+t_j)/N=O(L/\sqrt N)$。这验证了预留一段附加边预算时 (2)、(5) 的一致性，所有常数均可独立于体积。
