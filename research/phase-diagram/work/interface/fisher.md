# 任意边界不唯一要求分离层上的相对 Fisher 信息偏小

**研究推导，待复核。** 取三维最近邻球面模型，任意有限 $N\ge2$、$\beta>0$。以下判据针对**全部** Gibbs 态，不假设异常呈线状分布。参考态记为 $\pi$。若 $m_*=0$ 则取唯一平移不变态。把每条穿过立方盒表面的边插入一根高斯向量。信号沿边移动的整个过程中，相对熵的下降率恰为同一份观测律的相对 Fisher 信息的一半。做法与[中心核的移动窗口](../../../ising-to-o-n/work/center-kernel/shift.md)有关，这里用连续参数把两侧信息差改写为精确等式。

## 可直接检验的层律

令 $Q_r=[-r,r]^3\cap\mathbb Z^3$，$E_r$ 是只有一个端点在 $Q_r$ 的格边，统一定向为 $i\to j$，$i\in Q_r$。取独立的标准 $N$ 维高斯 $g_e$，独立于所有自旋。对 $t>0$，观测
$$
            Y_e(t)=t s_i+\beta s_j+\sqrt t\,g_e,\qquad e=ij\in E_r .
$$
由任意 Gibbs 态 $\nu$ 抽自旋所得的联合向量密度记为 $p_{\nu,r,t}$。省略 $r,t$ 时不变更两者。对 $\eta$ 另一任意 Gibbs 态，置
$$
 \begin{aligned}
       d_r&=D(\eta_{Q_r}\Vert\pi_{Q_r}),\qquad
       D_r(t)=D(p_\eta\Vert p_\pi),\\
       I_r(t)&=\int p_\eta(y)
          \left|\nabla_y\log\frac{p_\eta(y)}{p_\pi(y)}\right|^2dy .
 \end{aligned}
