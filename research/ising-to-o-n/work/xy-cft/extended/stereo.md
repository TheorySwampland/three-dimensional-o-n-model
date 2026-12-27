# 一对镜像环带给共同外测或同时消去

**研究推导，待复核。** 仍取[两份实际报告链](share.md)，以 $r,\tilde r$ 为起始原格单位。两份实际访问可有任意额外物理荷。在每端分别归一格长，位置均按相同的相对格胞取。下文固定非磁轨道 $O$，取[实正底轨道和](orbit.md) $e$，底能 $D$。仅在 $\Gamma$ 不变实部取 $w_t=W_O(t)e,\ l_t=l_t^e$，此处 $l_t$ 为标量。允许在有限群平均后使用。

## 同一支上的检验

给任意小的 $0<\varepsilon<1/10,\ 0<z<1$。按[实际字母环带](optic.md#结论)取充分好的单步精度，再取 $n=\lceil x L/\log K\rceil$，$x>0$ 固定充分小，$x<z$，$L=\log(e/d)$。使用[各层乘积](glass.md#带任意精度的估计) $\Psi=\Psi_{t,n}$。在支撑外取坐标镜面，距起始中心 $JrK^n$，$J$ 为充分大的固定整数。中心、镜面和反射后的环带按报告网对齐，$b$ 为奇数。记 $\vartheta$ 为该反射，定义
$$
 \begin{gathered}
       H=\Psi\,\vartheta\Psi,\qquad
       h_p=p(H),\quad h_{\tilde p}=\tilde p(H),\\
    \mathcal R_p(X)=K^{Dn} \frac{p(X H)}{\sqrt{h_p}},\qquad
    Y_p= \frac{\Psi}{\sqrt{h_p}} .
 \end{gathered}                                                       \tag{1}
$$
分母只在大于零时使用。$H$、$\Psi$ 从同一固定偏移的起始报告和共同私有处理产生，仅须半宽 $O(K^n)=o(d^{-z})$。$X$ 为起始壁上的读数，亦可为内部读数，先按真实角预测，各环带只读外侧。两端同取
$$
       B_n=A_{t+(n-1)\log K}\cdots A_t,\quad
       a_n=l_{t+n\log K} B_n w_t,\quad
       v_n=B_n w_t/a_n,\quad
       \Lambda_n=a_n^{-1}l_{t+n\log K}B_n .
$$
这些量带各自实际律下标，此处省略。取 $b_p=\sqrt{p(v_n\,\vartheta v_n)}$，$v_n$ 是末壁函数。令 $M$ 表末壁自由一阶。设 $c_J>0$ 为在同样位置和单位上，基点物理正底 $e$ 的反射范数。反射可取整数镜面，有限群取正底轨道时包括反射共轭。则有
$$
 \begin{gathered}
      c_J/2 \le b_p\le 2c_J,\qquad |b_p-c_J|\le\varepsilon,\qquad
      \|\Lambda_n-l_t\|\le\varepsilon,\\
                d^{z}\le a_n\le d^{-z}.
 \end{gathered}                                                       \tag{2}
$$

存在 $\beta,\gamma>0$，在每一对实际层必有以下两项至少一项成立。第二项的 $Y_p$ 在 $M$ 中均先预测至末壁。

* 两侧均有
$$
       |l_t X|\le \varepsilon m_r(X)+C d^\beta\|X\|_\infty .
                                                                    \tag{3}
$$
若使用整个轨道外行，对不具对称性的 $X$ 也有此式。
* 两侧的 $h_p,h_{\tilde p}$ 均至少为 $d^z$，且
$$
 \boxed{\begin{aligned}
        M\big(Y_p-v_n/b_p\big)&\le C d^\gamma,\\
        \big|\mathcal R_p(X)/(a_n b_p)-\Lambda_n X\big|
                                               &\le C d^\gamma m_r(X),\\
        \left|\frac{h_p}{h_{\tilde p}}-1\right|
           +\sup_{|U|\le1}
             \left|\frac{p(UH)}{h_p}
                   -\frac{\tilde p(UH)}{h_{\tilde p}}\right|
                                               &\le C d^\gamma .
 \end{aligned}}                                                       \tag{4}
$$
前两行也对另一端成立，末行的 $U$ 为整个起始盒及共同私有数的任意可观测函数。$Y_p$ 因而能在末壁的 $M$ 范数内以任意预定小的**固定**误差实现 $w_{t+n\log K}/c_J$，另有趋于零的幂误差。首两行中 $a_n,b_p,\Lambda_n,v_n$ 是各端自身的量，没有对它们直接作跨律相减。

在 (3) 和 (4) 中，$\varepsilon,z$ 可先确定，$\beta,\gamma$ 在此后取。可以另加 $q_P(H)\le d^{M_0}$ 的要求，$M_0$ 为任意给定的数。只需在全部幂次选定后令[不动律下每层的算子界](optic.md#结论)足够小。第一项不要求 $h_p,h_{\tilde p}$ 本身有特定的下界。

## 末壁预测与归一化

按[一维主项的两向乘积 (4)–(5)](ray.md#一维主项的两向乘积)，可使
$$
 \begin{gathered}
      2^{-n}\le a_n\le 2^n,\qquad
      M(v_n-w_{t+n\log K})+\|\Lambda_n-l_t\|\le C\epsilon_0,\\
      M(B_n X/a_n-v_n\Lambda_n X)
                               \le C\kappa^n m_r(X),\qquad
                         \kappa<2^{-20}.
 \end{gathered}                                                       \tag{5}
$$
$\epsilon_0$ 是预定的单步精度。$\Lambda_n 1\ge-C\kappa^n$，因 $B_n$ 正且 $v_n$ 正部的范数有共同正下界。$J$ 可在精度前固定，$w$ 的极限反射范数为 $c_J>0$，由相同点态的热向量、严格正底及物理能量的谱分解得出。具体按[原格点标签](alphabet.md#一枚点的读法)在镜面取真空热向量，正底轨道和的标量两点在距离 $2J$ 处是正数。对两份末壁函数，反射配对的模至多 $C M(X_1)M(X_2)$，因为[两盒同时切开](../transmission/finite.md#一份真场上的多盒)。由 (5) 的第二项取 $\epsilon_0$ 充分小即得 (2) 的前两项。平移和反射时同一模板的朝向按真实对称性选择。

记
$$
       y_p=\Lambda_n 1,\qquad u=x\log_K 2.
$$
$\kappa^n\le d^{20u}$，$a_n\in[c d^u,C d^{-u}]$。若 $y_p<d^{2u}$，则对任意不变实输入有
$$
         |\Lambda_n X|\le (|y_p|+C\kappa^n)\|X\|_\infty .
$$
这是[非负锥比较](ray.md#几乎处处的正性)用于 $\|X\|_\infty\pm X$。因而可用 (3)，$\beta=u$。整个轨道的向量版用[一次群平均](glass.md#带任意精度的估计)，只须先减小 $\epsilon_0$。若两端都如此已得第一项。

否则交换两端设 $y_p\ge d^{2u}$。两圈的祖先格胞互离，且每圈在本端末壁的条件平均恰为 $K^{-Dn}B_n1$。因此
$$
      \left|K^{Dn}\sqrt{h_p}/a_n-b_p|y_p|\right|\le C\kappa^n .
                                                                    \tag{6}
$$
这用单镜范数的三角不等式和 (5)。有 $h_p\ge c d^{2Dx+6u}$。选 $x$ 足够小使
$$
                   2Dx+6u<z/2,\qquad
                   a x+(2Dx+6u)/\rho<1/2 .
$$
还须满足两端所留步数。由[共同盒上的 Hölder 估计](share.md#配对及转移)，两处 $h$ 相对误差及整个条件律的总变差至多 $C d^{1/2}$。两者均至少 $d^z$。并且由另一端的 (6) 反推 $|y_{\tilde p}|\ge c d^{4u}$，由负部上盖得 $y_{\tilde p}>0$。故两端均有 $y\ge d^{5u}$。以各自 (6) 除 (5) 取 $X=1$ 的式子，得到 (4) 首行，费用至多 $C d^{15u}$。对一般 $X$，由分隔，
$$
       \mathcal R_p(X)=p\!\left[(B_n X)\,\vartheta Y_p\right]
$$
右端的 $Y_p$ 只取末壁预测。再用 (5) 及 (4) 首行给第二行。取 $0<\gamma<\min(15u,1/2)$ 即可。若两端共同用 $Y=\Psi/\sqrt{h_p}$ 一种标量归一，(4) 首行也仅多相对 $O(d^\gamma)$，因为各端末壁预测的范数已有共同上盖。

第二项让两份实际律在**起壁外测与末壁内列**上共用同一套字母。若要在同一半径上同时指定二者，仍须处理两壁之间的长时间变换。这里没有把这种变换视作有界的固定倍率。
