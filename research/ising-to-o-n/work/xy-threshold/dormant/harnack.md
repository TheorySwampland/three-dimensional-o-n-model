# 温度移位下的二点 Harnack 估计

沿用[整片边观测](observation.md)的三维最近邻 XY 铁磁自由极限，假设
$$
         \beta_\chi<a_-<a<b<b+\eta<b_+<\beta_m .
$$
选择 $\epsilon>0$ 充分小。在任意有限组普通边上分别加一个两段旁路，旁路中间是专用的无场圆自旋。给出参数 $t\in[a,b+\eta]$ 与每条改动边的两个数 $\tau_e,\rho_e\in[0,\epsilon]$。该处直接边改为 $t(1-\tau_e)$，旁路两段各取 $\sqrt t\,\rho_e$。其余普通边强度为 $t$。取 $\epsilon$ 使删掉全部旁路后各直接边不小于 $a_-$，将旁路各缩并一段后均不大于 $b_+$。所有原点位另带相同纵场 $h\ge0$，正场写作通向共同鬼点 $g$ 的强度 $h$。改图上的点积核记为 $F_t$，记
$$
 d_j=2^{-2j} X_{2^j}(b_+),\qquad d(r)=d_{\lfloor\log_2 r\rfloor},
 \qquad X_n(s)=\sum_{|w|_\infty\le n}G_s(w).
