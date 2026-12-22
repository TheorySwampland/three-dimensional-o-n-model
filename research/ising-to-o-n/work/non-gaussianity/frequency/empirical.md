# 用同一个余图给经验 Laplace 变换作指数集中

**研究推导，待复核。** 取[经验时间矩](../polar/moment.md)的 W、可积二荷纪录、共同子列、$N\ge3$ 和规范。用该页的 $k$ 条同窗桥 $\Pi_{k,t}$，可以保留纵场 $tX_f$，$t\ge0$。每个 $k,t$ 先取格距极限，所得任一聚点归一为概率。时间窗 $v\ge0$ 固定光滑紧支，$L_i$ 是第 $i$ 条桥的定标时间，$B(u)=\sum_{n\ge0}\alpha^n\langle f,G(vG)^n f\rangle u^n$。以下常数与 $k,t$ 和聚点无关。零场就是[开链总时间](batch.md)的按编号细分版本。

## 独立掷币的比较

对所有充分小的 $a>0$，给定时间后独立掷 $k$ 枚币，第 $i$ 枚为一的概率为 $e^{-a L_i}$。设 $\mathcal A$ 是 $\{0,1\}^k$ 上任意事件，$\mathbb P_{k,t}$ 包括上述掷币。则
$$
   \boxed{\quad
       \mathbb P_{k,t}(\mathcal A)
             \le M(a)\, \operatorname{Bern}(B(-a))^{\otimes k}(\mathcal A),
       \qquad M(a)=1+O(a^2).
   \quad}                                                           \tag{1}
$$
从而
$$
 \mathbb P_{k,t}\left(\left|k^{-1}\sum_{i=1}^k e^{-a L_i}
                               -B(-a)\right|\ge d\right)
                \le 2M(a)e^{-2kd^2}\qquad (d>0).                    \tag{2}
$$
$M(a)$ 是原图零场的平面平方差窗在极限中的矩母函数。这里只支付一次，不随 $k$ 乘方。

令 $T=\operatorname{diag}(0,1,-1,0,\ldots)$，第一轴是纵轴。把末图的有场实际张量 $\widetilde D_T(v)$ 一起取极限。按[同窗乘积 (3)](../polar/moment.md#极限的乘积)，对每个 $I\subset\{1,\ldots,k\}$，
$$
  \mathbb E_{k,t}\!\left[e^{-a\widetilde D_T(v)}
                      \prod_{i\in I}e^{-a L_i}\right]
                   = M(a) B(-a)^{|I|}.                            \tag{3}
$$
为核实求和，$I=\varnothing$ 时给 $\widetilde D_T$ 的全部矩，按[二荷阶乘界 (2)](residual.md#阶乘增长)有共同双向指数矩。$|I|=1$ 时用正号，由余图的反号对称和 $v\ge0$，逐阶系数控制 $L_i$ 的全部矩，故也有一致正指数矩。任意固定 $I$ 的总时间同样用该 $I$ 的正号公式，指数收敛半径不依赖 $|I|$，只需上界允许随 $|I|$ 增长。因此 (3) 在极限概率律内成立。对每个时间筛选，余图横轴反号对称仍在，于是
$$
          W_a=\mathbb E_{k,t}\left[e^{-a\widetilde D_T(v)}
                                    \mid (L_i)_{i=1}^k\right]\ge1 .
$$
乘 $W_a/M(a)$ 后，(3) 给任意指定子集的币同时为一的概率。因此全部币正是独立同参的 Bernoulli，撤去权得到 (1)。对时间给定后再用凸性把经验概率和的指数放大为币值和的指数，用 (1) 后得 (2)。具体地中心 Bernoulli 的对数矩母函数二阶导数至多 $1/4$，积分两次再优化即可。

## 经验时间矩的速率

对固定 $n\ge1$、$1\le p<\infty$，有
$$
  \boxed{\qquad
  \left\| k^{-1}\sum_i L_i^n-B^{(n)}(0)\right\|_p
        \le \frac{C_{n,p}}{\sqrt k}
                   \big(\log(2k)\big)^{n+1}.
       \qquad}                                                      \tag{4}
$$
原来的逐阶收敛不要求控制真空指数。本页在 (3) 的共同半径内还可作定量插值。

写 $F_k(z)=k^{-1}\sum_i e^{z L_i}-B(z)$。取 $r_p>0$ 充分小，使在 $|z|\le2r_p$ 有 $\|F_k(z)\|_p\le C_p$；这只用单桥指数矩。实轴 $[-r_p,r_p]$ 上有 $\|F_k(u)\|_p\le C_p/\sqrt k$。负半轴由 (2)，正半轴也可用下面的乘积消去。取偶数 $2m\ge p$，缩小 $r_p$ 使相关 $4m$ 阶指数矩一致有界。设
$$
  Z_i=e^{uL_i}-B(u),\qquad
  W=\mathbb E_{k,t}\left[e^{u\widetilde D_T(v)}\mid (L_i)\right]\ge1 .
$$
由 (3) 的正号版，任意非空互异编号上的 $Z_i$ 之积乘 $W$ 的期望为零。展开 $(k^{-1}\sum Z_i)^{2m}$，编号互异的和用此消去。其余项用集合分拆容斥，每个不是全单点的分拆 $\pi$ 至多付
$$
     C_m k^{|\pi|-2m}\,|F_k(u)|^{s}
                  \big(k^{-1}\sum |Z_i|^{2m}\big)^{(2m-s)/(2m)},
$$
其中 $s$ 是单点数。确实互异和可用对重合指标的容斥写成各块内同号编号相同、块间不限制的和，非单点块的均值用 Hölder。因 $|\pi|\le s+(2m-s)/2$，用 Young 后全部误差至多
$\frac12|F_k(u)|^{2m}+C_m k^{-m} k^{-1}\sum |Z_i|^{2m}$。
乘 $W$ 积分，后项由 Cauchy 和统一指数矩控制，移项即得所称 $p$ 阶界。

取 $F_k$ 的 $d$ 次 Taylor 截断 $P_d$。在实区间 $[-r_p,r_p]$，余项的逐点 $p$ 范数至多 $C_p 2^{-d}$，用圆周 Cauchy 积分即可。取 $d\ge n$ 且 $d\asymp_n\log(2k)$ 使余项至多 $C_p/\sqrt k$。将 $P_d(r_p\cos\theta)$ 展成 Fourier 级数，每个系数的 $p$ 范数都至多 $C_p/\sqrt k$，且只有 $|j|\le d$。于 $\theta=\pi/2$ 求至多 $n$ 阶导数再换回 $u$，得 (4)。[五色及以上](complex.md)可直接在复圆周使用乘积消去，完全去掉对数。
