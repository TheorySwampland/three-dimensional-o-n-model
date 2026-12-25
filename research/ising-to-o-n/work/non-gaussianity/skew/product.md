# Laplace 磁窗的整面预测可以无损乘任意固定阶普通磁窗

**研究推导，待复核。** 三维最近邻铁磁球面，固定有限整数 $N\ge2$，[偶周期磁化率端点](../../continuity/endpoint.md)的平移不变零场，先送热力学极限。无需 W 或二荷纪录。关键是将一份普通磁窗写成镜面读数和一份预测很小的余项。两条相邻次数的恒等式可以消去只有任意小幂损失的二阶余项。

## 结论

用[单窗的高矩](trace.md#结论)的 $R,M_j,m,\Pi,\Theta,\mathcal P$。以下用帽表示给定**镜面 $\Pi$ 自身**上的全部真实自旋。由[整层 Markov 性](../../ising-ii/plane.md#整层-markov-性)，对任一仅在同一侧的读数，给定镜面的预测等于给定另一闭侧的预测。用冒号作高斯 Wick 扣项，协方差始终是所取格点磁窗在原零场的二点。取
$$
       D=X(f),\quad D'=X(f'),\quad
                   U=\widehat D,\quad Q=\widehat{{:}DD'{:}} .
$$
均在同一开侧，可以用不同固定实轴。对任一普通磁读数
$$
       B=\sqrt{R/M_j}\sum_i w_i s_i^a,\qquad
       |w_i|\le C R^{-3},\qquad \operatorname{supp} w\subset Q_{CR},
$$
和任意固定 $p<\infty$，$p\ge1$，有
$$
       \boxed{\qquad
               \mathbb E\big[(U^2+Q^2)|B|^p\big]\lesssim_p m .
           \qquad}                                                 \tag{1}
$$
可以使用任意有限张此类窗和相应固定多项式。允许 $B$ 和 $D,D'$ 同侧、异侧、支撑交叠或跨过镜面。下文还证明 (1) 可直接用于以下的 Poisson 镜面读数 $b$。对 $Q$ 的[高矩估计 (1)](trace.md#结论)，若颜色不同，用实方向联合指数或同色与异色共用一枚磁窗的极化。具体证明在末节。

## 镜面上的线性读数

先将 $B$ 限制在一份开侧，以它为正侧。处理 $B$ 在正侧时先取它与 $D,D'$ 同侧；在负侧时可将 $D,D'$ 同时作反射，给定镜面后的预测完全不变。对任一正侧格点 $x$，记 $H(x,u)$ 为三维简单随机游走从 $x$ 出发在镜面上的首次到达分布。令
$$
        b=\sqrt{R/M_j}\sum_{u\in\Pi}\sum_x w_x H(x,u)s_u^a ,
              \qquad r=B-b .
$$
$b$ 的窗有总绝对量 $O(1)$、每点高度 $O(R^{-2})$，这里都不计公共的 $\sqrt{R/M_j}$。确实对每个固定深度，沿该层求和 $\sum_x H(x,u)=1$，只有 $O(R)$ 层。

对于在 $(D,D',B,b,r)$ 中任取的两枚 $A,C$，记 $V(A,C)=\langle AC\rangle$。有
$$
      |V(A,C)|\lesssim1,\qquad
      |V(A,\Theta C)|\lesssim m
                       \quad\big(A\in\{D,D',r\}\big).               \tag{2}
$$
后一式允许 $C=b$。为证，记 $K$ 为格点 $-\Delta_{\rm lat}$ 的衰减 Green 核。在本页的单位下，任两枚所用窗的二点可用 $\kappa R K(x-y)$ 代替，误差 $O(m)$，$\kappa=2\pi c_\rho$。事实上记 $l=1+|x-y|$，按[磁二点的相对误差 (2)](../plateau/mono.md#结论)，
$$
   \left|\frac R{M_j}\langle s_x^a s_y^a\rangle-\kappa R K(x-y)\right|
          \lesssim m\,\frac{R}{l}
                   \left((R/l)^\lambda+(l/R)^\lambda\right),
                 \qquad \lambda=-\log_2\rho<1/16 .
$$
从 $k=\lfloor\log_2 l\rfloor$ 换到 $j$ 时，
$|M_j-M_k|+\nabla M_k\lesssim M_jm\rho^{-|j-k|}$，按该页 $\nabla M$ 的权公式求和即可。格点核与 $1/(4\pi |x-y|)$ 的误差为 $O(l^{-2})$，可由 Fourier 表示在零频附近减去光滑截断的 $|p|^{-2}$ 后沿最大方向分部两次得到，差核的二次导数为 $O(|p|^{-2})$ 可积。截断连续项是牛顿核与质量一的迅降函数卷积，有同样精度。此误差由 $M_j m\gtrsim\rho^j$ 吸收，小 $l$ 也可用该界。

全部窗满足[二维窗](surface.md#分散在任意远处的窗)的局部质量条件。故以上误差按距离壳可和，主项同样有界。对 $A=D,D'$ 把格点 Laplace 移到 Green 核，因两侧间隙得零。对 $A=r$ 用每个在闭对侧的 $y$ 所给的调和式
$$
                   K(x-y)=\sum_{u\in\Pi}H(x,u)K(u-y).
$$
这是有界调和函数在首次到面时停下的结果，首次到面几乎处处有限。遂得 (2)。

## 余项的三次及以上

对所用窗及其镜像任意 $2l\ge4$ 枚磁标签，联合累积量的绝对值至多
$$
                       C_{l,\epsilon} m^{(1-\epsilon)l/2} .          \tag{3}
$$
用[二维窗的四阶亏损](surface.md#结论)对各绝对值窗之和，继以[同纵轴的根幂和和极化](../summable/average.md#六阶)，把六阶改成任意固定阶即可。若全部标签都是原来高度 $O(R^{-3})$ 的体积窗，不出现 $b,r$，由[相对四阶](../arrival/radial.md#结论)可取 $\epsilon=0$。奇数阶均为零。

令 $P_k$ 是 $k$ 枚在 $D,D',r$ 中任取标签的 Wick 乘积。则
$$
               \|\widehat P_1\|_2\lesssim\sqrt m,\qquad
               \|\widehat P_k\|_2\lesssim_k m^{(1-\epsilon)k/4}
                                          \qquad(k\ge2).             \tag{4}
$$
确实反射平方中，真实整面上的 $b$ 可以同时留在两侧。Wick 扣项消去所有纯同侧二点块。跨侧二点由 (2) 付 $m$，其余块按 (3)。所以 $k\ge3$ 时，固定 $\epsilon<1/12$ 后均有超过 $1/2$ 的固定幂次。所有固定阶的未预测及预测高矩一致有界，由 (2)–(3) 及条件 Jensen 直接得到。因此将 $k\ge3$ 的这些预测再乘 $b$ 的任一固定多项式，仍有 $L^2$ 界 $O(\sqrt m)$。具体地在 (4) 和任意高固定阶之间插值到略高于二阶，再对 $b$ 用 Hölder。二阶没有这样使用。

对原体积磁窗，分别有
$$
    \big\|\widehat{{:}D B^k{:}}\big\|_2
       +\big\|\widehat{{:}DD' B^k{:}}\big\|_2\lesssim_k \sqrt m
                                      \qquad(k\ge0).                \tag{5}
$$
事实上出现四阶及以上累积量的分拆已付 $m$。只含跨面二点时，任何含 $D$ 的跨面线由 (2) 也已支付。

## 相邻次数相消

记 $h=V(B,B)-V(r,r)$，$d=V(D,b)$，$d'=V(D',b)$，这些数都由 (2) 有界。令 $P_k(x)$ 暂改表示 $\exp(tx-h t^2/2)$ 的 $t^k/k!$ 系数，$P_0=1$。置 $V_1=\widehat{{:}D r{:}}$。有精确形式幂级数恒等式
$$
        \widehat{{:}D e^{t B}{:}}
          = e^{t b-h t^2/2}
              \left[\widehat{{:}D e^{t r}{:}}
                       -d t \widehat{{:}e^{t r}{:}}\right].
$$
这是把 $B=r+b$ 代入正规化指数，$b$ 对镜面可测。在 (5) 中取该式任一固定次数，括号内带 $d$ 的项由 (2) 给 $O_{L^2}(m)$，允许先乘固定次 $b$。其余用 (4)，仅保留含 $U,V_1$ 的项，得到
$$
                \|P_k(b)U+k P_{k-1}(b)V_1\|_2\lesssim_k\sqrt m
                         \qquad(k\ge1).
$$
用 $k$ 及 $k+1$ 两式，视为关于 $U,V_1$ 的两行。行列式
$$
           (k+1)P_k(b)^2-k P_{k-1}(b)P_{k+1}(b)
$$
最高项为 $b^{2k}$，其余系数一致有界。在 $|b|\ge C_k$ 上直接求逆即得 $b^kU$ 与 $b^{k-1}V_1$ 的二阶范数为 $O_k(\sqrt m)$。在补集用 (4) 的第一项及 $k=1$ 的两项式即够。因此 $U,V_1$ 可乘任意固定次 $b$。

对 $\widehat{{:}D D' e^{t B}{:}}$，同样的右侧括号内为
$$
  \widehat{{:}D D' e^{t r}{:}}
  -dt\,\widehat{{:}D' e^{t r}{:}}
  -d't\,\widehat{{:}D e^{t r}{:}}
  +dd't^2\widehat{{:}e^{t r}{:}} .
$$
这里两份 $D,D'$ 的相互收缩在两边相同。仅保留第一项常数系数，得到 $\|P_k(b)Q\|_2\lesssim_k\sqrt m$，由归纳得 $\|b^kQ\|_2\lesssim_k\sqrt m$。

## 回到普通窗

记 $T=U$ 或 $Q$。由[高矩 (1)](trace.md#结论)有 $\|T^2\|_2\lesssim m^{(1+\delta)/2}$。这里不同颜色时，可把该证明中的 $X(f)$ 换成固定维数的任意实线性组合 $\sum_a X^a(f_a)$。对数系数界用 (3) 所引的共同纵轴极化，网格按同一位置将每个 $f_a$ 分片，全部跨面及负二次场的论证对这个实随机量照用。最后对 $Q$ 极化。

取任一固定正偶数 $k$。有
$$
    \mathbb E[T^2 B^k]
       =\mathbb E\!\left[
          T^2 \sum_{l=0}^k \binom kl b^{k-l}\widehat{r^l}\right].
$$
每个 $r^l$ 换成 Wick 幂的线性组合，系数由 (2) 有界。常数项均由上节支付 $O(m)$。其余项在先乘 $b$ 的固定幂后由 (4) 及插值给二阶范数 $O(m^{1/2-\delta/4})$，这里可为 (3)–(4) 另取充分小的固定 $\epsilon$。与 $T^2$ 作 Cauchy 即得 $O(m^{1+\delta/4})$。所以 (1) 成立。若 $B$ 跨镜面，拆为两份再用正偶次幂的凸性；落在镜面上的体积窗部分可以并入任一侧，令这部分的 $H(x,\cdot)$ 为本点质量。多个测试的结论用 Young 不等式或带权 Hölder 即得。
