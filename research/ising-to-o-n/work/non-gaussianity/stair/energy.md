# 同一条真实桥的占用在末图中的磁能量

**研究推导，待复核。** 第一式在任意有限零场铁磁球面图、整数 $N\ge3$ 成立。上界还要求 $N=3,4$。令 $X=\sqrt2 s^3$、$z=s^1+\mathrm i s^2$，各坐标含实际半径。写
$$
    G(i,j)=\langle X_i X_j\rangle=\langle z_i\bar z_j\rangle,\qquad
    K(i,j)=\langle z_i^2\bar z_j^2\rangle .
$$
$w,f$ 为任意非负窗，$\mu_{w f}$ 是[带绝对时间的普通桥](../traceaxis/active.md#普通链的绝对时间)，总质量 $G(w,f)$。以 $I_t$ 为当前格点，$\tau$ 为寿命，$T$ 为整条路径的实际占时，$q_*$ 为扣完 $T$ 的末图平方半径。记 $G_*$ 为该图的磁二点。

## 两次时间标记与一条额外的桥

对任意 $i,j$，
$$
 \boxed{\begin{aligned}
    &\int d\mu_{w f}\int_{0<t<s<\tau}
          \mathbf1_{\{I_t=i,I_s=j\}} G_*(i,j)\,dt\,ds\\
      &\qquad=\tfrac16\langle X_w X_i z_j^3\bar z_i^2\bar z_f\rangle\\
      &\qquad\le C G(w,i)K(i,j)G(j,f) \qquad (N=3,4).
 \end{aligned}}                                                     \tag{1}
$$
特别允许 $i=j$，此时有序标记给 $T_i^2/2$。

确实在两个时间处切开，得到 $w\to i,\ i\to j,\ j\to f$，再在末图加 $i\to j$。四条链用同一份总时间，乘积按配分比约去。用[指定配对的球面切口](../tensor/cut.md#原格点恒等式)，两枚实色标签只能相配，而 $j$ 的三枚 $z$ 必须分别配到 $i,i,f$，六种配对质量相同。每对的坐标内积都是二，故不需再乘常数。这个计数在同点仍成立，因为标签带号且带编号。

取前两轴为一块，其余一块。三、四分量时各块维数都不超过二。给定第一块的平方振幅，两块角度独立，实轴二点是振幅表的递减函数，角荷矩是递增函数，由 Ising 或 XY 的 Ginibre 比较及显式半径因子即可。因此[两块振幅的格条件](../traceaxis/slope.md#其余振幅的条件序)给
$$
     \langle X_w X_i z_j^3\bar z_i^2\bar z_f\rangle
                     \le G(w,i)\langle z_j^3\bar z_i^2\bar z_f\rangle .
$$
在后一表中从 $f$ 与真空作[多标签交换 (4)](../../large-charge/labelexchange.md#多标签交换)。每个伙伴都在 $j$，余下同一个 $K(i,j)$，即得 (1)。把 $w$ 的一枚安排为单独的实轴是为了让三分量时也能拆成这两块。

## 末图上的二次型

写 $aT$ 为任一确定非负向量 $a$ 和时间表的逐点乘积。加总 (1) 两个次序，
$$
   \boxed{\qquad
        \int G_*(aT,aT)\,d\mu_{w f}
           \le C\sum_{i,j}a_i G(w,i) K(i,j) a_j G(j,f).
             \qquad}                                                \tag{2}
$$
左侧允许把每一份时间再乘任意依赖全路及时间位置的 $[0,1]$ 权，因为各项非负。

例如在[三维端点](../../continuity/endpoint.md)上，$R$ 满足 $X_R^{\rm sum}\le C R^3g_R$，记 $Y_R^{\rm sum}=\sum_{i\in Q_R}K(0,i)$。取支在固定倍数 $R$ 盒中的两窗，满足 $\|w\|_\infty+\|f\|_\infty\lesssim R^{-3}/\sqrt{g_R}$。则 $G(w,i),G(i,f)\lesssim\sqrt{g_R}$ 对任意 $i$ 成立。若 $a$ 支在任何一座半径 $r\le R$ 的格盒中，
$$
             \int G_*(aT,aT)\,d\mu_{w f}
                  \lesssim g_R Y_r^{\rm sum}\sum_i a_i^2 .         \tag{3}
$$
这只用[轴值与盒和](../../large-charge/tensorhardy.md#轴值和与盒内和)和行和。特别地，在整份 $Q_R$ 中右侧可取 $C X_R^{\rm sum}Y_R^{\rm sum}$。固定半径上先用有限图式子，再取偶周期热力学极限。固定盒上的被积量有界，若只对有限步列取极限，非负性也足以给出同一上界。

## 停留时间可带对数权

取 $N=3,4$，初图 $q_i=1$，各点入边强度和有共同上界。令 $q_t$ 为读到时刻 $t$ 的余图平方半径。对任意固定 $p\ge0$，在 (2)、(3) 左侧把 $T_i$ 换成
$$
            L_i^{(p)}=T_i(1+\log(1/q_{*,i}))^p                      \tag{4}
$$
只改动常数。特别也可以使用
$$
            \widetilde T_i=\int_{I_t=i}\frac{dt}{q_{t,i}}
                    =\log(1/q_{*,i})\le L_i^{(1)},
$$
最后一步由 $\log x\le x-1$ 对 $x=1/q_{*,i}$ 得到。

为证 (4)，先给 (1) 左侧乘两个对数幂。加入末图上的第四条链以后，四链的剩余量只会更小，所以可把对数改用四条链全读完的剩余量。给定带重数的完整配对，设 $d_i$ 为 $i$ 点的接合数。由[指定链的时间分配](../traceaxis/active.md#普通链的绝对时间)，各个接合占用的参数为一，空槽参数为 $\kappa=N/2$。剩余量不小于空槽，它在给定 $d_i$ 后为 $\mathrm{Beta}(\kappa,d_i)$，$d_i=0$ 时为空槽占满。任意固定对数矩至多为 $C_p(1+d_i)$，例如用 $\kappa>1$ 时倒数的一阶矩。两处对数幂乘积的条件均值由 Cauchy 至多为 $C_p\exp(d_i+d_j)$，也适用于 $i=j$。

在 $i,j$ 各将平方半径乘 $e$，相同时乘两次。在完整配对展开中每个点的每个接合恰好得到一次平方半径因子，外腿也使用新的实际半径。改动的真空配分之比至多为常数，因为只改了两星的边强。因此所需上界是 (1) 中间项在这张新图上的常数倍。对它应用 (1) 末行。新图右侧的两个 $G$ 和一个 $K$ 又分别至多为原来的常数倍。确实由[半径导数 (8)](../traceaxis/slope.md#积分两侧的导数)，固定次数的平衡表 $P$ 有
$$
                  q_i\partial_{q_i}P\le C_{p'} P ,
$$
其中 $p'$ 为正腿数，这里至多为二。沿改动区间积分即得。这样没有对只保留某个经过顺序后的重数另作假设。

## 应用到径向变化

设 $a,v$ 为确定非负权，$u_t=I_t$，$h_t=G_{q_t}(u_t,f)$。给定不预读未来的过程 $0\le\chi_t\le1$，设其非零时总有
$$
                   h_t/q_{t,u_t}\le H
$$
其中 $H$ 是一个常数。在同一条桥上有
$$
 \boxed{\begin{aligned}
   &\int d\mu_{w f}\int_0^\tau
           \chi_t v_{u_t}
                \left|\frac{d}{dt}G_{q_t}(a,f)\right|dt\\
   &\quad\le C H
       \left[\sum_{ij} v_i G(w,i)K(i,j)v_j G(j,f)\right]^{1/2}
                           [G(w,f) G(a,a)]^{1/2}.
 \end{aligned}}                                                      \tag{5}
$$

事实上在活动点 $i=u_t$，以 $\mathcal H_t$ 表当前真实前缀，有
$$
        \tfrac12\langle\bar z_i^2 z_a z_f\rangle_{q_t}
                     = h_t\,\mathbb E[G_*(i,a)\mid\mathcal H_t].
$$
把第一条路径 $i\to f$ 读完，第二条在末图留下即可。时间在停留内部时的平移见[当前点的末图缺口](../traceaxis/charge.md#末图和连续路径)。由[单点导数 (1)](../traceaxis/slope.md#普通两点和一枚标记)，(5) 的左边至多为
$$
      C H\int d\mu_{w f}\int_0^\tau
          \frac{v_{u_t}}{q_{t,u_t}}\,G_*(u_t,a)\,dt
          = C H\int G_*(v\widetilde T,a)\,d\mu_{w f} .
$$
先在末图磁核中取 Cauchy，再在桥测度取 Cauchy。第一份平方由 (4)、(2) 控制。另一份 $\int G_*(a,a)\,d\mu_{w f}$ 取两组正交的磁腿，由[两块振幅的比较](../amplitude/tilt.md#另一块的整张条件矩表)至多为 $G(w,f)G(a,a)$，即证。

(5) 不要求 $v$ 在一整段时间内都启用。反之，$a$ 仍是预先固定的探针。若按终点自选 $a$，直接以每个时刻在已知资料下取期望的步骤不再成立。$H$ 的限制也是对所计的实际活动点逐个提出，还没有从右端本身控制 $H$。
