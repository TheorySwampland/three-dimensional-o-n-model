# 高斯互信息只取最低主项时的二点纯幂

**条件推导，待复核。** 三维最近邻自由 XY 固定在 $\beta_\chi$。沿用[平面磁化差的矩阵及行列式](determinant.md)，记
$$
 a_N=1-\frac{\log X_N}{2\log N},\qquad
 V_N=2\log\det H_N-\log\det H_{2N}-a_N^2\log N .
$$
前两项是相邻两段磁化增量协方差的高斯互信息的两倍。已知 $V_N\ge-C$。下文两种反向上界都尚未在临界格点证明。这里可只取整数 $N$。

## 两个尺度范围

1. 若有一列 $N\to\infty$ 使 $V_N=o(\log N)$，再取使 $a_N\to a$ 的子列，则按该前缀取对数经验极限，几乎每个方差定标的磁极限具有同一指数的无接触纯幂二点。特别有一份**非高斯双向复返场**满足此结论。其 $p=2(1-a)$，$q=3-p=1+2a$，$1<q<2$。此场满足[半线有号平均准则](outer.md#精确式)，甚至 $D(s)=0$ 对每个 $s$ 成立。
2. 若有一列 $N\to\infty$ 使 $V_N$ 有界，则 $X_R$ 在所有正实半径上以 $p$ 正规变化。按固定盒单位的二点测度在**全格距**收敛到 $C|x|^{-q}dx$。还得
$$
                X_R=R^p\exp(o(\sqrt{\log R})).
$$
这里的 $C$ 是由盒质量一确定的正常数。两项都只涉及二点，不推出高阶磁矩共形或全格距场律唯一。

## 线性窗内的标度

用[对数系数的正表示](determinant.md#对数系数的正表示)置
$$
        B(t)=t\int_0^\infty e^{-tu}\eta(u)du,\qquad t>0 .
$$
有 $B(n)=nd_n$，$0\le B\le1$，对数坐标上的一阶导数有绝对常数上界，直接在积分中求导即可。若 $R\to\infty$ 沿某一列满足
$$
   B(R t)\to a \qquad(t>0\text{ 的每一紧段上一致}),                     \tag{1}
$$
则沿这一列对任意 $s>0$ 有
$$
 \log\frac{h(s/R)}{h(1/R)}
       \to -2a\int_0^\infty\frac{\cos(su)-\cos u}{u}du
       =2a\log s.                                                    \tag{2}
$$
这里 $h(\omega)=(2-2\cos\omega)F(\omega)$。确实，取 $\epsilon R\le n\le M R$ 用 (1) 及 Riemann 和，头部由 $d_n\le1/n$ 至多 $C_s\epsilon^2$，尾部由 $d_n$ 递减和分部求和至多 $C_s/M$。积分恒等式可先乘 $e^{-\delta u}$ 后对 $s$ 求导得到，再用同样的尾界去掉截断。

于是 $F(s/R)/F(1/R)\to s^{2a-2}$。由[轴谱确定三维极限](../../non-gaussianity/spectrum/rank.md#从格点轴谱到质量谱)，在任一磁场收敛子列，盒归一协方差的 Fourier 密度必为 $C_0|p'|^{2a-2}$。常数为正因 $F(1/R)\asymp X_R$。$0\le a\le1/2$ 由 $cR\le X_R\le CR^2$ 给出。逆 Fourier 变换得 $C|x|^{-(1+2a)}$，无接触项，常数由[盒和的极限](../../os/field.md)决定。端点 $a=0,1/2$ 在此步容许。

## 次对数上界

按[行列式离差公式 (2)](determinant.md#结论)，若 $V_N=o(\log N)$ 且 $a_N\to a$，则
$$
         \sum_{n\le N}\frac{(B(n)-a)^2}{n}=o(\log N),\qquad
         \int_0^{\log N}(B(e^t)-a)^2dt=o(\log N).
$$
后式由对数导数有界，逐区间 $[n,n+1]$ 换积分的总误差有界。令 $L=\lfloor\log_2 N\rfloor$。按 $j=1,\ldots,L$ 等权取根，$t\mapsto B(2^j e^t)$ 作为额外坐标加入[场律平移表](../../non-gaussianity/selection/return.md#用磁场律作为表中坐标)，用紧段一致拓扑。由等度连续性可取平移经验极限。在任意固定紧段上，$B(2^j e^t)-a$ 的平方积分的平均趋零，因为上式中的每个位置仅被有界次计入，端点只多 $O(1)$。故经验极限中几乎处处这个额外坐标恒等于 $a$。任一这样的支撑表可由真实格点逼近，满足 (1)，故全部具有上述纯幂二点。

由[任意前缀的非高斯频率](../../non-gaussianity/recurrence/window.md#全部前缀上的频率与每个固定长度的过去窗口)，能取非高斯且 $1<p<2$、双向复返的表。此时盒质量的指数必须为 $p=2-2a$，排除两端。按 (2) 选出的二点正对应 $w(E)=c E^{2a}$，代回[精确式 (1)](outer.md#精确式)得到 $D(s)=0$。

## 有界上界

若 $V_N$ 沿无界序列有界，取其中 $a_N\to a$ 的子列。对任意固定初段应用离差公式再取极限，有
$$
            \sum_{n\ge1}\frac{(B(n)-a)^2}{n}<\infty .
$$
这时对数坐标上的平方积分也有限。由一致 Lipschitz 性，$B(t)\to a$ 于 $t\to\infty$。故 (1) 在整个半轴成立，二点全列结论随之成立。将盒大小换成 $sR$，盒和的极限给出 $X_{sR}/X_R\to s^{2-2a}$。最后，
$$
     \log X_R-(2-2a)\log R
              =-2\sum_{n\le R}\frac{B(n)-a}{n}+O(1).
$$
在任一固定初段之后用 Cauchy–Schwarz，将平方可和尾取得任意小，即得所报的次平方根对数误差。无需预设归一化恰为纯幂。
