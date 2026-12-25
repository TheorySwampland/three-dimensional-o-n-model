# 在普通迹上连续搬运一轴的平方

研究推导，待复核。有限连通无场 XY 铁磁图，边强 $J_{ij}>0$，给两个位置 $a,b$，允许重合。以下构造一个逐个点改动振幅的连续时间过程，其空间轨迹和所有停留时间恰有普通开迹的联合律。给定当前振幅，前向只用第二个条件 Ising 图，后向只用第一个。作为背景，反向自排斥过程也见 [Lupu、Sabot 和 Tarrès 关于反演高斯自由场的工作](https://doi.org/10.1214/19-EJP326)。以下直接对单位圆积分计数，不用该工作的定理。

## 两份标量配分

写 $s_i=X_i^2$，$s\in(0,1)^V$，$1-s_i=Y_i^2$。给定 $s$，两轴的符号分别为零场 Ising。用独立公平符号的平均写
$$
 \begin{aligned}
    Z(s)&=\mathbb E_\sigma
                \exp\sum_{ij}J_{ij} X_i X_j,\qquad X_i=\sqrt{s_i}\sigma_i,\\
    Z_{ai}(s)&=Z(s)\langle X_a X_i\rangle_s,\qquad
    d(s)=\prod_{v\in V}s_v^{-1/2},\\
    A_i(s)&=d(s)Z_{ai}(s),\qquad
    B_i(s)=d(1-s)Z_{bi}(1-s),\\
    A_*(s)&=d(s)Z(s),\qquad
    B_*(s)=d(1-s)Z(1-s).
 \end{aligned}
$$
与上面只用一轴的 $Z$ 分开，用 $Z_{\rm circ}$ 表示原圆周配分，$G=\langle z_a\bar z_b\rangle$，$z=X+\mathrm i Y$。所有密度相对 Lebesgue 测度。直接微分给
$$
 \begin{aligned}
    \partial_{s_i} A_i&=\tfrac12\sum_j J_{ij}A_j+
                            \tfrac12\mathbf1_{i=a}A_*,\\
   -\partial_{s_i} B_i&=\tfrac12\sum_j J_{ij}B_j+
                            \tfrac12\mathbf1_{i=b}B_* .
 \end{aligned}                                                       \tag{1}
$$
例如 $X_i$ 与 $d(s)$ 中该点因子相消，另一个 $X_a$ 只在 $i=a$ 时再求导。

## 过程和反向

置 $C=4/(\pi^{|V|}Z_{\rm circ}G)$。从 $a$ 出发，初始 $s$ 的密度为
$$
                   \eta^-(s)=\tfrac C2 A_*(s) B_a(s).
$$
在点 $i$ 时令 $\dot s_i=1$，其余坐标不动。跳至 $j$ 的速率和全程结束的速率分别是
$$
        q_{ij}=\frac{J_{ij}B_j}{2B_i},
         \qquad q_{i\dagger}=\mathbf1_{i=b}\frac{B_*}{2B_i}.
                                                                    \tag{2}
$$
这是有良好定义的过程，几乎必然有限步结束，留下的 $s$ 有密度
$$
                   \eta^+(s)=\tfrac C2 A_b(s) B_*(s).
$$
按原时间倒走，恰从 $b$ 出发，使当前坐标减少，(2) 中的 $B$ 换成 $A$、终止位置换成 $a$。$\eta^-$ 和 $\eta^+$ 正是单轴插入 $Y_aY_b$ 与 $X_aX_b$ 的振幅表，见[一轴上两种端点律](../../../ising-to-o-n/work/xy-threshold/dormant/axis.md)。两边积分都为一，因为 $\langle X_a X_b\rangle=\langle Y_a Y_b\rangle=G/2$。

具体地，在一步内从 $s$ 走到 $s'=s+t\mathbf1_i$ 仍未跳的概率是 $B_i(s')/B_i(s)$。这由 (1) 给出，到达边界前必跳，因为 $B_i$ 在 $s_i\uparrow1$ 时趋零。对指定从 $a$ 到 $b$ 的步列 $\gamma$，令 $\ell_v$ 为各次停留时间在该点的总和。所有跳和停止的密度相乘后，整份测度为
$$
      \boxed{\qquad
       \frac C4 A_*(s) B_*(s+\ell)
                   \prod_{ij\in\gamma} \frac{J_{ij}}2\ ds\,d\tau,
                \qquad 0<s<s+\ell<1 ,
        \qquad}                                                     \tag{3}
$$
其中对未访问的位置允许 $\ell_v=0$。$d\tau$ 在首尾及中途每次停留的时间上取 Lebesgue 测度。反读得到同式。

