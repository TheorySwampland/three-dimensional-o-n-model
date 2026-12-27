# 任意秩整张磁表到约化解析图的真实距离

**研究推导，待复核。** 三维临界自由 XY 的磁聚点 $Q$。用[一般漂移的约化理想](../transport/reduced.md#结论)、[约化解析磁表](../transport/graph.md#结论)和[相同的柱坐标](remainder.md)。$F_Q$ 允许任意阶、任意退化。$V=\{g=0\}$，$\mathcal Z$ 为 $V$ 上整张表在原点小球的一份全纯延拓，选实代表。取[磁表](network.md#记录不同尺度之间的空隙)的一个充分小正参数 $\eta$。在构造 $\mathcal Z$ 时预留 $0<\eta'<\eta$，使其在稍强的 $X_{\eta'}$ 中有界。以下所有结论逐基点使用，不假定一组新的真实不动场已经存在。

## 结论

一、当 $P\to Q$ 是[邻近不动场](../taylor/chart.md#邻近的两个不动律)或[有额外物理荷的共同片](../extended/fixed.md#任意固定阶)中的不动场时，$x=x(P)$ 为固定字母柱相对增量，$d=d(q_P,q_Q)\asymp|x|$。则每个固定整数 $N\ge1$ 都有
$$
 \boxed{\qquad
       \|Z(P)-\mathcal Z(x)\|_\eta
               +\operatorname{dist}(x,V_{\mathbb R})\le C_N d^N .
          \qquad}                                                   \tag{1}
$$
可将 $x$ 替成任一最近的实点 $x^*\in V_{\mathbb R}$，仍有 $C_N d^N$ 的表距离。特别地，真实磁表的有限阶系数在这一意义下由约化解析图给出。

二、在 $Q$ 无非磁三次正底时，对[实际等比轴](full.md#完整的实际场)上趋近 $Q$ 的样本，记 $x=x(t)$ 为第零层柱相对增量，$u=x(t+\log b)-x(t)$ 为下一步真实变化，$d_0$ 为第零层强距离。取 $0<\beta<\xi/2$，
$$
 d=\begin{cases}
            d_0,& H_\nu(t)\ge e^{-t^\beta},\\
            \max(d_0,e^{-t^\beta/2}),& H_\nu(t)<e^{-t^\beta}.
    \end{cases}
$$
则有 $\epsilon>0$，**可在 $N$ 以前固定**，使
$$
 \boxed{\begin{aligned}
     &\|Z_t-\mathcal Z(x)\|_\eta+\|Y(t)-\mathcal Z(x)\|_\eta
                           +\operatorname{dist}(x,V_{\mathbb R})\\
     &\hspace{33mm}\le C_N\big(d^N+|u|^\epsilon\big)
                                   \qquad(N\ge1).
 \end{aligned}}                                                      \tag{2}
$$
其中 $Z_t$ 是[截断原表](actual.md#截断的数表曲线)，$Y(t)$ 是[修正表](drift.md#结论)，后者在所选参数有相应比较时使用。最近实点 $x^*$ 同样可用。在全部等比轴时刻也可把右边改写成
$$
                 C_N\left(|x|^N+e^{-N t^\beta/2}
                                               + |u|^\epsilon\right).
$$
最后一点由[低时间尾的检测](../taylor/chart.md#时间尾占优时不丢掉步)给出。$C_N$ 及 $\epsilon$ 均可依赖 $Q$、模板和所取表参数。

## 按整张表的权估计

先对不动场和实际场同时证明表部分。取整数 $k\ge k_0$，用
$$
                  D=\max(d,|u|^{1/(m(k+1))}),\qquad L=\log(e/D)
$$
及[有限阶代入](remainder.md)的 $m$。不动场取 $u=0$。先比较 $Z(P)$ 或 $Z_t$ 与 $\mathcal Z(x)$。设 $a>0$ 为稍后选取的固定小常数。$L(\omega)>a k L$ 的所有图在 $X_\eta$ 中合计取上确界，只须付
$$
                         C\exp(-(\eta-\eta')a k L).
$$
这是两张表在 $X_{\eta'}$ 的上盖。合同一模板的全纯延拓和实际上盖，$C$ 不依赖 $k$。

余下 $L(\omega)\le a k L$。每个 $k$ 先固定，故在 $d$ 充分小以后，当前场的截断对这些图全为一。照[整图比较](full.md#在整个图空间中取上确界)，将所有切口打开。每片普通磁词的复杂度、点数与所有固定几何倒数的对数都在 $C L(\omega)$ 内。可以取 $A=C(1+k)$ 在[约化磁读数 (1)](restricted.md#结论)使用。每个模板的精确单位仍按本层取，保护半径可以在选定模板后缩小固定倍数。每个 $C^{-1}$ 都只在本层固定几何计算。于是直接将实际的各片与从 $\mathcal Z(x)$ 直接读取的普通词逐次比较，误差为
$$
                       P e^{C L(\omega)} D^{(k+1)/2}.              \tag{3}
$$
确实即使在只改一处时，未改各片的绝对值仍至多 $e^{C\sum_i L(\omega_i)}$，由[切口计数 (3)](geometry.md#展开一个切口)可付。被改的一片用 (1) 中的 $P e^{C(L_0+n)}$，只用一次 $P$。全部切分数、模板积分、取逆、图权等均在 $e^{C L(\omega)}$ 内。故这里 $C$ 与 $k$ 无关。整体格差换成光滑导数密度、抹点和真格位置取整的误差仍按[原始磁词](actual.md#原始磁词及增长的腿数)支付，全部可优于 $D^k$。

这次还要把 $\mathcal Z(x)$ 普通词按切口的值还原到它的原图坐标。该差作为参数 $y$ 的解析函数在共同小球有 $e^{C L(\omega)}$ 上盖。确实一次全展开后只用普通词上界、固定模板的逆上界和相同计数。其标准余项为零，由[取商后的全部图等式](restricted.md#哪些等式在取商后成立)。故[代入 (3)](remainder.md#位置及近似乘法)给
$$
                 C_k e^{C L(\omega)}D^{k+1}.
$$
这一步避免在 $V$ 以外强行规定切口恒等式。$h$ 分量按固定同色二点取对数，解析延拓的对应二点公式同样先在商内成立，费用也由 (3) 吸收。


取 $a$ 使 (3) 中的 $Ca<1/8$。固定 $k$ 以后 $P$ 只是 $L$ 的固定幂多项式。故取某个 $\tau>0$，例如 $\tau<\min(1/4,a(\eta-\eta'))$，所有图同时有
$$
         \|Z_{\rm 真}-\mathcal Z(x)\|_\eta
                    \le C_k D^{\tau k}
                    \le C_k\big(d^{\tau k}+|u|^{\tau/(2m)}\big).    \tag{4}
$$
$Z_{\rm 真}$ 表 $Z(P)$ 或 $Z_t$。注意在[增长标记的比较](filtered.md#去掉原始标记的巨大模上界)中，极细报告所需的 $D_*$ 可以依赖 $A,k$。在[小盒精度](remainder.md#先在未取商的柱展开中提高矩)中，更高的柱次数也可以依赖所有选定的矩。这两种依赖只进入 $P$、固定时间倍数和 $d$ 足够小的门槛，没有改变 $D$ 的定义。因此 $\tau$ 可独立于 $k$。取 $\tau k\ge N$ 得表部分。

修正表的费用是 $O(a(t))$。选 $\beta<\beta_1<\xi/2$。若 $H_\nu(t)\ge e^{-t^{\beta_1}}$，由[固定柱检测](../precision/speed.md#固定柱检测)及[速度的非零下盖](../precision/depth.md#实际速度的有效段)得 $H_\nu(t)\lesssim |u|$。在其它列，$d\ge e^{-t^\beta/2}$，故 $H_\nu(t)\le C_N d^N$。两列的截断高度尾均由[双向余量](../precision/depth.md#任意磁重数时的双向时间余量)压至任意 $d$ 幂。这给 $Y(t)$ 的比较。

## 实部最近点

[真实漂移和理想 (5)](../transport/reduced.md#对真实柱的直接上盖)在各固定阶给
$$
                      |g(x)|^m\le C_n(|u|+d^n).
$$
由[实解析梯度不等式](../isolation/angle.md)可得
$$
                     \operatorname{dist}(x,V_{\mathbb R})
                                  \le C |g(x)|^\lambda,\qquad
                                       \lambda>0 .
$$
具体在 $H=\sum_i g_i^2$ 上取 $H^\gamma\le C|\nabla H|$ 于足够小球，$0<\gamma<1$。负梯度线在非零处的速度上盖为 $C(-dH^{1-\gamma}/ds)$，因为 $dH/ds=-|\nabla H|^2$。从充分小的 $x$ 出发，长度至多 $C H(x)^{1-\gamma}$，故始终留在球内，终点在 $H=0$。恒等于零的情形直接取 $x^*=x$。这证明距离式。取 $n\lambda/m\ge N$，再取
$$
                   0<\epsilon\le\min\{1,\tau/(2m),\lambda/m\}.
$$
全纯延拓在小实球上到 $X_\eta$ 为 Lipschitz，故由 (4) 可用任一最近的 $x^*$ 替代 $x$，得 (1)–(2)。

本页将实际表与**一个固定基点**的约化图比较。最近点不要求唯一。没有将最近的解析参数认定为真实不动律，也没有把一项相对 $|x|$ 的任意阶余量直接认定为零。
