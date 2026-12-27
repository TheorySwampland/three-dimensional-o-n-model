# 两条磁腿的全频率展开

研究推导，待复核。用[不限频率的能量](unrestricted.md)，三维有序紧区间 $J$，任意固定有限 $N\ge2$。$E_v=s_0\cdot s_{\mathbf e_v}$，纵轴 $T$，横轴 $Y$。$Q=Q_Y$ 为横向谱，$Q_T$ 为纵向中心化谱。记
$$
 \begin{gathered}
    t(k)=h Q(k)/M,\quad z(k)=h Q_T(k)/M,\quad
    t_*(k)=\frac{mh}{mh+\rho |k|^2},\quad e_0=\frac13\partial_\beta m,\\
    A(k)=h\sum_x e^{\mathrm i k\cdot x}\operatorname{Cov}_h(E_v,T_x),\\
    F(k,l)=h^2\sum_{x,y}e^{\mathrm i(k\cdot x+l\cdot y)}
                                   \operatorname{Cov}_h(E_v,Y_xY_y).
 \end{gathered}
$$
在基本盒中取光滑截断 $\chi$，支在内部，原点邻域为一。$d_{v\alpha}$ 取自[方向系数](directional.md#结论)。定义
$$
   U(k,l)=\chi(k)\chi(l)t_*(k)t_*(l)
               \left[-h e_0+\sum_\alpha d_{v\alpha} k_\alpha l_\alpha\right].
$$
则对所有频率及 $\epsilon>0$ 有
$$
 \boxed{\quad
     F(k,l)=A(k)t(l)+A(l)t(k)+U(k,l)
                                  +O_\epsilon(R^{-3+\epsilon}).
       \quad}                                                       \tag{1}
$$
这一步中 $A$ 保留实际正场下的全频率值。两条腿各有一项，允许其距离格边只有一个格距甚至重合。误差指频率空间的上确界，不只是在原点附近的 Taylor 余项。

## 沿固定频率变场

写 $\partial=h\partial_h$，求导时保持原始频率。未另注明时，$O_*(R^{-c})$ 允许任意小正幂损失。置 $s_k=\max(1,1/|k|)$，$s_0=\infty$。由[横向倒数 (1)](../thermal/inverse.md#结论)及纵横比较，
$$
   0\le z(k),t(k)\le\min(1,C s_k^2/R^2),\qquad
   |t(k)-t_*(k)|\lesssim_b t_*(k)(R^{-1}+|k|)^b,\quad b<1.
                                                                    \tag{2}
$$
第二式在基本盒取代表。以下还用
$$
  z(k)=O_*(R^{-1}),\qquad
  \partial t(k)=(1-t(k))t(k)+O_*(R^{-1}).
                                                                    \tag{3}
$$
确实由[均值平方的展开 (4)](../thermal/texture.md#场波系数满足的方程)及[全频率估计 (1)](unrestricted.md)，对 $u=t,z$ 都有 $\partial u=(1-u)u+O_*(R^{-1})$，已用 $\partial M=O(R^{-1})$。纵向在 $R\le C_0s_k$ 用[纵向单腿 (1)](../thermal/reading.md#结论)，在余下范围取 $C_0$ 使 $z\le1/4$，从 $r=C_0s_k$ 积到 $R$，传播因子至多 $(r/R)^{3/2}$，即得 (3)。起点太小时一律提高到固定大常数，所有初值在此有界。

两枚横向波作用在均值上的纵向系数记为 $a(k,l)$，即再加一枚动量 $-k-l$ 的纵腿所得 $h^2$ 倍每点三阶累积量。有
$$
                    a(k,l)=-M t(k)t(l)+O_*(R^{-1}).                \tag{4}
$$
由所引均值平方展开的三腿式，$\partial a=(2-t(k)-t(l)-z(k+l))a+O_*(R^{-1})$。$-M t(k)t(l)$ 由 (3) 满足同样方程。令 $s=\min(s_k,s_l)$。对 $R\le C_0 s$，(4) 由[慢变场系数 (2)](../thermal/texture.md#结论)及 $|n|=1$ 得到。在 $R\ge C_0s$ 至少一枚 $t\le1/4$，加大固定起点后，系数至少 $2/3$。沿场积分传递同一误差。

对单枚纵波及两枚横波用[场微分恒等式 (1)](../thermal/motion.md#单位长度给出的微分)。因[全频率微分](unrestricted.md)适用于实际正向键，(3)、(4) 给
$$
 \begin{aligned}
    (\partial-1)A(k)&=O_*(R^{-3}),\\
    (\partial-2+t(k)+t(l)) F(k,l)
                   &=A(k+l)t(k)t(l)+O_*(R^{-3}).
 \end{aligned}                                                      \tag{5}
$$
第二行的未化简项为 $-A(k+l)a(k,l)/M$。在 $R\le C_0s_k$，由[单腿局部能量](directional.md#结论)有 $A(k)/h=e_0+O_*(R^{-1})$，包括半格相位差。对第一行除以 $h$ 积分得
$$
   |A(k)/h-e_0|\lesssim_\epsilon
                        (R^{-1}+|k|)^{1-\epsilon}.                  \tag{6}
$$
在 $R>C_0s_k$，误差从 $C_0 s_k$ 积起，故 (6) 不需要在所有频率都用零动量值代替真实响应。

## 两个初值尺度

令 $\Gamma$ 为 (1) 左端减去三个明写项，$B=2-t(k)-t(l)$。有
$$
       (\partial-B)\Gamma=S,\qquad
                       |S|\lesssim_\epsilon R^{-3+\epsilon}.          \tag{7}
$$
确实扣两份 $A$ 后，(5) 右端的主项是
$[A(k+l)-A(k)-A(l)]t(k)t(l)$，由 (2)、(6) 可写成 $-he_0 t(k)t(l)+O_*(R^{-3})$。而 $(\partial-B)U$ 也等于这个量加同阶误差。用 $\partial t_*=(1-t_*)t_*$，$|k|t_*(k)\lesssim R^{-1}$，及 $\sup_k |t(k)-t_*(k)|=O_*(R^{-1})$ 即可，截断改掉的部分本身至多 $C R^{-3}$。$S$ 对 $R l$ 的一次导数仍为 $O_*(R^{-3})$，用全基本盒上界和[缩放频率插值](../thermal/motion.md#体量与插值规则)；各项本身及场导数均有相应粗界。

设 $|k|\ge|l|$。在 $R\le C_0s_k$，由[两枚场波 (3)](elbow.md#从波到点)、(2)、(6)，$\Gamma$ 及其缩放频率导数已经是 $O_*(R^{-3})$。若直接从此处向后用 (7)，当只有 $k$ 较大时只能收回二次衰减。此时用一条精确的零动量恒等式
$$
              F(k,0)=A(k),\qquad
              \Gamma(k,0)=-A(0)t(k)+he_0\chi(k)t_*(k)
                                             =O_*(R^{-3}).          \tag{8}
$$
第一式由转动场及剩下的横向波，或转动插入物 $E_vY_x$ 得到。

在 $C_0s_k\le R\le C_0s_l$，以 $\Gamma(k,l)-\Gamma(k,0)$ 为未知量。方程用 $B(k,l)$，源项包括 $S$ 的差及 $(B(k,l)-B(k,0))\Gamma(k,0)$，由 (8) 及插值在中间尺度 $r$ 至多
$C_\epsilon (r|l|)r^{-3+\epsilon}$。初值在 $r_0=C_0s_k$ 同样多一个 $r_0|l|$，若起点是固定常数则用固定场下的光滑性。由 $B\ge1-t(k)$ 和
$\int_{r_0}^\infty t(k)\,dr/r\le C$，传播因子至多 $C(r/R)^2$。于是初值和积分合计至多
$$
       C_\epsilon |l| R^{-2}
                     \left(r_0^\epsilon+\int_{r_0}^R r^\epsilon\frac{dr}r\right)
                                    \lesssim_\epsilon R^{-3+\epsilon}.
$$
对 $l=0$ 直接用 (8)。最后 $R\ge C_0s_l$ 时两个 $t$ 都可积，传播因子至多 $C(r/R)^4$，从已得初值用原方程 (7) 即得 (1)。
