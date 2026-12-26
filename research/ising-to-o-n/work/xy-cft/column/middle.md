# 标准柱曲率等价于一层上的平均贯穿时间下界

**研究推导，待复核。** 取三维最近邻临界自由 XY，假设[非零全格距磁极限 W](../normalization.md)。$a_R^2,b_R^2$ 为全格一荷、二荷的轴距 $R$ 点积。下文排除无界纪录时还用 W 下的[齐次场自然磁化](../surplus/selection.md)，具体只需[硬端时间上界](clock.md#硬端之间的时间上界)。

## 一层

取轴向层号 $-(R+1),\dots,R+1$，两端全固定向第一轴，横截面 $[-4r,4r]^2$，侧壁自由。去掉两端固定层，诱导场为 $u,v$，$h=u+v$。按真实横向路 $\mu_{uv,h}$ 的质量取一条贯穿。记中面为 $P$，路在上面消耗的实际时间为 $T_P$，不同访问点的数目为 $N_P$。用
$$
       \ell_R=\liminf_{r\to\infty}
             \frac{\int T_P\,d\mu_{uv,h}}{\mu_{uv,h}(1)},\qquad
       \tau_R=\lim_{r\to\infty}\frac{\mu_{uv,h}(1)}{(8r+1)^2}.
$$
后者是[平板曲率密度](../../large-charge/slab.md) $s_{2R+2}$。只先送横截面宽度，再考察 $R$。则
$$
 \boxed{\qquad
    \mathrm H
       \quad\Longleftrightarrow\quad
           \liminf_{R\to\infty}\frac{\ell_R}{R^2 b_R}>0 .
 \qquad}                                                            \tag{1}
$$
可以用 $N_P$ 代替 $T_P$，也可以将 $\ell_R$ 中的下极限改为上极限。若 $\mathcal T_R=T\to\infty$ 走无界纪录，则两种读数的上极限同除 $R^2 b_R$ 至多为
$$
                         C_\epsilon T^{-1+D_2/3+\epsilon}.         \tag{2}
$$
这项检验只问一张格层，不问两端之间任意指定位置上的桥。使用下极限的方向允许只在纪录处要求下界。

## 一层的二荷

在整张中面上有精确的左右反射对称。由[两端分配 (6)](../arm/pairing.md#两端分配)，
$$
    \tfrac12 U_i\le
           \int T_i\,d\mu_{uv,h}\le U_i,\qquad
      U_i=\langle\cos(2\theta_i)\rangle_h,\qquad i\in P .            \tag{3}
$$
每一点的时间积分与至少访问一次的质量相差至多固定倍，由[访问时间的条件密度](../arm/path.md#一个独立探针的命中与范围)，这里 $P$ 内没有场且总邻强有界。

取宽度无穷的平板，记中面一点的二荷为 $\mathcal U_R$。对固定 $R$，$\sum_{i\in P} U_i/(8r+1)^2\to\mathcal U_R$。因 Ginibre 增边和增场，离侧壁至少 $4k$ 的点均在宽度参数 $k$ 的中心值和无限宽值之间。先送 $r$ 再送 $k$ 即得。无限宽值可在全格自由态把相同的两张端面全钉正来计算。有限横截面时先向两张固定层外延伸只引入常因子。放大截面与加大这两层的场强均依 Ginibre 单调，因此次序可换。

有 $\mathcal U_R\gtrsim b_R$。为见这一点，在距中心 $R+1$ 的一张端面选一条长 $R$ 的直线，在全格加总量 $1/a_R$ 的均匀纵场。由[线场的逐点下界 (4)](../channel/filament.md#比磁维数更分散的点权)和固定倍率的零场二点，上述硬端的中心一荷至少 $c a_R$。又不超过 $W_{\lfloor R/2\rfloor}\to0$，由[全正一臂的幂界](../intersect/stiff.md#两个方向的转换)。两层等强有限场时可用[平移不变层的二荷定标 (2)](../arm/calibrate.md#一张平移不变层)，再取强场极限，得所需下界。这里用到该定标对任意仅随法向坐标改变的场一致，且对大 $R$ 总可以先把端场取到使中心一荷至少 $c a_R/2$。

## 两个方向

由[平板平铺和分片](../../large-charge/amplify.md#把纪录曲率交给两条软带)，
$$
       \frac{\mathcal T_R}{(8R+1)^2}
               \le\tau_R\le
       C R^{-2}\max_{l\le R}\mathcal T_l .
$$
若 H 成立，用右侧和 (3) 即得 (1) 的下界。若 H 失效，取无界纪录，用左侧及[硬端时间上界 (1)](clock.md#硬端之间的时间上界)在 $D=P$ 的版本，再送横截面到无穷，即为 (2)。因 $D_2<3/2$，取小的 $\epsilon$ 后右侧趋零。

等价性的困难在于首达之后的多次回到中面。每条路至少到达一次只给常数下界，所需 $R^2 b_R=R^{2-D_2+o(1)}$ 随 $R$ 无界。
