# 径向实时间的局部单位荷与谱底上界

**条件定理，研究推导待复核。** 仍取[磁荷凸列](../../../ising-to-o-n/work/xy-cft/convex.md)的共形磁场子列，$1/2<\Delta<1$。只需磁词径向空间、共形磁矩和逐色 Wick 上界，不要任一好柱体、独立的应力或流、径向谱离散或全格距收敛。则
$$
             \boxed{\qquad L_q\le C |q|^{3/2}
                             \qquad(q\in\mathbb Z).\qquad}              \tag{1}
$$
这是[单尺度试探向量](spectrum.md#贴近反演球面的试探向量)的另一推导，去掉了上界所用的 (3)。下界仍可用[原格荷传输](charge.md)及该文的好尺度条件。这里采用[局域收缩的乘积构造](../insertion/tail.md#在两维空间放置多个单位荷)，把它直接放在径向空间上。

## 在一点方向只抹时间

写 $D$ 为径向能量，$\Omega$ 为真空，$n\in S^2$。取[圆柱磁点与带缓冲算子 (6)](../../../ising-to-o-n/work/xy-cft/stress/radial.md#带缓冲的磁点是有界算子)
$$
         \varphi^a(u,n)=e^{u\Delta}\Phi^a(e^u n),\qquad
         B_s^a(n)=e^{-sD}\varphi^a(0,n)e^{-sD},\qquad
         \|B_s^a(n)\|\le C s^{-\Delta}\quad(0<s\le1).
$$
第二式只是记号。用它精确定义有限能带间的零时刻矩阵块，在带上从 $B_s$ 两侧撤去 $e^{-sD}$，所得块与 $s$ 无关。实时间移位用 $\alpha_t(C)=e^{\mathrm i tD}Ce^{-\mathrm i tD}$，先在块上定义。令
$$
        T_r^a(n;h)= r^\Delta\int h(t)\,
                          \alpha_{rt}(\varphi^a(0,n))\,dt,
             \qquad 0<r\le1,\quad h\in C_c^\infty(\mathbb R,\mathbb R).
$$
记 $P_j=\mathbf 1_{[j/r,(j+1)/r)}(D)$，对所有 $N$ 有
$$
       \|P_j T_r^a(n;h)P_k\|
         \le C_{h,N}(1+j+k)^\Delta(1+|j-k|)^{-N}.                      \tag{2}
$$
取 $s=r/(2+j+k)$ 撤缓冲。两个时间酉各提取标量 $e^{\mathrm i j t}$、$e^{-\mathrm i k t}$，余项用 $rD-j$、$rD-k$ 的带内范数至多一，分部积分即得。常数与 $r,n$ 无关。特别地任意固定个这样的算子作用在真空上，一切 $(1+rD)^m$ 范数一致有界，测试取固定有界族即可。

对每个固定 $r$，$T=T_r^a(n;h)$ 在 $\mathcal D=\bigcap_{m\ge0}\operatorname{Dom}(1+D)^m$ 上对称并保持该域，且
$$
     \|(1+D)^m T v\|+\|(1+D)^m[D,T]v\|
                      \le C_{r,h,m}\|(1+D)^{m+1}v\|.
$$
确实对易把时间导数移至测试，(2) 按块求和只用 $\Delta\le1$。因此由[有界带截断及酉群的图范数估计](../insertion/strong.md)，$T$ 在 $\mathcal D$ 本质自伴，生成的酉群保持 $\mathcal D$。若两个这样的实测试在 $\mathcal D$ 上交换，对其中一个酉群共轭另一个并求导，就得强交换。对实线性组合也可如此使用。

## 两方向间的局域性

存在绝对常数 $c_*>0$，使任意 $n\ne m$ 的两枚径向磁点，在实时间均满足 $|t_i|<c_* |n-m|$ 的区间内作测试时强交换。这里 $t_i$ 指实际径向实时间，含上段的因子 $r$。只要这个局部版本。

先在空隙外取半径小于 $1/8$ 的互离非零磁点词向量 $v,w$。这族向量的线性组合对 $\mathcal D$ 的每个图范数都稠密，因可将稠密的球内点词乘 $e^{-bD}$，取 $b>\log 8$，$(1+D)^k e^{-bD}$ 的像稠密。用两点欧氏对数时间 $u_1,u_2$，考察 $\Theta v$ 和 $w$ 之间的两磁点矩。在 $u_1>u_2$ 且都接近零时可写成
$$
    \left\langle v,\,
       e^{u_1D}\varphi^a(0,n)e^{-(u_1-u_2)D}
                     \varphi^b(0,m)e^{-u_2D}w\right\rangle .             \tag{3}
$$
外侧的增长由 $v,w$ 的缓冲吸收。另一顺序反过来写。在 $\operatorname{Re}u_1>\operatorname{Re}u_2$ 或反向的相应半域内用能带展开，各式正规收敛且全纯。

关键是两式有同一个延拓，邻域可取 $|u_i|<c_*|n-m|$，半径不依赖外词。取
$$
                p=\frac{n-m}{4|n-m|}
$$
作新的欧氏球心。内词仍在半径 $3/8$ 内，外词在半径七以外。两磁点在实原点时的新半径在 $[3/4,5/4]$ 中，平方之差的绝对值为 $|n-m|/2$。故新对数时间相隔至少 $c|n-m|$。平移后照[两端分离配对](../../../ising-to-o-n/work/xy-cft/stress/radial.md#两个任意径向态的分离配对)在新圆柱上插入两点，外词经平移和必要的反演保持固定缓冲。若记 $d=|n-m|$，各点可留 $s=c_1 d$ 作 $B_s$，并在每侧另留 $c_1 d$ 的热半群。

说明这个余量足够复化。对复 $u_i$，例如第一点用 $\sqrt{(e^{u_1} n-p)\cdot(e^{u_1} n-p)}$ 作新半径，取实原点的正支，方向用同一半径归一。新对数半径的变化和方向的局部复转角都为 $O(|u_i|)$，常数一致。方向变化在 $B_s$ 两侧各给一次旋转，乘上旁边保留的热半群后，可由[能量带上转动生成元范数至多为能量](../../../ising-to-o-n/work/xy-cft/stress/radial.md#截能生成元)作解析延拓。具体沿坐标轴用有限个转角作局部参数，每个能带 $[l,l+1)$ 上其范数至多 $\exp(C|u_i|(l+1))$，热半群吸收该因子。故在所述复邻域内确有一个全纯矩阵元，包括各圆柱的解析标量权。它在实片上同时给两种次序的原磁矩，因而按解析唯一性分别延拓 (3) 及其反序。

在原坐标让 $u_i$ 的实部按各自顺序趋零，虚部为实时间。对两个时间变量先作所给测试。带展开中每个测试按 (2) 使能量跳量有任意次衰减，中间正热隙的因子为收缩，两端固定缓冲吸收极小的反向平移。因此两个边值分别是两种算子乘积在 $v,w$ 间的配对。由共同延拓它们相等。图稠密性给 $\mathcal D$ 上的交换，再由上节得强交换。没有将相同角方向的点值磁场作为有界算子。

## 有界单位荷

在上述单点实时间代数中取 $\Phi^1$。它在真空给出的正谱测度 $\nu$ 满足
$$
             \int e^{-tE}\,d\nu(E)=c(2\sinh(t/2))^{-2\Delta}
                         \quad(t>0).
$$
测度可先在有界能带上撤缓冲得到。故 $r^{2\Delta}\nu([0,L/r])\ge c'>0$ 对某个固定 $L$ 成立。在时间 $r$ 的积分中，用时间 $r/2$ 的积分乘 $e^{-L/2}$ 估计高能尾即得。取积分一的非负实 $h$，支撑在充分小的固定区间使 $|\widehat h|\ge1/2$ 于 $[0,L]$，记 $T=T_r^1(n;h)$。于是
$$
           \|\mathbf1_{[0,L/r]}(D)T\Omega\|\ge c'',\qquad
           \|T^2\Omega\|\le C .
$$
第二项由 (2) 给出。荷 $+1,-1$ 各占第一项平方的一半，因内部反射交换两者。

令 $\alpha_\theta^{\rm int}$ 为内部旋转，取
$$
         C_r(n)=\int_0^{2\pi}e^{-\mathrm i\theta}
                       \alpha_\theta^{\rm int}(e^{\mathrm i s\overline T})
                                        \frac{d\theta}{2\pi}.
$$
这是有荷一的收缩。真空上将指数展开至一阶，余项范数至多 $s^2\|T^2\Omega\|/2$，所以取固定小 $s>0$ 后 $C_r(n)\Omega$ 在 $[0,L/r]$ 仍有一致正的范数下界。再用一枚同样满足 Fourier 下界的短实概率窗 $g$，置
$$
          A_r(n)=\tfrac12\int g(t)\alpha_{rt}(C_r(n))\,dt,\qquad
          B_r(n)=(1-A_r(n)^*A_r(n))^{1/2}.
$$
于是 $A_r,B_r$ 分别有荷一、零，且
$$
   A_r^* A_r+B_r^*B_r=1,\qquad \|A_r\Omega\|^2\ge p_0>0,\qquad
          \|[D,A_r]\|+\|[D,B_r]\|\le C/r .                              \tag{4}
$$
移位差商在积分核的 $L^1$ 中收敛，平方根用 $\|A_r\|\le1/2$ 及幂级数。各对易子按有界延拓理解。以上算子连同导数都由同方向、时间范围 $[-C r,C r]$ 的代数得到，故跨方向距离至少固定大倍 $r$ 时互相交换，也和伴随交换。

## 球面布置

取任意 $m\ge1$，$r=c_2 m^{-1/2}$，可在球面放 $m$ 个互距足够大倍 $r$ 的方向。每处取上述一组 $X_{i,1}=A_r(n_i),X_{i,0}=B_r(n_i)$。对 $\sigma\in\{0,1\}^m$ 置 $v_\sigma=(\prod_i X_{i,\sigma_i})\Omega$，$q_\sigma=\sum_i\sigma_i$。由 (4) 和跨位交换，
$$
 \begin{aligned}
      &\sum_\sigma\|v_\sigma\|^2=1,\qquad
       \sum_\sigma q_\sigma\|v_\sigma\|^2\ge p_0 m,\\
      &\sum_\sigma(v_\sigma,D v_\sigma)
          =\sum_{i,b}(\Omega,X_{i,b}^*[D,X_{i,b}]\Omega)
          \le C m/r .
 \end{aligned}
$$
特别地 $q_\sigma\ge p_0m/2$ 的总权重至少 $p_0/2$，其中有非零向量的单位范数能量至多 $C' m/r$。每个向量都具有指定荷，因而某个 $k\in[p_0m/2,m]$ 有 $L_k\le C''m^{3/2}$。给定 $q\ge1$，取 $m=\lceil2q/p_0\rceil$。用[凸列与单调性](../../../ising-to-o-n/work/xy-cft/convex.md)得 $L_q\le L_k$。负荷用共轭，零荷取真空，证得 (1)。