$$
$G_s$ 为原齐次图的零场点积核。由[滑动红外界](../../infrared/sharpness/extension.md#结论)、[壳温度预算](../../os/temperature.md#结论)与[倒数和](../../infrared/inverse.md#结论)，有
$$
 \sum_j d_j<\infty,\quad j d_j\longrightarrow0,\quad
 d_k\le C d_j\ (k\ge j),\quad d(r)\ge c r^{-1/2}.
$$
常数可依赖所选温带，以下估计不依赖改动边数、位置或具体参数。本文为研究推导，待复核。

## 结果

令 $x,z$ 为原点位，$r=|x-z|_\infty$。分两种情形。

* 取 $h=0$，$y$ 是异于 $x$ 的原点位，$|z-y|_\infty\ge r$。
* 取 $h>0$，$y=g$，$r\le h^{-1/6}$。

则充分大 $r$ 时，对 $s\in[a,b]$ 和 $0<\lambda\le\eta$ 有
$$
 \boxed{\qquad
       \frac{F_s(z,y)}{F_{s+\lambda}(x,y)}
                 \le C\,\frac{r\,d(r)^2}{\sqrt\lambda}.
       \qquad}                                                       \tag{1}
$$
分母换了逆温度，全部改动的参数保持不变。分子分母的 $y$ 可以距 $x,z$ 任意远。下面也给出只改动 $z$ 周围一个壳层中温度的版本。

## 开迹访问给出的上界

写 $U(w)=F_t(w,y)$。令 $W$ 为以 $z$ 为心、最大范数距离在 $[r/4,r/2]$ 内的原点位。对 $u,v\in W\cup\{x,z\}$ 有
$$
 F_t(u,v)\ge c r^{-3/2},\qquad
 \sum_{w\in W} F_t(u,w)\le C r^2 d(r),\qquad
 \sup_{w\in W}F_t(z,w)\le C d(r)/r.                                  \tag{2}
$$
下界由删旁路及零场比较，上界先将旁路缩并，再用齐次图的位置比较和滑动红外界。正场下由[两分量截断上界](../../lee/response.md#正场与分离源)至多多出 $M_{b_+}(h)^2$，其中 $M$ 为齐次磁化。由[五次方上界](../field.md#结论)，这一项至多 $C h^{2/5}\le C r^{-12/5}$，故 (2) 不变。

记
$$
                          S=\sum_{w\in W}U(w)/U(x).
$$
在 $x$ 至 $y$ 的[双副本开迹](../../switch/background.md#定理)上，令
$$
             Y=\sum_{w\in W}\frac{\mathbf1_{\{\text{访问 } w\}}}{F_t(x,w)} .
$$
先在大有限图对应的核上操作。单访给 $\mathbb EY=S$，双访给
$$
 S^2\le \mathbb EY^2
 \le\sum_{w\in W}\frac{U(w)}{F_t(x,w)U(x)}
  +4\sum_{w,w'\in W}\frac{F_t(w,w')U(w')}{F_t(x,w')U(x)} .
$$
只含有限个读数的首尾不等式送到无限体积，代入 (2) 得
$$
                            S\le C r^{7/2}d(r).                       \tag{3}
$$
这里用的是访问的倒权，避免先把 $F_t(x,w)$ 换成整个壳上的最大值。

## 净流给出的下界

现看从 $z$ 至 $y$ 的开迹。取中心为 $z$、半径为 $[r/3,2r/5]$ 内各整数的立方切面。每个旁路中间点随其事先指定的一端归属内外。每张切面只保留跨越的普通边和旁路段，称这些为实边。各实边至多出现一次，所有涉及的原点位都在 $W$。对切面上实边 $e=uv$ 置
$$
 B_e=\frac{J_e}{U(z)}
       \operatorname{Cov}_t(C_{z-y},C_{u-v}),\qquad
 P_e=\frac{J_e}{2U(z)}
       [F_t(z,u)U(v)+F_t(z,v)U(u)],
$$
其中 $J_e$ 是该段实际强度，$C_{i-j}=\cos(\theta_i-\theta_j)$。从[定向方差及开迹访问](../../infrared/inverse.md#有限割)得到，每个切面有
$$
             \tfrac12\le\Big(\sum B_e\Big)^{1/3}
                           \Big(\sum P_e\Big)^{2/3}.                 \tag{4}
$$
零场时左端可取一。说明正场时为何可删去鬼点边。完整切面的净通量为一。被删边上绝对平均通量至多是相应 $P_e$ 的和，因每个副本有 $|j_c|\le p_c^2\le p_c$。由三角乘积 $U(z)U(w)\le F_t(z,w)$，此和至多
$$
  \frac h{U(z)}\sum_{|w-z|_\infty\le 2r/5}F_t(z,w)
       \le C h^{2/3} r^2 \le C h^{1/3},
$$
用到了 $U(z)\ge M_{a_-}(h)\ge c h^{1/3}$，见[正场下界](../../lee/transverse.md#结果)。故充分大 $r$ 时实边上的绝对平均通量至少为 $1/2$，对实边使用同一个 Hölder 估计即得 (4)。严格说先把带被删项的不等式送到无限体积，再对被删项用上述上界。

对全部切面相加，再用 Hölder，得
$$
 r^3\le C\Big(\sum_e B_e\Big)\Big(\sum_e P_e\Big)^2,\qquad
 \sum_e P_e\le C\,\frac{d(r)}r\,\frac{U(x)}{U(z)}\, S .              \tag{5}
$$
第二式中若 $v$ 为旁路中间点，邻点 $i,j$ 为原点位，则对 $w=z,y$ 用[首次越界不等式](../../infrared/scale.md)在单点集合 $\{v\}$ 上给
$F_t(v,w)\le (\sqrt t\,\rho_e/2)(F_t(i,w)+F_t(j,w))$，再用 (2) 和有界重叠。

沿 $t$ 改变时，每条实边的导数至少为其强度乘一个固定正常数，场边不变。有限盒内微分、保留这些切面、在任意子区间积分后送自由极限，再用 Lebesgue 微分，有几乎处处
$$
    \partial_t\log F_t(z,y)\ge c\sum_e B_e
               \ge \frac{c}{r^2 d(r)^4}\frac{F_t(z,y)^2}{F_t(x,y)^2}.
$$
最后用 (3)、(5)。因而单调函数 $-F_t(z,y)^{-2}$ 在 $[s,s+\lambda]$ 的总增量至少为
$$
      \frac{c}{r^2d(r)^4}\int_s^{s+\lambda}\frac{dt}{F_t(x,y)^2}
      \ge\frac{c\lambda}{r^2d(r)^4 F_{s+\lambda}(x,y)^2},
$$
得到 (1)。同一证明容许仅对上述切面涉及的原键以及各自旁路改变 $t$，其余键固定在 $s$，因为所有中间图仍满足 (2)。

## 一次新记录的相对变化

在 $s$ 图上取尚未改动的普通边 $e=ij$，按前述规则改动这条边。记 $L$ 为改动后、前 $F_s(x,y)$ 的比值，$r$ 是 $e$ 到 $\{x,y\}$ 的最近距离，$y=g$ 时只算到 $x$。在 (1) 的场强和距离范围内，
$$
 \boxed{\qquad
      |L-1|\le C\,\frac{d(r)^3}{\sqrt\lambda}
                       \frac{F_{s+\lambda}(x,y)}{F_s(x,y)} .
      \qquad}                                                       \tag{6}
$$
取最近端点为 $x$ 和 $i$，故 (1) 可用于 $z=i$。对 $e$ 的变化用[单次比较](observation.md#单次新增记录)，将新旁路以下删、上缩并夹住，沿直接键积分协方差。对经过的一段直接键强度，由[有界电荷局部换位](../../embedding/energy.md#有界电荷的局部换位)，正二点随一次有界的键强变化至多乘固定常数。另由直接键 $ij$ 的统一正下界和三角乘积，$F_s(j,y)\le C F_s(i,y)$。因此
$$
 |L-1|\le C\,\frac{F_s(x,i)F_s(i,y)}{F_s(x,y)} .
$$
用 $F_s(x,i)\le C d(r)/r$ 和 (1) 即得。这一比较允许在应用 (1) 时只升高指定的壳层温度。
