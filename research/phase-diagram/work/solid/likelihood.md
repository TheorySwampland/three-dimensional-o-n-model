# 给定局部桥时钟和每键高斯方向后，比较三个外荷的似然

研究推导，待复核。有限零场 XY 图。把[高斯方向记录](gaussian.md)和[时钟的单调输送](transport.md)用于有源物理流。用同一份记录同时检验 $p,p+q,p-q$ 三个整数外荷。特别地，真空相对单源的反向相对熵由降温的普通点积损失以及较低温度参数处的时钟相对熵控制。下文只在记录实际使用的键上改变温度参数。

## 记录和结论

取有限连通无自环图，$0<a\le J_e\le B$，任意中性整数外荷 $p,q$。以 $G_J(p)$ 记外荷 $p$ 的归一 Fourier 矩。对每份有源有向流取净数 $I$，给定它以后抽时钟 $u$，独立单边权为 $u_e^{I_e^2}d\rho_{J_e}$ 后各自归一。取确定键集 $T$，选择[输送 (3)](transport.md#全图输送)的 $f$ 和 $0\le\lambda_e\le\lambda_0$，在 $T$ 外取 $\lambda_e=0$。记 $J'=J-\lambda$，$s_e=\lambda_e f(u_e)$。只在 $T$ 上读取
$$
                u_e,\qquad Y_e=\sqrt{s_e}I_e+Z_e ,
$$
$Z_e$ 为独立的标准高斯，独立于流和时钟。允许将已读时钟换成其完整桥半径路径，给定时钟后额外资料的条件核处处相同。

记 $Q_p$ 为所读两类记录的联合律，$P'_{p,T}$ 为强度 $J'$ 的同一外荷图中只读 $T$ 时钟的律。以 $\mathcal A$ 表示两概率密度平方根的内积，$D$ 表相对熵。则有
$$
 \boxed{\begin{aligned}
        \mathcal A(Q_{p+q},Q_{p-q})
            &\ge \frac{G_J(p)G_{J'}(q)}
                           {\sqrt{G_J(p+q)G_J(p-q)}} ,\\
        \tfrac12[D(Q_p\Vert Q_{p+q})+D(Q_p\Vert Q_{p-q})]
            &\le \log\frac{\sqrt{G_J(p+q)G_J(p-q)}}{G_J(p)G_{J'}(q)}
                      +D(P'_{0,T}\Vert P'_{q,T}) .
 \end{aligned}}                                                     \tag{1}
$$
允许右侧的时钟熵无穷。特别令 $p=0$，$q=x-y$，有
$$
 \boxed{\begin{aligned}
     \mathcal A(Q_q,Q_{-q})&\ge G_{J'}(q)/G_J(q),\\
     D(Q_0\Vert Q_q)&\le
          \log\frac{G_J(q)}{G_{J'}(q)}
                   +C_{a,B}\sum_{e\in T}
                                 J'_e\partial_{J'_e}\log G_{J'}(q).
 \end{aligned}}                                                     \tag{2}
$$
第二行取三维最近邻实心自由长方盒，各方向至少有一条边长，使用[完整半径双向熵 (2)](cable.md#三维自由盒上的双向估计)。第一行不需要几何条件，也可以给出全图时钟，只须将 $T$ 换成所有边而保持 $\lambda$ 的支撑。

## 任意实偏移与其两侧

给定所有 $v_e\in(0,1)$ 及任意实边表 $h$，置
$$
       F_b(v,h)=\sum_{\partial n=b}
                           e^{h\cdot n}\prod_e v_e^{n_e^2},\qquad
       G_v(q)=F_q(v,0)/F_0(v,0).
$$
有
$$
        \sqrt{F_{p+q}(v,h)F_{p-q}(v,h)}
                           \ge G_v(q)\,F_p(v,h).                    \tag{3}
$$
为证，取内积使 $\|n\|^2=\sum_e(-2\log v_e)n_e^2$，令 $M$ 为零散度实子空间，$L$ 为其中的整数流格。对 $z\in M$ 写
$$
             \Theta(z)=\sum_{l\in L}\exp(-\|l-z\|^2/2).
$$
$\Theta(z+w)\Theta(z-w)$ 作为 $z,w$ 的核半正定。两份求和变量之和与差在 $L$ 中同属一个模 $2L$ 的类，固定此类后，两个因子分别按 $\exp(-\|l/2-z\|^2)$ 和 $\exp(-\|l/2-w\|^2)$ 在同一类上独立求和。用 $(z+w)/2,(z-w)/2$ 的二点 Cauchy，得到
$$
        \Theta(z+w)\Theta(z-w)
               \ge\Theta(z)^2\Theta(w)^2/\Theta(0)^2 .
$$

将实偏移按上述内积表示为向量 $h^*$，即 $\langle h^*,n\rangle=h\cdot n$。取散度 $p,q$ 的整数代表 $n_p,n_q$。在左侧用 $n_p\pm n_q$ 作代表。配方后，它们的 $M$ 内部分给上式的 $z=\operatorname{proj}_M(n_p-h^*)$ 和 $w=\operatorname{proj}_M n_q$。正交部分按平行四边形等式约去 $p$ 所用项后，恰剩 $\exp(-\|\operatorname{proj}_{M^\perp} n_q\|^2/2)$。它乘 $\Theta(w)/\Theta(0)$ 就是 $G_v(q)$。这证明 (3)，也包括图为树时零维子空间的情形。

## 未给时钟的键

把 $T$ 外各键的 $v_e$ 对原先验独立积分，得到混合配分 $\bar F_b(v_T,h)$，取 $h$ 支于 $T$。记 $\bar G_v(q)=\bar F_q(v_T,0)/\bar F_0(v_T,0)$。有
$$
        \sqrt{\bar F_{p+q}(v_T,h)\bar F_{p-q}(v_T,h)}
                           \ge \bar G_v(q)\bar F_p(v_T,h).           \tag{4}
$$
对 (3) 左侧用 Cauchy。对右侧，用 $F_0(v,0)$ 给未读先验乘权归一，所得律有格条件。在此律下 $G_v(q)$ 和 $F_p(v,h)/F_0(v,0)$ 都是递增函数。后一项的证明也包括前者。取独立的净流 $n,m$，散度分别为 $p,0$，第一份带实偏移 $h$，第二份无偏移。比值的对数关于 $\log v_e$ 的导数是 $\mathbb E[n_e^2-m_e^2]$。给定两列 $\sigma=n+m,\xi=n-m$ 的共同逐键奇偶表，两列仍独立同律，均为散度 $p$ 且乘实权 $e^{h\cdot\sigma/2}$ 或 $e^{h\cdot\xi/2}$。故 $\mathbb E[\sigma_e\xi_e]\ge0$。用正关联即得 (4)。这一论证也说明 $\bar G_v(q)$ 随已读的 $v_T$ 不减，因按 $F_0$ 改权的未读时钟条件律随已读值不减。

## 密度的乘积

把 $\prod_{e\in T}d\rho_{J_e}(u_e)$ 乘独立标准高斯参考律作为共同基准。令 $v_e=u_e e^{-s_e/2},h_e=\sqrt{s_e}Y_e$，后者在未读处为零。由配方，$Q_b$ 密度为 $\bar F_b(v_T,h)$ 除以原始归一常数 $Z_b$，其中 $Z_b/Z_0=G_J(b)$。因此对每份记录由 (4)
$$
       \sqrt{\frac{dQ_{p+q}}{dQ_p}\frac{dQ_{p-q}}{dQ_p}}
             \ge \bar G_v(q)\frac{G_J(p)}
                               {\sqrt{G_J(p+q)G_J(p-q)}} .           \tag{5}
$$

在 $Q_p$ 下，已读时钟的边缘是实际有源时钟，密度相对普通时钟为 $\bar G_u(p)/G_J(p)$。由单调性及格条件，它随机支配普通时钟。再用[全图输送](transport.md#全图输送)，变换 $v_T$ 后的边缘故支配 $P'_{0,T}$。未读处温度参数不变，因而
$$
       \mathbb E_{Q_p}\bar G_v(q)\ge G_{J'}(q),\qquad
       \mathbb E_{Q_p}\log\bar G_v(q)
            \ge \log G_{J'}(q)-D(P'_{0,T}\Vert P'_{q,T}).
$$
第二式用 $P'_{q,T}$ 对 $P'_{0,T}$ 的密度恰为 $\bar G_v(q)/G_{J'}(q)$。对 (5) 积分给 (1) 首式，取负对数再积分给 (1) 次式。$p=0$ 时 $Q_q,Q_{-q}$ 由 $Y\mapsto-Y$ 交换而 $Q_0$ 不变，故得到 (2)。

## 实心子层的记录

取[只调一层的起点 (1)](onset.md#结论)中的两张图，$D$ 上强度由 $s_+$ 降至 $s$，其余不动。令 $T=D$，$\lambda_e=s_+-s$。若同时有
$$
       G_{J'}(q)/G_J(q)\ge1-C R^{-\lambda_*},\qquad
            \sum_{e\in D}J'_e\partial_{J'_e}\log G_{J'}(q)
                                           \le C R^{-\lambda_*},
$$
则 (2) 给出两方向分布的平方 Hellinger 距离和真空相对有源的反向熵均为 $O(R^{-\lambda_*})$。所引构造正满足这两个条件，且两强度之差趋零，故可用固定的 $\lambda_0$。此处尚未控制按一条指定键的条件净流均值平方改权以后，各条远键的计数是否仍保持普通真空的一侧下界。
