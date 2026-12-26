# 用同一张独立稀疏表复现整条磁化曲线

**研究推导，待复核。** 三维普通自由盒 $\Lambda_L=Q_L$，固定有限 $N\ge4$，$m_*(\beta)=0$。取 $S=Q_{\lfloor L/8\rfloor}$，$h_*=A(\log L/L)^{3/2}$，$A>0$ 固定。全表场 $hY$ 只加在 $S$ 上，记根 $x$ 的磁化为 $m_x(h)$。这里 $x$ 是任意预先选定的点。以下抽样不用读自旋，也不用按配分加权。

在 $S$ 上各自独立抽 $\operatorname{Pois}(\lambda)$ 枚标记，$\lambda=4h_*$。可直接保留所得的表，也可选定 $0<a<1/2$，令
$$
                 r=\lfloor L^{1/2-a}\rfloor ,
$$
同时删去每枚在 $\ell^\infty$ 距离 $r$ 内有另一枚的标记，包括同点重复。将所选的表记作 $k$。在原零场图上乘
$$
                  \prod_j(1+sY_j)^{k_j},\qquad
                          s=h/\lambda\in[0,1/4]
$$
再归一，记根磁化为 $m_x(k,s)$。写 $D=h\partial_h=s\partial_s$。

## 一致误差

令 $\theta_0=7/135$，取
$$
        0<\epsilon<\frac{3\theta_0^2}{2(1+\theta_0)},\qquad
        0<c<\frac14\min(\epsilon,3a).
$$
不作近邻删除时可忽略 $3a$。对任意固定非负整数 $q$，以趋于一的概率有
$$
 \boxed{\quad
    \sup_{0<h\le h_*}
        |D^q(m_x(k,h/\lambda)-m_x(h))|\le L^{-c}.
       \quad}                                                       \tag{1}
$$
总数以趋于一的概率不超过 $C L^{3/2}\log^{3/2} L$。同时，可在两种模型上另乘同一个固定局部实场权 $b$ 再归一，要求 $b$ 垂直于空轴 $X\perp Y$。对应的 $\langle X_x^2\rangle_b$ 也满足 (1) 的 $q=0$ 版本。

这与[按配分抽标记](marks.md)不同。这里一张独立表同时比较全部 $h$，而非只在抽样时用的场处有正确的混合平均。证明先以有限图上的小磁化点为供给区，再用格点压强限制其它位置。

## 逐步读出标记

以下先允许 $N\ge3$，任意有限铁磁球面图，$x$ 的总入射强度有固定上界。$S$ 暂为任意非空供给区，各点场强同为 $h=\lambda s$，$0<s\le1/4$。固定 $p\ge2$，记
$$
        \omega_p=\left(\sum_{j\in S}m_j(h)^p\right)^{1/p}.
$$
先在真实场 $h$ 下抽自旋。给定自旋，在 $j\in S$ 取独立的 Poisson 时钟，速率 $\lambda(1+sY_j)$，时间为 $0\le u\le1$。到时刻 $u$ 记录的表记作 $K$，自旋的后验正比于零场图乘
$$
             e^{(1-u)h\sum_{j\in S}Y_j}
                       \prod_{j\in S}(1+sY_j)^{K_j}.
$$
写 $m_i,T_{ij}$ 为此时的条件均值 $\langle Y_i\rangle,\langle X_iX_j\rangle$，令
$$
              H_i=h\sum_{j\in S} T_{ij}.
$$
三者都是鞅，且 $H_i(0)=m_i(h)$。确实，后验历史只通过当前计数进入似然。在未读自旋时，时钟的可预测速率为 $\lambda(1+s m_j)$，事件发生时任一读数 $\langle F\rangle$ 的跳量为
$$
            \frac{s\operatorname{Cov}(F,Y_j)}{1+s m_j}.
