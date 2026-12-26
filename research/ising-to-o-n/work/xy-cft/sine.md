# 正场中各阶正弦的同一质量和标记桥

**研究推导，待复核。** 先在任意有限零场铁磁 XY 图上加第一分量非负场 $h$。底自旋为单位向量 $s=(X,Y)=(\cos\theta,\sin\theta)$，写 $z=e^{\mathrm i\theta}$。给两点 $x,y$ 及两正整数 $k,l$，置
$$
       S_{kl}(x,y)=\langle\sin(k\theta_x)\sin(l\theta_y)\rangle_h,
                    \qquad K_h=S_{11}.
$$
本页以横向二点从两侧比较各阶正弦的配对。齐次场下每对正整数的混合正弦二点都读出同一个精确指数质量。常数在场趋零时不一致，故没有从这个同一性得到临界小场的下界。

## 从一枚横向开路读取高谐波

记 $\mu_{xy,h}$ 为[横向实色路径](../lee/screen.md#任意源的不等式)的未归一正测度，质量 $K_h(x,y)$。除步列外也保留路径留下的振幅表 $p$。下标 $p,h$ 表边与场改成 $J_{ij}p_i p_j,h_i p_i$，角度记号仍为单位角。写
$$
                 M_{ab}(p)=p_x^a p_y^b
                     \langle z_x^a\bar z_y^b\rangle_{p,h}
                       \qquad (a,b\ge0).
$$
则
$$
  \boxed{\quad
       \max(k,l)\int M_{k-1,l-1}(p)\,d\mu_{xy,h}
             \ \le\ S_{kl}(x,y)\
             \le kl\int M_{k-1,l-1}(p)\,d\mu_{xy,h}
             \le kl K_h(x,y) M_{k-1,l-1}(\mathbf1) .
       \quad}                                                       \tag{1}
$$
特别在任一端阶数为一时有等式 $S_{k1}=k\int M_{k-1,0}\,d\mu_{xy,h}$。$M$ 对各振幅非负且单调不减，因为加入公共幽灵点，添相应荷后即为普通角荷矩，由 Fourier 展开及 Ginibre 得到。

证明时将 $z,\bar z$ 分别写成与 $(1,\mathrm i),(1,-\mathrm i)$ 的双线性内积，给外腿各自编号。在所有边和场上展开，用单位圆上每 $2m$ 根腿的积分为各配对之和乘 $1/(2^m m!)$。闭圈给二，场端方向是 $(1,0)$。同一方向的两枚复腿直接配到一起得零，异向得到二。记 $\langle z_x^k\bar z_y^l\rangle_h$ 的展开中恰有 $r$ 条复腿间的直接路径的真空归一权为 $A_r$，其中路径均从 $x$ 到 $y$，未互连的复腿只可接到场端。于是
$$
       2 S_{kl}=\langle z_x^k\bar z_y^l\rangle_h-
                        \langle z_x^k z_y^l\rangle_h
                    =\sum_{r=1}^{\min(k,l)} A_r .
$$

在第一项标出一条直接路径，选两端有 $kl$ 种，内积二改成两枚 $Y$ 腿的内积一，余下的标签照原法配对。按[单路消去](../lee/screen.md#任意源的不等式)得到
$$
        \frac12\sum_r r A_r
                     =kl\int M_{k-1,l-1}(p)\,d\mu_{xy,h}.
$$
包括 $x=y$ 的零步路径。已标路径在一处取走 $n$ 对，余 $m$ 对的场、边及外腿，局部因子比为 $2^{-n}m!/(m+n)!$，所有剩余半边都得到一个 $p$，这正给 $M$ 中显式的端点幂。各展开可用有限图上全实的正级数支配。由 $1\le r\le\min(k,l)$ 得 (1)。

更一般地，$\mu^{[a]}$ 表依序抽 $a$ 条真横向开路，每次在上一余图抽取，并把两枚横向端腿当前的振幅也计入质量。末表 $p$ 取各步振幅的积。以 $(r)_a=r(r-1)\cdots(r-a+1)$ 记下降阶乘，同一标记给
$$
             2^{-a}\sum_r(r)_a A_r
                 =(k)_a(l)_a\int M_{k-a,l-a}(p)\,d\mu^{[a]} .
                                                                    \tag{2}
$$
特别是 $\mu^{[a]}(1)$ 等于两端均为 $a$ 阶时的 $A_a/(2^a a!)$，随 $h$ 逐点增大不增，因为只剩无场端的指定路径及余图配分比，后者按正场磁化单调性不增。

## 在两端留一小份场

若 $x\ne y$ 且 $0<t\le\min(h_x,h_y)$，则
$$
 \boxed{\qquad
       S_{kl}(x,y)\ge e^{-2t}\,
             \frac{4kl}{t^2} I_k(t) I_l(t)\,K_h(x,y) .
         \qquad}                                                    \tag{3}
$$
$I_n$ 是第一类修正 Bessel 函数。令 $h'=h-t(\mathbf1_x+\mathbf1_y)$，将扣下的两份场分别乘回两枚正弦，
$$
       e^{t\cos\theta}\sin(k\theta)
          =\sum_{j\ge1}\big[I_{|k-j|}(t)-I_{k+j}(t)\big]
                                          \sin(j\theta).
$$
系数非负，因 $I_{a-1}-I_{a+1}=2a I_a/t$，此式直接由对角度分部积分得到。乘积在 $h'$ 下用 (1)，仅留 $j=1$ 的一项，分母至多 $e^{2t}$。由[横向核单调性](../lee/response.md)，$K_{h'}\ge K_h$，即得 (3)。对 $t\le1$，比较常数至少为 $c_{kl}t^{k+l-2}$。

对齐次场 $H>0$ 取 $t=\min(H,1)$。从有限自由图送到全格自由穷竭，在[横向质量](../lee/slit.md)的记号下有
$$
       \sup\{m\ge0:\sum_x S_{kl}(0,x)e^{m|x_1|}<\infty\}
                              =m_T(H)\qquad(k,l\ge1).              \tag{4}
$$
这里 $x=0$ 的一项不影响收敛。等式 (4) 补充了[一般局部奇读数的单向谱界](pole/field.md#奇局部量的精确谱界)，没有断言每个奇读数都使上界取等号。对任意固定非负、非零且满足 $\sum_k k a_k+\sum_l l b_l<\infty$ 的两组正弦级数系数，混合二点也有 (4)，上界逐项相加，下界保留任一对严格正系数即可。

## 零场的分组版本

在零场以复端 $x$ 至 $y$ 抽取一条普通桥，振幅保留，作概率归一化。它的律恰为 $d\mu_{xy,0}/K_0(x,y)$，假定 $K_0(x,y)>0$。确实复端的直接路径给二而非一，$G(x,y)=\langle z_x\bar z_y\rangle_0=2K_0(x,y)$。给 $x$ 加上 $k-1$ 枚正腿，另在任意位置 $u_1,\ldots,u_{k-1}$ 各放一枚负腿。标出接到 $y$ 的唯一一条路，得到
$$
     \frac{\langle z_x^k\bar z_y \prod_i\bar z_{u_i}\rangle_0}
                     {k G(x,y)}
        =E_{xy}\!\left[p_x^{k-1}\prod_i p_{u_i}
                 \left\langle z_x^{k-1}\prod_i\bar z_{u_i}
                                      \right\rangle_{p,0}\right].
                                                                    \tag{5}
$$

式 (5) 可以在有限自由盒先使用，再送自由极限。固定端点下桥紧性见[六面触及](drift/image.md)。给定有限步列，$p$ 的非平凡位置只有有限个，所用配分比及余图读数可由有界局部函数的真空期望取极限。求和前后次序由紧性和余图读数不超过一保证。
