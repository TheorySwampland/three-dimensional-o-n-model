# 无穷谱时全部首达行的相对投影

**研究推导，待复核。** 用[格点逐行选窗](register.md#格点的行)及[全部首达行](parcel.md#结论)的三维零场最近邻球面、固定有限整数 $N\ge3$、偶周期磁化率端点 $\beta_*$ 原温度周期热力学极限、W 和 $3/2<\rho<2$ 的宽二荷纪录，固定一条共同子列。本页设 Yukawa 谱的总质量无穷，允许 $q_0(r)=r/\sqrt{\Phi(r)}$ 任意慢地下降到零。

## 结论

令 $t_n=2^{-n}$、$D_t^2=\Phi(t)/t^3$。对 $r=t_m$，令 $A_m$ 为以下任一量。

* [极限报告](parcel.md#结论)下 $\int\mathcal E_{U_r}(L_\omega)\,dP(\omega)$ 对全部允许报告的上确界。$U_r=(r,T)\times K'$，$T$ 和有界横截面固定。
* [格点逐行上界 (2)](register.md#格点的行)的左侧，即在固定紧盒内、高度至少为 $r$ 的区域，逐条真实前缀任选有号格点终窗，分母取该窗的磁自配，先积分再取热力学和格距上极限。

有一个自然密度一的正整数集合 $\mathcal D$ 使
$$
        \boxed{\qquad
           \lim_{\substack{m\to\infty\\m\in\mathcal D}}
                  A_m/D_{t_m}^2=0 .
               \qquad}                                              \tag{1}
$$
更可将 $\mathcal D$ 取成只依赖 $w$ 和极限磁核。对任意 $\rho<\rho'<2$，还有下密度至少 $(\rho'-\rho)/(\rho'-1)$ 的子集使
$$
                         A_m/G(t_m e_1)\to0 .                       \tag{2}
$$
所以即使每份报告都能从格点自己选出最合适的有号终窗，也只能取得比相应单点真面预测尺度低的平均投影。这里要保留随 $r$ 变化的空带。没有把该上界用于零面本身。

## 按入口高度表示

由[半空间入口 (1)](../overlap/sweep.md#真前缀和首次观测)，可写
$$
    L_\omega(h)=\int p_h(z)\,\eta_\omega(dz),\qquad
    \int p_{\theta w}\,d\eta_\omega=1,\qquad
    \int \eta_\omega\,dP(\omega)=\eta_* .
$$
这是对 $\Pi(d\omega,dz)p_{\theta w}(z)$ 作条件分解后除去正函数 $p_{\theta w}$。$\eta_*$ 总质量有限，故 $\eta_\omega$ 几乎处处有限，且在每个固定紧区的质量有确定上界。$\eta_*$ 为参考过程从 $w$ 出发首次进入开侧的分布。无穷谱时[去面公式 (3)](../overlap/sweep.md#去掉面上的部分)给 $\eta_*(S)=0$。

记
$$
     S_n=\{t_n\le z_1<2t_n\},\qquad
     d_n=\eta_*(S_n),\qquad a_n=t_n/(n+1),\qquad q_n=q_0(t_n).
$$
有
$$
                    \sum_{n\ge1}d_n<\infty,\qquad d_n\le C q_n .     \tag{3}
$$
后者用[首次观测高度 (4)](depth.md#参考过程首次被观测的高度)。递增盒中速率趋于无穷的首次观测分布弱趋于 $\eta_*$，可在同一轨迹耦合，由进入时刻后立刻有开侧正时长和右连续性得到。对开带 $0<z_1<2t_n$ 取极限即可。

## 入口密度的截断尺度

对固定紧盒 $K_1$，几乎处处的 $\eta_\omega$ 在开侧有非负连续密度 $u_\omega$，且
$$
  \sup_{z\in K_1\cap S_n} u_\omega(z)
                  \le C_{K_1} a_n^{-3}+e_n(\omega),
       \qquad e_n\ge0,\qquad \int e_n\,dP\le C_{K_1} 2^{-n}.        \tag{4}
$$
为证此式，取 $t=t_n$，用边长 $ct$ 的方块的内半部覆盖该带，只需 $O_{K_1}(t^{-2})$ 个。由[入口解析性 (1)](../overlap/inside.md#结论)，在块心取 $k$ 阶 Taylor 多项式 $F_\omega$，则
$$
       \int\sup_Q |u_\omega-F_\omega|\,dP
                   \le C 2^{-k}t^{-3/2}\Phi(t)^{-1/2}.
$$
确实在足够小的 $c$ 下可将绝对系数逐次求和，每个系数用该文的 $L^2(P)$ 界和 $P(1)<\infty$。再按[方块内的多项式估计](parcel.md#对各行另选最优位置)，
$$
       \sup_{Q/2} u_\omega
           \le C(k+1)^3
            \left(t^{-3}\eta_\omega(Q)+\sup_Q|u_\omega-F_\omega|\right).
$$
第一项用确定紧盒的质量上界，余项按所有方块合计。因 $\Phi(t)\gtrsim t^2$，取 $k=10(n+1)$ 即得 (4)。

## 逐层自能

对每个固定 $U_r$ 与 $r=t_m$，有下式，常数不读报告或 $m$，
$$
  \int\mathcal E_{U_r}(L_\omega)\,dP
    \le C\left(
       1+D_r^2\,\eta_*\{0<z_1<r/2\}
              +\sum_{n=1}^{m+1} D_{a_n}^2 d_n\right).              \tag{5}
$$
将 $\eta_\omega$ 分成三份。取一大闭盒 $K_1$ 包含全体 $U_r$ 和 $\theta w$ 的支撑，留固定间隔。三份依次为 $K_1$ 外、$K_1$ 内高度小于 $r/2$、$K_1$ 内高度至少 $r/2$。投影的平方至多为三份各自平方和的三倍。

对任一子测度 $0\le\nu\le\eta_\omega$，若 $F=G\nu$ 在 $U=U_r$ 上有界，则
$$
            \mathcal E_U(F)\le C\sup_U F .
$$
左侧把 $F$ 用作终窗上的积分密度。确实令 $\mu=\lambda(I+\lambda\alpha G_U)^{-1}F|_U$，则 $\mu=\lambda(G_{\lambda\mathbf1_U}\nu)|_U\ge0$，且
$$
        \alpha\int_U p_{\theta w}\mu
             =\int(p_{\theta w}-G_{\lambda\mathbf1_U}\theta w)\,d\nu
                         \le1 .
$$
用[参考过程势核](../replica/hazardwall.md#结论)，在 $U$ 放泊松观测即可。也可先将观测位置后的 $p_{\theta w}$ 条件积掉。限制预解式由首次观测分解给出，适用于有限正起始测度。再按[镜像窗称量 (4)](parcel.md#用同一镜像窗称量)送 $\lambda\to\infty$。

第一份的势有一致界。对 $x\in U$ 和远处 $z$，有 $G(x-z)\le C p_{\theta w}(z)$，因径向函数 $sG(s e_1)$ 是正 Laplace 混合，对数凸，故任意固定距离平移的比值在远处有上界。余下的分离紧区直接比较。第二份的势至多 $CD_r^2$ 乘该份质量，因为 $G(r e_1/2)\lesssim D_r^2$。对两份使用刚才的估计，按 $P$ 积分得到 (5) 前两项。

第三份为紧支在开侧、密度有界的测度 $\nu$，可直接用全空间 $G$ 二次型 Cauchy，
$$
                   \mathcal E_U(G\nu)\le\int (G\nu)\,d\nu .
$$
对 $z\in S_n$，当 $|z-z'|\ge a_n/4$ 时，$G(z-z')\le C D_{a_n}^2$。其余 $z'$ 只在邻接三档，利用 (4)、$a_{n\pm1}\asymp a_n$ 和 $\int_{B_{a_n}}G\lesssim\Phi(a_n)$，得
$$
           G\nu(z)\le C D_{a_n}^2+
                      C\Phi(a_n)\sum_{|j-n|\le1} e_j(\omega).
$$
高度超过一的有限档按相同的固定尺度证明，代价有界。对 $z$ 用 $\nu$ 积分，首项取 $P$ 平均给 $CD_{a_n}^2d_n$，余项用确定的紧盒质量上界，再按 (4) 求和即得 (5)。

[格点回传 (7)](register.md#用报告保留二阶积分)给格点的 $A_m$ 同一上界，只需在右侧把 $m$ 加一，即用略大的开盒并把 $r$ 换成 $r/2$。因 $D_{r/2}^2\le8D_r^2$，不影响下面的消失结论。

## 密度一的尺度

$D_r^2\gtrsim1/r$，且 $\eta_*\{0<z_1<r/2\}\to0$。由 $\Phi(t)/\Phi(r)\le(t/r)^2$ 对 $t\ge r$ 成立，(5) 末项除以 $D_r^2$ 后至多
$$
         C\sum_{1\le n\le m+1}2^{n-m} b_n,\qquad
         b_n=d_n\,\frac{D_{a_n}^2}{D_{t_n}^2}
             \le d_n\min\left\{(n+1)^3,\,
                   (n+1)\frac{q_n^2}{q_{n+l_n}^2}\right\},
       \quad l_n=\lceil\log_2(n+1)\rceil .
$$
这里 $q_n$ 不增。若 $q_n<n^{-4}$，由 (3) 有 $b_n\lesssim1/n$。若 $q_{n+l_n}\ge q_n/2$，则 $b_n\lesssim(n+1)d_n$。这两类项所给卷积的前 $M$ 个均值趋于零，因几何因子可和，且
$$
                \frac1M\sum_{n\le M+1}(n+1)d_n\longrightarrow0
$$
由 (3) 成立。

余下的 $n\le M+1$ 只有 $O(\log^2(2M))$ 个。确实顺次选互不相交的区间 $[n,n+l_n]$，每选最左一条至多删除 $O(\log(2M))$ 条。每个选中区间让 $q$ 至少减半，且起值均不低于 $(M+1)^{-4}$。故至多选 $O(\log(2M))$ 条。对这些例外 $n$ 只用 $b_n\le C(n+1)^3$。去掉距它们不超过 $6\log_2(2M)$ 的 $m$，共 $O(\log^3(2M))$ 个，余下的卷积贡献一致趋零。

因此该卷积依自然密度趋零。可沿自然密度一的集合取得通常收敛，方法是递增选择门槛 $M_j$，使所有 $M\ge M_j$ 时前 $M$ 项中超过 $1/j$ 的比例低于 $1/j$，并在 $[M_j,M_{j+1})$ 中只删去超过 $1/j$ 的项。取此集合与其向下平移一格的交集即得 (1)，所用数据只有 $w$ 和磁核。

最后取
$$
        u_m=\max_{n\ge m} 2^{-\rho'n}G(t_n e_1).
$$
由宽纪录，$u_m\le C2^{-(\rho'-\rho)m}$，而 $u_{m+1}\ge2^{1-\rho'}u_m$，因 $sG(s e_1)$ 不增。仅在 $u_m=2^{-\rho'm}G(t_m e_1)$ 时才可能下降，故这些尺度的下密度至少 $(\rho'-\rho)/(\rho'-1)$。在它们上向内分环积分得 $D_{t_m}^2\lesssim G(t_m e_1)$，用 $\int_{B_t}G\asymp\Phi(t)$ 即可。与 (1) 交集给出 (2)。