记 $r_v=\sqrt{1-\ell_v}$。对初始 $s$ 积分时
$$
        \int A_*(s)B_*(s+\ell)\,ds
                     =\pi^{|V|} Z_{\rm circ}(J_{ij}r_i r_j).
$$
只需令 $s_v=r_v^2 u_v$，两个半幂与 Jacobian 相消，再按两轴振幅还原圆周积分。故 (3) 对全部有限步列给出的边缘正是[普通迹的时间密度](../../../ising-to-o-n/work/xy-threshold/arm.md#条件于任何有限前缀)，即每步 $J_{ij}/2$ 乘余图配分，除以 $Z_{\rm circ}G$。该密度的总质量为一，也可由[普通迹切开](../xy/segment.md)所用的配对积分直接得到。因而没有留给无穷跳的质量，同时得到了反向过程。

## 驻留密度和通量

用 $I_t$ 表示位置，$T$ 表示结束时刻。对任意有界可测函数 $F$ 有
$$
      \mathbb E\int_0^T F(I_t,s(t))\,dt
             = C\sum_i\int F(i,s) A_i(s)B_i(s)\,ds .                \tag{4}
$$
证明在一次停留内部作标记，把该段切成两段，Jacobian 为一。固定标记处的位置和 $s$，前段步列与时间密度在 (3) 中除去 $C/4$ 和后段后，恰是从标记位置走回 $a$ 的 (2) 式总质量乘 $2A_i(s)$。因为从任意内点 $s$ 开始走回去，停止或跳步的累计质量都是一。后者也可直接在 (1) 从 $s_i=0$ 积分再迭代，余项逐点趋零。为见余项估计，若已作 $n$ 跳，每点累计扣除的时间不超过一，故剩余积分至多为
$$
  C_s C_0^n\max_{\sum n_v=n}
                 \prod_v\frac{\Gamma(1/2)}{\Gamma(n_v+1/2)} .
$$
这里 $n_v$ 为已经完成的在 $v$ 的停留数。末端的 $A_i$ 用 $\prod_v s_v^{-1/2}$ 乘有限图常数放大，逐点单纯形积分得到该界，$C_0$ 含每步的选择数上界。至少一个 $n_v\ge n/|V|$，故此项趋零。对后段同理，积分得到 $2B_i(s)$。这证明 (4)。

记 $c(q)=\langle e^{\mathrm i q\cdot\theta}\rangle$，用点名表示单位荷。若 $n_{ij}$ 是过程从 $i$ 至 $j$ 的跳数，(2)、(4) 给出
$$
 \begin{aligned}
       \mathbb E\ell_i
          &=4\langle X_a X_i Y_i Y_b\rangle/G
            =c(a+b-2i)/(2G),\\
       \mathbb E n_{ij}
          &=2J_{ij}\langle X_a X_i Y_j Y_b\rangle/G,\\
       \mathbb E(n_{ij}+n_{ji})
          &=J_{ij} c(a+b-i-j)/(2G),\\
       \mathbb E(n_{ij}-n_{ji})
          &=J_{ij}\langle\sin(\theta_a-\theta_b)
                          \sin(\theta_i-\theta_j)\rangle/G .
 \end{aligned}                                                       \tag{5}
$$
后三行只需将实坐标展开并用整体转角。对 (4) 还可取 $F(i,s)=\partial_{s_i} f(s)$，得到从 $\eta^-$ 到 $\eta^+$ 的确切梯度积分。

## 对称速率的限制

把给定 $s$ 的前、后向跳权各乘驻留密度 $\mu_i=C A_iB_i$。实际有向跳权密度为 $C J_{ij} A_i B_j/2$，其反向的量为 $C J_{ij} A_j B_i/2$。二者之比是 $A_i B_j/(A_j B_i)$。在有 $a\ne b$ 的一维链上，若在 $a,b$ 之间取一割边，由 (5) 及轨迹几何就须有净一的通量，不能把这两个密度直接当成相等。

特别地，令 $M_{ij}$ 和 $j_{ij}$ 为 (5) 最后两行。对任意点表 $f$，
$$
     (f_a-f_b)^2\le
       \left(\sum_{ij}\frac{j_{ij}^2}{M_{ij}}\right)
       \left(\sum_{ij}M_{ij}(f_i-f_j)^2\right).
$$
这里每条无向边取一次。若在三维假设温带中取 $a=0$，送 $b$ 至无穷后令 $f$ 在 $Q_R$ 上为零、在 $Q_{2R}$ 外为一，中间线性过渡，则第二个因子为 $O(R^{1-p})$，$p>1$ 来自[严格幂](../xy/endpoint.md)。这只用 (5) 的同号配对上界及固定平移比。第一个因子可同样只在该壳上求和，因此至少按一个幂增长。还没有用前后两组条件 Ising 速率把这个因子控制在隔离温带所需的温度预算内。
