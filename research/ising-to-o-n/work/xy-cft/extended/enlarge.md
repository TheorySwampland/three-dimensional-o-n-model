# 特殊共形壳在高带点对上的两向传递

**原格研究推导，待复核。** 三维临界自由 XY。沿用[共同远壁](terminal.md)、[两种共形壳](rotation.md)及[有限几何](shape.md)的约定。目标是把三次点对在真实远壁的标量系数读到一次速度误差以内。直接把三点律用于无界距离比会丢掉这个误差。以下先把内团的零至三层全部扣除，再令特殊共形壳扩大。

## 固定内团和变半径壳

固定单位矢量 $n$，$\rho$ 取小的固定正紧段。令
$$
  X(f,w)=\tau^*_{-\rho R n/2}W_3(t)f\,
                       \tau^*_{\rho R n/2}W_3(t)w,\qquad f,w\in S ,
$$
两端使用同一 $t$ 的行。置
$$
        x_h=\lambda_{h,t}(X),\qquad
        H=X-\sum_{h\le3} W_h(t) x_h .
$$
$x_h$ 为 $V_h$ 值双线性映射。所有 $x_h$ 有固定上盖，标签内部不变。$H$ 满足[去低上盖 (3)–(4)](terminal.md#扣尽全带后的衰减)，因每一枚点及固定阶位置差的 $m$ 在自身小壁上有界。下文的 $\partial_n$ 取 $R$ 单位、方向 $n$ 的一格中央差分的线性组合，作用于整个内团。

取 $s_0$ 很小固定，$\rho\ll s_0$，$r\ge1$。以时刻 $t+\log r$ 的应力网在 $rR$ 单位取 $s_0$ 的特殊共形壳 $Q_{s_0}(k_n)$，再乘 $r$，记 $\mathcal K_r$。这样以原单位看是半径 $s_0r$、速度 $k_n(y)$ 的壳。相邻壳比较时按[逐尺度换网](../copy/stress.md#逐尺度的自由壁界)更换应力。只用 $1\le r\le J=\exp(c_1 M)$，$c_1>0$ 足够小；还可保留固定数量额外步。令 $\delta>0$ 对 $1,2,3$ 和各自严格最近根的隙都充分小，$\nu,\kappa$ 取更小。各个 $c_i$ 和 $\delta$ 在最后缩小 $\nu$ 前固定。下文误差常数按 $\rho,s_0$ 固定后使用。

定义
$$
       \alpha=\rho^2/4,\qquad
       \mathcal P=\rho(\beta_2-\beta_1),\qquad
       \beta=\operatorname{sym}\mathfrak B_3(Z_t^0)|_S ,
$$
$\beta_i$ 在双线性映射的第 $i$ 槽代入。则有
$$
 \boxed{\quad
      \mathcal K_r H
        =\alpha\partial_n H+\mathcal P H+
          \alpha\sum_{1<h\le3}(\partial_n W_h)x_h
          +\sum_{2<h\le3}W_h(\mathcal P x_h)+Y_r,
       \qquad
           m_{\tau rR}(Y_r)\le C a(t) r^{-2-\delta}.
       \quad}                                                        \tag{1}
$$
$\tau$ 固定充分小，仍远大于 $s_0$，可与距原点 $r$ 的外点严格分离。$W_h$ 和 $x_h$ 保持原 $t$ 单位。式中所有一次位置差分均对原中心求，没有对隐含的远壁投影取差分。

## 在起点只剩不超过二的低层

将 (1) 作为 $Y_r$ 的定义。对 $X$ 本身，
$$
            \mathcal K_1 X=\alpha\partial_n X+\mathcal P X+O_m(a).
                                                                    \tag{2}
$$
确实在 $y=\pm\rho n/2$ 处，$k_n$ 的值皆为 $\alpha n$，其一次部分分别为 $\pm \rho$ 倍恒等，没有旋转。各自取小壳，按[平移及特殊共形 (1)](commutator.md#结论)和[连续伸缩 (1)](moving.md#结论)逐项替换。两枚三次常数互相抵消，$b_3-\beta=O(a)$ 由[实际两点 (3)](shape.md#固定半径上的-ward-式)。小壳和共同壳的差在两处内点附近为零，分部只付一次散度及网格误差。整个乘积的中央差分与两枚中心差分之和相差 $O(1/R)$，按固定小壁读取。故 (2) 在 $m_{\tau R}$ 成立。对于各 $W_h x_h$，$\mathcal K_1$ 作用后按[特殊共形定位 (1)](rotation.md#结论)在 $h-1$ 层，误差 $O_m(a)$。当 $h\le1$ 且内部不变，只有真空，其导数为零。代入即得
$$
      Y_1=\sum_{h\le2} W_h(t) c_h + O_m(a),\qquad |c_h|\le C .
                                                                    \tag{3}
$$
这里按 $h>1$ 和 $h>2$ 分开保留 (1) 中两组显式项正是为了 (3)。

## 从远处排除低层

直接在壳处用 $H$ 的高带上盖，有
$$
 \begin{aligned}
      m_{\tau rR}(Y_r)&\le C r^{-2-4\delta},\\
      m_{\tau r'R}(Y_{r'}-Y_r)
            &\le C a(t) r^{-2-4\delta}\qquad (r\le r'\le Br).
 \end{aligned}                                                       \tag{4}
$$
首行中 $\mathcal K_r H$ 的费用为 $C r$ 乘 $m_{s_0 rR/C}(H)$，因为在壳的当前尺度上应力有固定壁费用。内壁小于初始观察壁时按相应固定几何的起始上盖读取。各次切盒可在 $\tau$ 与 $s_0$ 之间保留足够余量。其余项用 $H,\partial_n H$ 的上盖，以及
$$
          m_{\tau rR}(\partial_n^j W_h(t))\le
                          C r^{-h-j+\kappa}\qquad (j=0,1).
$$
故 (1) 中两组显式和均严格快于 $r^{-2}$。次行中只有 $\mathcal K$ 变化。换网后壳差避开内团，故用[分离壳差](commutator.md#带一次余项的两种缩放)，费用有额外因子 $a(t+\log r)\le r^\nu a(t)$，网距正幂误差更小。这里使用 $H$ 在较小固定比例内壁上的高带费用，绝不能先将 $H$ 展成 $X$ 与各组减项分别估计。内层若需要把半径相差很大的一步拆成有限个较短固定比例，常数计入 $C$。

为说明两向传递，用 $t_r=t+\log r$，$P_r=\sum_{h\le2} W_h(t_r)\lambda_{h,t_r}$。$\lambda$ 在 $m_{\tau rR}$ 上仍有共同界，因可先在 $\tau rR$ 时刻读，再按[同一远端的单位关系 (1)](terminal.md#一张固定的远壁)换回。对同一份小支撑原读数，$P_r$ 的作用与 $r$ **完全无关**。只有输出费用的观察壁改变。在一枚 $s$ 壁上的 $Z$ 经 $1-P_s$ 后，对 $s\le r$ 有
$$
      m_{\tau rR}((1-P_s)Z)
                   \le C (r/s)^{-2-4\delta}m_{\tau sR}(Z).
                                                                    \tag{5}
$$
远于起始壁固定倍时，将 $2<h\le3$ 的列按原单位律传过去，再用[高带衰减 (3)](terminal.md#扣尽全带后的衰减)处理余项即可。较近时若要单独用 (5)，可用 $\tau sR/C$ 内壁的上盖作右侧；(3)、(4) 的内壁均可这样预留。

对 $(1-P_r)Y_r$ 从 (3) 往前用 (4) 第二行及 (5)，沿 $B$ 倍链求和得到 $C a(t) r^{-2-3\delta}$。对 $P_r Y_r$ 则从 $J$ 往回，以 $Y_J$ 的粗界及 (4) 第二行得
$$
    |\lambda_{h,t_r} Y_r|
        \le C (J/r)^{2+\kappa} J^{-2-4\delta}
          + C a(t) \sum_{s\ge r} (s/r)^{2+\kappa} s^{-2-4\delta}
                      \qquad (h\le2),
$$
和式沿有限的几何链，最后一步可以短于整步。左侧传回的放大率从 $W_h(t_r+x)T_h(t_r,x)=e^{hx}W_h(t_r)$ 直接得到。由 $\kappa\ll\delta,\ \nu<c_1\delta$，$J^{-\delta}\le a(t)$，故上式至多 $C a(t) r^{-2-2\delta}$。这也解释了 (1) 在最远一端仍成立，那里粗幂已经足够。两式合并证得 (1)。

在 (1) 的应用中，$\mathcal K_r$ 乘回距中心 $r$ 的外部三次点后还要乘 $r^5$。$Y_r$ 这一项的绝对费用至多 $C a(t) r^{-\delta+\kappa}$，可对 $d\log r$ 求和。只有超过二的项可以在 (1) 中留作下一步有限距离两点计算。若只在起始壁把特殊共形壳换成一次成本的余项，便会遗留随 $r$ 放大的低层。
