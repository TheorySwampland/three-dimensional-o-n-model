# 等增压线上的刚度与实际短键

**研究推导，待复核。** 三维最近邻单位球面，固定有限 $N\ge2$，逆温度在正紧区间 $J=[a,c]$ 内。沿用[等增压线](strip.md)，把温度 $\beta$ 上使 $P_\beta(h)=t$ 的正场写作 $h=b_\beta(t)$。以下均在这条线上读取
$$
   M=M_\beta(h),\qquad \chi=M/h,\qquad
   \rho=hM\xi^2,\qquad Q=hM\xi^3,\qquad
   \delta=1-h\partial_h M/M,\qquad
   \Lambda_\beta(t)=\frac{d(\beta,h)}{hM}.
$$
$\xi$ 是[一根横轴的二阶矩长度](../response/scale.md)，$d$ 始终是加场前后最近邻点积的差。记 $\ell(t)=\log(1/t)$，$0<t<1$。

## 单点与对数平均

若 $N\ge3$ 且 $\beta\in\mathcal D_N$，则
$$
        \boxed{\quad
          \frac{\rho^2}{hM}\gtrsim
                   \max\{M^{-1},M^4/t\}\gtrsim t^{-1/5}.
                \quad}                                            \tag{1}
$$
第一项用[正场刚度 (1)](../response/scale.md#同号平方根和不能小)，第二项用[最大相关与二阶矩比较](../../../ising-to-o-n/work/continuity/density-energy.md#四三次量级的下界出现频率)，即 $\xi^2\gtrsim\chi$，故 $\rho\gtrsim M^2$。再用 $t\le hM\le 2t$ 即得。

对任意固定 $N\ge2$、$0<\gamma<3/8$、$k>0$ 和 $\beta\in\mathcal D_N$，有更强的平均下界
$$
        \boxed{\qquad
            \int_u^{u^\gamma} t^{1-k/3}
                      \frac{\rho^k}{hM}\,\frac{dt}t
                    \gtrsim_{k,\gamma}\ell(u).
                  \qquad}                                          \tag{2}
$$
事实上 $t^{1-k/3}\rho^k/(hM)\asymp Q^{2k/3}\gtrsim\delta^{5k/3}$，由[小相关体积 (3)](../rootwave/window.md#结论)。由[弱场幂](../disorder/average.md)有 $b_\beta(u)\lesssim u^{11/16}$，故 $\chi(b_\beta(u))\gtrsim u^{-3/8}$，而 $\chi(b_\beta(u^\gamma))\le u^{-\gamma}$。又
$$
          -\frac{d\log\chi}{d\log t}=\frac{t\delta}{hM}\le\delta .
$$
因此 $\int_u^{u^\gamma}\delta\,dt/t\ge(3/8-\gamma)\ell(u)-O(1)$。由 $0\le\delta\le1$，可在相对对数长度有统一正下界的子集取 $\delta\gtrsim_\gamma1$，得到 (2)。这部分场强上有 $\rho\gtrsim_\gamma t^{1/3}$。在[化学势与实场的联合凸性 (6)](../../../ising-to-o-n/work/continuity/density-energy.md#二与齐次磁场的联合凸性)取 $\mu=L t^{1/3}$，$L=L(\gamma)$ 充分大，则同一批场强还满足 $g_\beta(2\mu)\gtrsim_\gamma t$。这里 $g$ 指单平面的化学势增压。

## 短键比较所需的幂

对每个 $J$ 都有精确等式
$$
        \boxed{\qquad
           \int_J\Lambda_\beta(t)\,d\beta
               =\tfrac13\log\frac{b_a(t)}{b_c(t)}
               = O(\ell(t)).
              \qquad}                                             \tag{3}
$$
用 $\partial_\beta b=-3d/M$ 以及 $t\le b\le C\sqrt t$。令 $D\subset J\cap\mathcal D_N$ 可测，$w\ge0$ 可积且 $\int_D w>0$，设对 $D$ 内几乎每个温度，在所有充分小的 $t$ 上有
$$
              d(\beta,h)\ge w(\beta)\rho^k/\ell(t)^A.               \tag{4}
$$
小场上限允许随温度变化。若 $0<k<3$，则对任意固定实数 $A$，
$$
       \boxed{\quad
            \limsup_{t\downarrow0} t^{1-k/3}\ell(t)^A
                     \int_J[-\Lambda_\beta(t)]_+\,d\beta
                  \ \gtrsim_k\ \int_D w .
               \quad}                                              \tag{5}
$$
$k=3$ 时，$A<-1$ 也成立。确实先对 $[\Lambda]_+$ 乘同一权，再在 $[u,u^\gamma]$ 作对数平均。用 (2) 和 Fatou 得正下界。由 (3) 有符号项的加权平均趋零，故负部也有相同下界。可固定 $\gamma=1/8$。若 (4) 对 $D$ 有统一小场上限，$N\ge3$、$k=2$ 时 (1) 还给
$$
               \int_J[-\Lambda_\beta(t)]_+\,d\beta
                    \gtrsim t^{-1/5}\ell(t)^{-A}\int_D w
$$
在全部充分小的 $t$ 成立。

因此，为排除 $J\subset\{m=0,S=\infty\}$，只需在其中一个正测度子集将短键与 $\rho^{3-\epsilon}$ 比较，并在全段控制 (5) 的负部。也可直接在 $J$ 使用带可积误差的
$$
              d+C(\beta)hM\ge w(\beta)\rho^k/\ell(t)^A
$$
且 $\int_Jw>0$，此时把 (2) 代入 (3) 即得矛盾。比较只在 $D$ 成立时不能把 $J\setminus D$ 的反向响应删去。特别地，尚不能由此断言首次发散点右边存在正测度的发散温度。

## 两个端点与曲率密度

若 $m(a)>0$ 而 $m(c)=0$，(3) 的右端至多为 $-(7/426-o(1))\ell(t)$。确实 $b_a(t)\le t/m(a)$，而 $b_c(t)\gtrsim_\alpha t^{1/(1+\alpha)}$，其中 $0<\alpha<7/135$ 由[未磁化端点估计](../anisotropy/combine.md)给出，取上确界即可。这里取 $N\ge3$，两分量已有磁化单调。若 $a\in\mathcal D_N$，$S(c)<\infty$，则 $b_c(t)\sim\sqrt{2t/S(c)}$，故 (3) 至多为 $-\ell(t)/16+O(1)$。这两项各自迫使负部有对数量级，与[固定场的两个代价](budget.md#先用对数尺度排除重入)分别对应。

最后，(4) 和实际格点的[零场比热余量 (3)](remainder.md#在一个曲率密度点)也可以在单个温度联用。取 $N\ge3$，$m=0$，$w(\beta)>0$，并要求该点有左右共同的有限曲率密度 $v$，置 $n=v-H_0(\beta)\ge0$。由 $\rho\gtrsim M^2$ 和 $hM-P\le t$ 得
$$
        M^{4k-1}\lesssim_k
          \frac{n+o(1)}{w(\beta)^2}\,h\ell(t)^{2A},
        \qquad
        \xi^{4k}\lesssim_k
          \frac{n+o(1)}{w(\beta)^2}\,t^{1-2k}\ell(t)^{2A}.
$$
例如 $k=2,A=0$ 将使该点满足 $M=O_\beta(h^{1/7})$ 和 $\xi=O_\beta(t^{-3/8})$，若 $n=0$ 还可改为小 $o$。这些是对比较 (4) 的必要限制。尚未证明实际最近邻键能变化具有 (4) 的符号或大小。
