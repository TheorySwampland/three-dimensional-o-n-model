# 弱磁化尺度分开的二荷与普通腿

**研究推导，待复核。** 取[远端横向界](remote.md)中的三维最近邻临界 XY，假设非零全格距磁极限，齐次正场 $h>0$。记 $z_x=e^{\mathrm i\theta_x}$，$a_s^2=g_s$ 是零场复二点的轴值，$b_s$ 是零场真二荷二点轴值的平方根。取常数 $c_*>0$，实际磁化满足
$$
         c_* a_s\le m=\langle z_x\rangle_h\le\epsilon_0 a_s,\qquad
         U=\langle z_x^2\rangle_h\asymp b_s.
$$
末式由[整层定标](../arm/calibrate.md#一张平移不变层)。置
$$
     V(y)=\langle z_0^2 z_y\rangle_h,\qquad
     G(y)=\langle z_0\bar z_y\rangle_h,\qquad
     H(y)=\langle z_0 z_y\rangle_h .
$$
则对任意固定 $0<\rho<\sigma<\infty$、任意横向偏移 $w\in\mathbb Z^3$，$w_1=0$，
$$
      \boxed{\qquad
          \sum_{\rho s\le l\le\sigma s} V(l e_1+w)
                            \asymp_{\rho,\sigma} s\,U m
                    \qquad (s\longrightarrow\infty).
             \qquad}                                               \tag{1}
$$
常数与 $w$ 无关。并且对 $0<\rho<\sigma\le c_0$，$c_0$ 固定足够小，有
$$
 \boxed{\qquad
      \sum_{\rho s\le|y|_\infty\le\sigma s}
                 \frac{V(y)[G(y)-H(y)]}{U m}
                             \asymp_{\rho,\sigma} s^3 g_s .
       \qquad}                                                      \tag{2}
$$
这里不要求 $hms^3$ 有正下界，(1) 没有给出 $\rho\downarrow0$ 的下界速率。

## 从大倍率传播到任意固定区间

由[同汇点次乘](../../switch/visit/bridge.md#软二矩)，$0\le V(y)\le Um$。另由 Ginibre 及[横向二荷的远端界 (1)](remote.md#两个远端)，$d=|y|_\infty\ge s$ 时
$$
  V(y)=
     \langle\cos2\theta_0\cos\theta_y\rangle_h-
     \langle\sin2\theta_0\sin\theta_y\rangle_h
      \ge Um-C b_s a_d\sqrt{s/d}.
$$
故有固定大 $A$ 使 $V(y)\ge Um/2$ 于 $d\ge As$。

现取第一坐标的正收缩转移 $T$。整面和半整面反射正性都保留，见[远端界的证明](remote.md#两个远端)。在零时层以 $F,G_w$ 记 $\bar z_0^2,z_w$ 的向量，内积对第一项共轭。于是
$$
     f_{s,w}(\zeta)=\frac{\langle F,T^{s\zeta}G_w\rangle}{Um}
             \qquad(\Re\zeta>0)
$$
全纯，$f_{s,w}(l/s)=V(l e_1+w)/(Um)$。零谱上的幂取零。固定 $\eta>0$，$\Re\zeta\ge\eta$ 时取 $j=\min(s,\lfloor s\eta\rfloor)$，则
$$
      |\langle F,T^{s\zeta}G_w\rangle|^2
          \le \langle F,T^jF\rangle
                  \langle G_w,T^jG_w\rangle
          \lesssim b_j^2(g_j+m^2)\lesssim_\eta b_s^2 a_s^2 .
$$
第一项由[弱磁化平面 (1)](../amplitude/layer.md)，第二项按平移不变及正场普通二点上界。这里只用 $s$ 充分大。

若 (1) 的下界失败，可取 $s\to\infty$，同时任选相应的场与 $w$。上述全纯函数有子列在右半平面的每一紧集上一致收敛，极限在正实轴上非负，在 $[A,\infty)$ 上至少 $1/2$，由格点读数及网格宽度 $1/s\to0$ 即得。但反例列的 Riemann 和迫使极限在 $[\rho,\sigma]$ 积分为零，故在该区间恒零，与解析性冲突。这就得到 (1)。

最后 $G(y)-H(y)=2\langle\sin\theta_0\sin\theta_y\rangle_h\le G_\infty(0,y)$，下界至少 $G_\infty(0,y)-m^2$，由 Ginibre 及同汇点次乘。故在 (2) 的环带上与 $g_s$ 可比。下界只须在 $|w|_\infty\le \rho s$ 用 (1) 再求和，上界逐项即得。
