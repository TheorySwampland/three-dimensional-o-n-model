# 小相关磁窗的共同零点邻域和经验矩

**研究推导，待复核。** 任意有限铁磁球面图，零场，固定整数 $N\ge2$。记 $X=\sqrt2s^1,\ z=s^1+\mathrm i s^2$，端点含实际半径。给定 $k$ 枚非负窗 $f_i$，写 $X_i=X_{f_i}$，$z_i=z_{f_i}$，$G_{ij}=\langle X_iX_j\rangle=\langle z_i\bar z_j\rangle$。只要求
$$
                G_{ii}=1,\qquad
      0\le G_{ij}\le k^{-40}\quad(i\ne j).                         \tag{1}
$$
指数四十只为方便。下文不需磁窗 Wick 假设。

## 结论

写 $L(t)=\log\langle e^{\sum t_i X_i}\rangle$，$L_i(u)=\log\langle e^{u X_i}\rangle$，在零取零。存在绝对常数 $r>0$，使充分大的 $k$ 有
$$
     \boxed{\qquad
       L\ \text{在}\ \max_i |t_i|\le r\ \text{的复多盘上解析},
       \qquad \left|L(t)-\sum_i L_i(t_i)\right|\le C k^{-6}.
             \qquad}                                                \tag{2}
$$
特别地，固定正整数 $d$ 及 $\epsilon>0$，有
$$
    \boxed{\quad
      \Pr\!\left\{
         \left|\frac1k\sum_{i=1}^k (X_i^d-\langle X_i^d\rangle)\right|
                              >\epsilon\right\}
              \le C_{d,\epsilon}\exp(-c_{d,\epsilon} k^{1/(2d)}) .
            \quad}                                                  \tag{3}
$$
允许给每项乘任意确定性实系数，绝对值至多一。真正用到的是任意负幂尾。磁窗很小或高度局域化时，单个 $X_i$ 可以远离高斯。

## 实稳定多项式的一项微分界

设 $P$ 是实稳定多项式，在某一实点 $P\ne0$，取对数导数
$$
           K_{ij}=-\partial_i\partial_j\log P .
$$
则允许重复方向的下列估计成立，也允许局部一致的实稳定极限，
$$
    \boxed{\quad
         K_{ij}\ge0,\qquad
         |\partial_i\partial_j\partial_l\log P|
                       \le2\sqrt{K_{ij}K_{il}K_{jl}} .
         \quad}                                                     \tag{4}
$$
给三个方向各用一枚不同的新变量，依次作用 $1+u\partial_i$、$1+v\partial_j$、$1+w\partial_l$。这保持稳定性，因全部原变量在上半平面时 $\partial_i P/P$ 虚部非正，不能等于 $-1/u$。将原变量特化到所给实点，除以原值，就得到常数项一的实稳定多仿射三变量式。每枚方向只取一次的对数导数恰是原式相应对数导数，哪怕原方向重复也成立。

对新式 $Q$，沿 $u=v=0$ 的 Rayleigh 差 $Q_uQ_v-Q Q_{uv}$ 对实 $w$ 非负，可直接看双仿射式的一根作为另一变量的分式。写 $a=Q_w(0)$，$T=\partial_i\partial_j\partial_l\log P$。这个差展开为
$$
         K_{ij}(1+aw)^2-Tw(1+aw)+K_{il}K_{jl}w^2 .
$$
常数项给第一式，再齐次化并取判别式得第二式。逼近极限在分母非零处可逐次求导。

固定实向量 $q\ge0$，考虑 $P(-s q)$ 从 $s=0$ 到首个零点以前的实线段，$P(0)=1$。令 $D(s)_{ij}=\sqrt{K_{ij}(-s q)}$，平方根逐项取。由 (4)
$$
         D(s)\ \le\ D(0)+\int_0^s
                    D(a)\operatorname{diag}(q)D(a)\,da             \tag{5}
$$
逐项成立。零点处可先对 $\sqrt{K_{ij}+\eta}$ 微分再送 $\eta\downarrow0$。这里说的零点是 $K_{ij}$ 为零，仍在 $P\ne0$ 的区间。