$$
所有 $m_j\ge0$，由给定绝对值后的铁磁符号展开得到。用 $K-j$ 表示去掉一枚标记，上标 $-j$ 为去掉后的读数。由[转动恒等式 (3)](marks.md#固定标记时的微分)及剩余真实场，
$$
       m_i=(1-u)H_i+
                  \sum_{j\in S}\frac{s K_j T_{ij}^{-j}}{1+s m_j^{-j}}.
                                                                    \tag{2}
$$
单独增删一枚标记使任意 $T_{il}$ 及 $H_i$ 至多改变固定倍数，因给定 $X$ 正交补后符号二点非负。在固定时间，$K$ 相对独立 $\operatorname{Pois}(u\lambda)$ 的密度正比于后验权的零场积分，故
$$
        \mathbb E[K_j F(K-j)]
             =u\lambda\,\mathbb E[(1+s m_j)F(K)]                  \tag{3}
$$
对任意非负表函数 $F$ 成立。

## 供给区的横向响应

有
$$
       \boxed{\quad \sup_{0\le u\le1}
         \mathbb E\sum_{i\in S} H_i^p\le C_p\omega_p^p .\quad}        \tag{4}
$$
先注意对任意 $i$ 和 $v\ge1$，
$$
                   \mathbb E H_i^{v+1}\le C_v\mathbb E H_i^v .
                                                                    \tag{5}
$$
当 $u\le1/2$，(2) 给 $H_i\le2$。其余时间，在 (2) 的标记和乘 $H_i^v$ 后取期望，把 $H_i^v$ 降到固定倍的 $(H_i^{-j})^v$，用 (3) 得下界 $c_v u\mathbb E H_i^{v+1}$，而左侧不超过 $\mathbb E H_i^v$。

由[双端平方根比较](../sign/julia.md#同时在接收端加一个独立变量)对额外 $Y_j$ 场取导，
$$
   |\operatorname{Cov}(X_iX_l,Y_j)|\le2\sqrt{T_{il}T_{ij}T_{lj}} .
$$
所用的锥稳定性容许固定仿射权，见[保留辅助变量](knob.md#保留辅助变量)。将 $l$ 按权 $h$ 求和，Cauchy 得 $H_i$ 跳量平方至多 $4s^2 H_i T_{ij} H_j$。将幂函数应用于鞅 $H_i$，补偿项由固定倍跳幅及 Taylor 公式控制。因此
$$
    \frac{d}{du}\mathbb E\sum_{i\in S}H_i^p
       \le C_p s\,\mathbb E\sum_{i,j\in S}
                         h H_i^{p-1} T_{ij} H_j
       \le C_p s\,\mathbb E\sum_{i\in S}H_i^{p+1}.
$$
末步用 Young 不等式及 $T$ 对称。有限图上所有读数有界，跳速率有限，亦可直接对时间积分。由 (5) 及 Gronwall 得 (4)。

记 $M=\max_{j\in S}H_j$。由 (4) 有 $\mathbb E M^2\le C_p\omega_p^2$。由[仿射权接合 (2)](knob.md#接合)，$T_{xj} H_x\le C H_j$，故
$$
                       h\sum_{j\in S}T_{xj}^2\le C M .
$$
根磁化跳量的绝对值不超过 $sT_{xj}$，见[最后一轴的协方差支配](../../../ising-to-o-n/work/continuity/last-axis.md#两个比较)。以 $K(1)$ 记最后的表，累计跳量平方得
$$
           \mathbb E|m_x(K(1),s)-m_x(h)|^2\le C_p s\omega_p .         \tag{6}
$$
对有 $b$ 的对角读数，在原联合律上乘 $b$ 权再归一，密度比有固定上下界。此时后验多同一权，跳速率至多 $2\lambda$，分母至少 $1-s$。由平方根比较及符号二点的有界重权，跳量至多 $C_b s T_{xj}$，右边仍是没有 $b$ 的核。故 (6) 也对这两份对角读数的差成立，常数可依赖 $b$。

## 删掉额外的时钟

在没有观察自旋的滤过中，将可预测速率分为 $\lambda$ 与 $\lambda s m_j$。可以从独立的速率 $\lambda$ 的基础时钟出发，另取相互独立且独立于基础时钟的速率 $\lambda s$ 的候选时钟。每次候选到达时以此前的 $m_j$ 为概率接受。合并后的表过程与原 $K$ 同律，因为给定历史时下次到达的时间和标号分布由上述速率确定。基础表为 $B$，接受的额外标号集为 $\mathcal E$。在这种构造中，合并后的读数仍是鞅，因下一次到达的合并速率不变。

把终点的 $K(1)$ 简记为 $K$。写 $T^K,T^B$ 为这两张表在共同参数 $s$ 下的核。则
$$
 \begin{aligned}
       \mathbb E\sum_{a\in\mathcal E}sT^K_{x,j(a)}
         &\le C s\int_0^1\mathbb E\sum_{j\in S}
                          h m_j T_{xj}\,du \\
         &\le C s\int_0^1\mathbb E\sum_{j\in S}
                          h H_j T_{xj}\,du
          \le C_p s\omega_p .                                      \tag{7}
 \end{aligned}
$$
第一步用鞅性质，把每一笔的终点核换为接受后的即时核，再换成固定倍的接受前核，按速率积分。第二步将 (2) 用在 $\mathbb E m_j T_{xj}$，标记项中的 $T_{xj}$ 换成固定倍的删标记核后用 (3)。最后用 $M H_x$ 的期望，按 (4)、(5) 及 $\mathbb E H_x=m_x(h)\le1$ 即得。

另一端直接放大到全部候选，利用其独立性，
$$
      \mathbb E\sum_{a\in\mathcal E}sT^B_{x,j(a)}
                  \le s\mathbb E\sum_{j\in S}h T^B_{xj}\le C s .
$$
确实独立 Poisson 表有
$\mathbb E\sum_j h T^B_{xj}=\mathbb E\sum_j s B_j T^{B-j}_{xj}$，由 (2) 在 $u=1$ 时的恒等式至多为 $1+s$。故由[仿射权双端比较 (1)](knob.md)和 Cauchy，
$$
               \mathbb E|m_x(K,s)-m_x(B,s)|\le C_p s\sqrt{\omega_p}.
$$
对有 $b$ 的对角读数用同一双端比较，再按固定倍去掉 $b$，得同样的界。于是连同 (6)，**独立**表相对于真实场的平均绝对误差均不超过 $C_{p,b}\sqrt{s\omega_p}$。

## 强制空间分离

回到三维，仍可取任意 $S$。将独立表 $B$ 按篇首规则删去近邻标记，剩下 $D=D(B)$。记
$$
             \rho=\lambda(2r+1)^3,\qquad
             A_D=\mathbb E\sum_{j\in S}hT^D_{xj}.
$$
只在 $\rho$ 足够小时使用。给 $B$ 添加一枚标记，剩余表至多改变固定枚。确实原先保留的点两两距离大于 $r$，在所加点的 $r$ 邻域内至多有固定数目的这类点，其余均不会失去保留资格，原先已被删去的也不会变成保留。因此添加一枚或两枚后，$T^D_{xj}$ 一致可比。

在 $A_D$ 中，若 $j$ 的闭 $r$ 邻域内原来没有标记，给 $j$ 添一枚恰得到 $D+\delta_j$。由独立 Poisson 加点公式，
$$
 \mathbb E\sum_j h T^D_{xj}\mathbf1_{\{B(B_r(j))=0\}}
      =\mathbb E\sum_j s D_j T^{D-j}_{xj}\le1+s .
$$
这里 $B(B_r(j))$ 是该格球中的原始计数。补集项用该计数代替指示，再用加点公式及固定倍比较，得上界 $C\rho A_D$。故 $A_D\le C$。

删除的每枚标记都能找到距离至多 $r$ 的另一枚标记作证。按有序二元组求和，允许同点的两枚不同标记，使用两次加点公式及上述固定倍比较，得
$$
 \mathbb E\sum_{a\in B\setminus D}s
                (T^D_{x,j(a)}+T^B_{x,j(a)})
          \le C \rho\,\mathbb E\sum_{j\in S}h(T^D_{xj}+T^B_{xj})
          \le C\rho .
$$
因此删除的平均绝对误差为 $O_b(\rho)$。对不删除或删除后的表 $k$，统一有
$$
       \boxed{\quad
         \mathbb E |m_x(k,s)-m_x(h)|
                \le C_p(\sqrt{s\omega_p}+\rho).
                \quad}                                              \tag{8}
$$
不删除时置 $\rho=0$。有 $b$ 的对角读数同样成立，常数可依赖 $b$。

## 由格点压强得到全段误差

现在使用篇首设定。按[低磁化供给区 (1)–(2)](../centerstep/supply.md)，对给定 $\epsilon$ 可去掉一个确定集 $F\subset S$，使 $h_*|F|=o(1)$，整个区间内剩余各点的磁化至多 $2L^{-\epsilon}$。这里的剩余点界适用于将 $F$ 场完全撤去后的图。下文需要对撤去 $F$ 的真实场代价作稍精细的估计。

取 $\alpha<\theta_0$ 充分接近 $\theta_0$，使 $p_0=1+1/\alpha$ 满足 $p_0\epsilon<3\alpha/2$。在原图上[同一处的 (1)](../centerstep/supply.md#对偶场估计)给
$$
                h_*\sum_{j\in S}m_j(h)^{p_0}
                      \le L^{-3\alpha/2+o(1)}
                      \le L^{-p_0\epsilon}.
$$
因此整个区间上
$$
             h\sum_{j\in F}m_j(h)
                \le (h_*|F|)^{1-1/p_0}L^{-\epsilon}\le L^{-\epsilon}.
$$
按[删除预算 (4)](perforate.md#删除预算)后的相对熵估计，去掉 $F$ 上的场对两种真实读数都只付 $O_b(L^{-\epsilon/2})$。独立抽样以概率 $1-o(1)$ 在 $F$ 上根本没有标记。故可在这个事件下工作，其余点仍独立，在 $S\setminus F$ 上用 (8)，取 $p$ 充分大，从而 $\omega_p\le C L^{3/p-\epsilon}$，而 $\rho\le L^{-3a+o(1)}$。

先取 $c<c'<\min(\epsilon,3a)/4$。在 $L^{-8}\le h\le h_*$ 按 $\log h$ 取间距 $L^{-c'}$ 的网，网点数为 $O(L^{c'}\log L)$。由 (8) 及 Markov 估计，取 $p$ 足够大，以趋于一的概率所有网点误差都至多 $L^{-c'}$。真实与标记磁化都满足 $|Dm|\le m\le1$，见[标记微分 (3)](marks.md#固定标记时的微分)。对角读数的 $D$ 导数由[同文 (5)](marks.md#固定标记时的微分)或[真实场的平方根比较](../sign/julia.md)也有统一上界。故可填满网间区。总数界由 Poisson 尾成立，在该事件下，$h\le L^{-8}$ 时两种倾斜的对数权绝对值都是 $O(L^{-5})$。这就给出整个区间 $O_b(L^{-c'})$ 的误差。

最后说明磁化的高阶导数。零场球面图对各点的 $Y$ 场有右半平面无零的多项式逼近，见[实铁磁图](../../../ising-to-o-n/work/continuity/cone-source.md#实铁磁图)。在标记图上对每枚标记作用 $1+s\partial_{y_j}$，其中 $y_j$ 是该点的实场源变量。只要 $\Re s>0$，这保持各变量的右半平面无零性，因为 $\partial_{y_j}\log Z$ 的实部非负。保留根处临时源，余场特化到零，再求根源的对数导数并将源归零。各步均可先取正源后传极限，且配分在正 $s$ 时严格正。故 $s\mapsto m_x(k,s)$ 在右半平面全纯且实部非负。真实场 $h\mapsto m_x(h)$ 同理。取实点为中心、半径为该点一半的圆盘，按 Schwarz 引理或正实部函数的系数界得到各固定阶的 $D$ 导数绝对值至多 $C_q$，因实点上值在 $[0,1]$ 内。

在 $\log h$ 上对误差取任意固定的 $n>q$。用向左等距的 $n$ 点插值及 $n$ 阶 Taylor 余项，步长 $L^{-c'/n}$，可得 $q$ 阶导数误差为 $O_n(L^{-c'(1-q/n)})$。取 $n$ 足够大即得 (1)。

## 反向段

若普通自由盒真有[固定中心异常](reverse.md)，取 $A$ 充分大。由[远处加场 (2)、(5)](perforate.md#每一份保留表上的反向斜率)在中心子盒上应用，存在 $h_p\ge L^{-3}$，使 $m_x(h_p)\ge c_x/\log L$，而 $m_x(h_*)\le C_\theta h_*^\theta$，$0<\theta<\theta_0$。取 $0<d<d'<c$ 及 $0<\delta< (d'-d)/2$。则以趋于一的概率，在一组 $dh/h$ 长度至少 $c_1\log L$ 的场上，同时有
$$
 \begin{gathered}
           L^{-d'}\le m_x(h)\le L^{-d},\qquad
           Dm_x(h)\le-\delta m_x(h),\\
           m_x(k,h/\lambda)=(1+o(1))m_x(h),\qquad
       Dm_x(k,h/\lambda)\le-(\delta-o(1))m_x(k,h/\lambda).
 \end{gathered}
$$
确实在 $[h_p,h_*]$ 上将 $\log m_x(h)$ 截在 $-d'\log L$ 与 $-d\log L$ 之间。净下降为 $(d'-d)\log L$，全长至多 $(3/2+o(1))\log L$，对数导数绝对值至多一。故第一行要求的时长成立，第二行直接用 (1)。这样把反向段转到了相距至少 $L^{1/2-a}$ 的稀疏标记上。这里尚未排除远端标记经原图相互影响所造成的负响应。