$$
则
$$
 \boxed{\quad d_r\le D_r(t)\le d_{r+1},\qquad
                -2D'_r(t)=I_r(t).\quad}                             \tag{1}
$$
上界可略改进。$t\downarrow0$ 的相对熵极限是 $E_r$ 的全部外端点上两律的相对熵，$t\to\infty$ 则恰为 $d_r$。

给 $p_{\pi,r,t}$ 取对数 Sobolev 常数 $C_r(t)$，约定
$$
   D(q\Vert p_{\pi,r,t})\le C_r(t)
          \int q\left|\nabla\log(q/p_{\pi,r,t})\right|^2 .
$$
只要对所有 $q=p_{\eta,r,t}$ 成立就够。可用任意可测上界。对固定 $0<a<b<\infty$ 定义
$$
                  c_r=\frac12\int_a^b\frac{dt}{C_r(t)} .
$$
有如下充分条件
$$
    \boxed{\qquad
          \limsup_{L\to\infty}\left[\sum_{r=1}^L c_r-2\log L\right]
              =+\infty
        \quad\Longrightarrow\quad |\mathcal G_\beta|=1 .
    \qquad}                                                        \tag{2}
$$
例如固定区间上 $C_r(t)=o(r)$ 一致就够。反之若 $\eta\ne\pi$，则对所有充分大的 $L$，
$$
   \sum_{r=r_0}^L \int_a^b \frac{I_r(t)}{D_r(t)}\,dt
                   \le 4\log L+O(1),                               \tag{3}
$$
其中 $r_0$ 选到 $d_{r_0}>0$。因而在以 $dr/r$ 加权的正比例大尺度和 $t$ 上，这些实测似然比的熵除以信息至少是固定正倍的 $r$。这里没有证明所需的对数 Sobolev 上界。

## 连续插入的推导

将 $u=(s_i:e=ij\in E_r)$、$v=(s_j:e=ij\in E_r)$ 按边列出，允许同一内端点重复。以 $\gamma_t$ 记协方差 $tI$ 的中心高斯密度。逐边展开得到
$$
    \gamma_t(y-tu-\beta v)
      =\gamma_t(y)\exp\left\{
       y\cdot u+\frac\beta t y\cdot v-\beta u\cdot v
           -\frac{t+\beta^2/t}{2}|E_r|\right\}.
$$
$-\beta u\cdot v$ 恰好消去所有穿边的原作用。故给定观测及全部盒外数据时，盒内为自由盒加边场 $y\cdot u$，完全不读外界，也不读 $t$。记它的 $u$ 均值为 $B(y)$。给定 $y$ 后的同一条件律也适用。先由盒外端点用 Gibbs 条件补入盒内并生成 $y$，再由 $y$ 单独恢复盒内，均为两态的共同通道，得 (1) 的两界。

对固定 $u,v$ 的高斯密度有
$$
        \partial_t\gamma_t(y-tu-\beta v)
            =\tfrac12\Delta_y\gamma_t(y-tu-\beta v)
                              -u\cdot\nabla_y\gamma_t(y-tu-\beta v).
$$
积分后两态满足完全相同的方程
$$
        \partial_t p_\nu=\tfrac12\Delta p_\nu
                                       -\operatorname{div}(B p_\nu).
$$
对相对熵微分并分部积分一次，漂移项相消，扩散项恰为 $-I_r(t)/2$。固定 $r$ 和 $t$ 的正紧区间上，高斯均值一致有界，所有所用导数有高斯尾乘多项式的上界，两密度的比又受原有限窗自旋密度比的常数控制，故各步成立。另有实际读法
$$
       \nabla\log(p_\eta/p_\pi)=
          \frac\beta t\big(\mathbb E_\eta[v\mid y]
                          -\mathbb E_\pi[v\mid y]\big).
$$
这是两个向外的条件均值在同一组 $y$ 上的差。若直接读离散层自旋，各外邻的条件律通常相关，逐个点用 Pinsker 不能免费对平方差求和。

当 $t\downarrow0$，$Y(t)$ 趋于 $\beta v$，相对熵下半连续及刚才的外端点上界给出所称极限。另一端对 $Y(t)/t$ 用下半连续只给下界。为得上界，保留 $u$ 以及 $Y(t)/\sqrt t-\sqrt t\,u$。$u$ 的相对熵等于 $d_r$，因为给定内端点后更内的条件律相同。对给定 $u$，后者是标准高斯加 $\beta v/\sqrt t$，两份移位任意耦合，凸性给条件相对熵上界 $2\beta^2|E_r|/t$。丢去 $u$ 并恢复观测，得极限。

## 对数累积

若 $d_{r_0}>0$，由 (1)
$$
      \frac12\int_a^b\frac{I_r(t)}{D_r(t)}\,dt
           =\log\frac{D_r(a)}{D_r(b)}
           \le \log\frac{d_{r+1}}{d_r} .
$$
按 $r$ 累加，用条件权比较的 $d_{L+1}\le C_\beta(L+1)^2$，即得 (2)–(3)。更具体地，对任意 $K>0$，在 $r_0\le r\le L$、$a\le t\le b$ 用权 $dt/r$，$rI_r(t)>K D_r(t)$ 的相对份额至多 $4/[K(b-a)]+o(1)$。可固定足够大的 $K$。

## XY 下线性试验不够

在 XY 的 $0<\beta\le\beta_c$ 上，由[普通二点严格幂](../xy/endpoint.md#结论)，对 $t\in[a,b]$，$p_{\pi,r,t}$ 的协方差算子范数一致至多
$$
                         C_{a,b,\beta} r^{1-\epsilon}
$$
其中 $0<\epsilon<1$ 固定。确实任一内外端点周围半径 $l$ 的立方体中只有 $O(l^2)$ 个端点，重数有界。逐行按二进带求和，再加高斯方差即可。由[任意外角的逐荷比较](../../../ising-to-o-n/work/ising-ii/annulus/twist.md#任意角度与全对齐比较)及无磁化时的全正极限，同一协方差上界也适用于所有 $p_{\eta,r,t}$。因此，若存在异态，(3) 迫使一批分离层上的非线性似然比突破普通线性方差给出的尺度，至少差一个严格的距离幂。单独的线性方差上界没有给出 (2)。