若 $\|q\|_\infty\le1$，$D(0)$ 行和至多 $C_0$，则在 $s\le 1/(2 C_0)$ 行和至多 $2C_0$，由标量微分比较即得。$\log P(-s q)$ 的二阶导数因此有界，沿这段没有零点。更具体地，若 $D(0)$ 的非对角行和至多 $\delta$，则在同一段该行和至多 $C\delta$。因为乘积矩阵的非对角行和上界为原矩阵最大行和乘最大非对角行和再乘二，代入 (5) 用积分比较。这些结论也适用于从原点沿任意 $q'$ 且 $0\le q'\le q$ 的线段。

## 稀疏表在零源的矩阵

用[固定反号源的稳定逼近](../reconnect/pin.md#钉点后的同号源)，对任意 $0\le q_i\le1$ 取
$$
       P(p;q)=\left\langle
           \exp\left(\sum_i p_i z_i+\sum_i q_i\bar z_i\right)
                              \right\rangle .
$$
关于 $p$，它是非负系数实稳定多项式的局部一致极限，且 $P(0;q)=1$。记 $a_i=\sum_jG_{ij}q_j$。在 $p=0$，
$$
     K_{ij}=a_i a_j-\tfrac12
                    \left\langle z_i z_j(\sum_l q_l\bar z_l)^2\right\rangle .
$$
对 $i\ne j$，[空背景四标签式 (1)](../../large-charge/labelexchange.md#三角不等式)给
$$
          \left\langle |z_i|^2 |z_j|^2\right\rangle
                      \ge (1-G_{ij})^2.
$$
这里窗可以涂抹。对四个点腿先取平方根三角式，再在各自对应的窗权乘积下取二范数即可。所有核非负。于是令 $\gamma=k^{-40}$，
$$
       0\le K_{ii}\le a_i^2,\qquad
       0\le K_{ij}\le(q_i+k\gamma)(q_j+k\gamma)
                     -q_iq_j(1-\gamma)^2\lesssim k\gamma
                                        \quad(i\ne j).              \tag{6}
$$
$D(0)$ 的行和一致有界，非对角行和至多 $C k\sqrt{k\gamma}$。故在一个统一的小负立方体 $-r_0\le p_i\le0$ 上，(5) 保证非对角 $K$ 的行和至多 $C k^3\gamma$。这些估计只需在固定 $q$ 下对 $p$ 应用。

逐坐标积分混合二阶偏导，得
$$
      \left|\log P(p;q)-\sum_i\log P(p_i e_i;q)\right|
                                  \le C k^4\gamma .                 \tag{7}
$$
例如在第 $i$ 个坐标的单独一阶积分和已有背景下的一阶积分之间，沿已有背景的直线插值，故能用整行的上界。还要把第 $i$ 项中的 $q$ 换成 $q_i e_i$。由同号源逐次 Rayleigh 比较，
$$
             [p_i^m]P(p_i e_i;q)\le a_i^m/m! .
$$
为控制差，沿 $q$ 中其它坐标的非负增量，在每个 $m$ 的系数中保留至少一根异位负腿。对这 $m$ 根负腿用[同号标签乘积上界](../traceaxis/direction.md#一条可用的多标签比较)，固定正源为 $z_i$，逐根添加，得到
$$
       0\le [p_i^m]\big(P(p_i e_i;q)-P(p_i e_i;q_i e_i)\big)
                            \le (a_i^m-q_i^m)/m!.
$$
确实 $\langle z_i^m \bar z_{j_1}\cdots\bar z_{j_m}\rangle/m!\le
\prod_a G_{i j_a}$。在 $|p_i|\le r_0$ 缩小 $r_0$ 后，两份单变量配分距一均小于 $1/2$，两对数之差为 $O(k\gamma)$。从而 (7) 的右端也适用于全部改成单窗配分以后。

## 从一条实线到复多盘

对实向量 $h\in[0,1]^k$，取 $q=h/\sqrt2$。因正负荷配平，
$$
       \left\langle e^{z\sum h_i X_i}\right\rangle=P(z^2q;q).
$$
右侧作为 $z^2$ 的函数是非负系数实负根多项式的极限。由 (5) 在 $|z^2|\le r_0$ 无零点。令
$$
       D_h(w)=\log P(wq;q)-\sum_i\log P(wq_i e_i;q_i e_i)
$$
在 $|w|\le r_0/2$ 满足 $|D_h(w)|\le C k$。可用单窗的[负根乘积](../traceaxis/tilt.md#与普通源相同的交错)，全部根的倒数之和连同指数项由一次系数 $\sum_i q_i a_i=O(k)$ 控制。又在 $-r_0/2\le w\le0$ 有 $|D_h(w)|\le C k^{-36}$。

给出把后一小量传到复盘的数值余量。令 $r_1=r_0/256$，截取 Taylor 级数到 $m=\lceil4\log_2 k\rceil$ 次。$|w|\le r_1$ 上余项至多 $C k\,128^{-m}$。在实区间 $[-r_1,0]$ 控制该多项式后，换到 $|w|\le r_1$ 至多付 $C8^m$，因映到 $[-1,1]$ 后复自变量模至多三，Chebyshev 展开系数至多实上界的两倍，而 $|T_j(z)|\le7^j$ 于 $|z|\le3$。所以
$$
        \sup_{|w|\le r_1}|D_h(w)|\le C k^{-8}.
$$
每个 $[w^j]D_h$ 是 $h$ 的 $2j$ 次齐次多项式。对任意 $m$ 次齐次多项式 $Q$，从 $[0,1]^k$ 的上界延到复单位多盘只损失 $C^m$。先用 $Q((\mathbf1+t a)/2)$ 的最高次系数延到实单位立方体，$t\in[-1,1]$，再用 $Q((a+t b)/2)$ 在 $t=\mathrm i$ 的值延到复立方体，均由同一 Chebyshev 展开即得。结合 Cauchy 系数界，将半径再缩小绝对倍数后逐次求和，证明 (2)。得到的对数级数指数化与原生成式在零邻域相同，因此也在整个小盘上相同。

## 对数比如何控制经验高矩

固定 $d$，$|a_i|\le1$，置
$$
      \phi_i(x)=1+t a_i x^d+t^2 a_i^2 x^{2d},\qquad
      \mathcal L_i P=P(0)+t a_i P^{(d)}(0)+t^2 a_i^2 P^{(2d)}(0) .
$$
单窗矩有一致高斯上界，故 $W_i=\langle\phi_i(X_i)\rangle=1+O_d(t)$，且 $\phi_i>0$。记 $Z_i=e^{L_i}$。对 $t>0$ 充分小，线性泛函
$$
                     P\longmapsto \mathcal L_i(Z_iP)/W_i
$$
在解析函数上是一份半径 $r/2$ 圆周的概率积分。确实常数项取一，单项式 $z^j$ 的值 $a_{ij}$ 在 $1\le j\le2d$ 是 $O_d(t)$，更高次为零。使用相对于均匀角度的密度
$$
     1+2\Re\sum_{j=1}^{2d} a_{ij}(2/r)^j e^{-\mathrm i j\theta}
$$
即可，$t$ 充分小时该密度非负。故对 $\exp(L-\sum_i L_i)$ 取这些泛函的乘积，不产生随 $k$ 增长的放大。由 (2) 得
$$
     \left\langle\prod_i\phi_i(X_i)\right\rangle
            \le e^{C k^{-6}}\prod_i W_i
            \le\exp\!\left(t\sum_i a_i\langle X_i^d\rangle+
                                     C_d k t^2+C k^{-6}\right).
$$
取 $t=k^{-1/2}$。当全部 $|X_i|^d\le1/t$，由 $1+y+y^2\ge e^y$ 于 $|y|\le1$，左侧的被积量至少是 $\exp(t\sum_i a_i X_i^d)$。该事件外的概率至多 $2k e^{-k^{1/d}/2}$，用单窗高斯界。因此指数 Markov 和同时替换 $a_i\mapsto-a_i$ 给出 (3)。
