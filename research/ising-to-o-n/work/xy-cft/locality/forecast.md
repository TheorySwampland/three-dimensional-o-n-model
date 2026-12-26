# 小球磁矩与全外部的高斯报告

**研究推导，待复核。** 取[完整外部单相位](outside.md)的自由 XY 磁极限，$1/2<\Delta<3/2$。内窗 $f_1,\ldots,f_n$ 支在半径 $r$ 的球内，$\|f_i\|_{\mathcal H}\le1$，写
$$
           Z=\prod_i\Phi(f_i),\qquad
     Y_j=\Phi(g_j)+N_j,\qquad
                   \sum_j\|g_j\|_{\mathcal H}^2\le B .
$$
所有外窗 $g_j$ 支在同心半径 $R\ge8r$ 的球外。$N_j$ 是独立标准高斯且独立于磁场，报告可数，外部无直径限制。则当 $R/r\to\infty$，
$$
        \boxed{\qquad
         B=o(\log(R/r))\quad\Longrightarrow\quad
                     \|E[Z\mid Y]-E Z\|_p\to0
                        \quad(1\le p<\infty).
               \qquad}                                             \tag{1}
$$
不加柱曲率、真球壳分隔或高阶伸缩协变。任意固定 $B$ 时，右侧有 $C_{p,n,B}\exp(-c_{p,n,B}(\log(R/r))^\epsilon)$ 上界，$\epsilon>0$。再加[有号磁窗的亚高斯界](../smoothing/wave.md)，固定 $B$ 时可改为 $C(r/R)^c$，$c>0$ 允许依赖 $B$。任意与内窗无关的后处理仍满足同一上界，只要求后处理以 $Y$ 为唯一场信息。

## 线性增长的截断半径平方

修改[实特征函数的衰减分层](damping.md#以非负权把信号分层)，将其中 $b_i$ 改为 $C_0/i$，$C_0$ 足够大，保留同一门槛 $a_0$。记新权为 $w_m(x)$。依然有
$$
         w_m=\sum_\alpha c_{m,\alpha} e^{-a_{m,\alpha}x},
             \qquad a_0\le a_{m,\alpha}\le C_0(1+\log m),\qquad
                     \sum_\alpha|c_{m,\alpha}|\le3^m .
$$
且
$$
        \sum_m w_m(x)=1,\qquad
                 \sum_{m>M} w_m(x)
                   \le C e^{-c M}+\mathbf1_{\{x>c' M\}} .            \tag{2}
$$
确实，若 $x\le c'M$，编号在 $[M/2,M]$ 的成功概率至少 $1/2$，只需 $c'$ 足够小。每次成功贡献至少 $C_0/M$。取 $C_0\ge16a_0$，未越过门槛的概率即由二项式指数尾控制。对每个固定 $x$ 送 $M$ 到无穷，也得到权和为一。

## 只对外端取实 Fourier 变换

先取 $d$ 份报告，令 $X=(\Phi(g_j))_{j=1}^d$，$F u=\sum_j u_j g_j$。则所求一阶范数为
$$
       \|E[Z\mid Y]-E Z\|_1
               =\int\left|E[(Z-EZ)\mathcal E(y,X)]\right|\,d\gamma_d(y).
$$
将一写成 $w_m(|X|^2)$ 的和。对 $m\le M$，每个指数项都可用[实特征函数变换 (1)](damping.md#一个固定衰减率)，只须在信号的有限测度中加入符号权 $Z-EZ$，证明相同。于是该项的一阶范数至多
$$
         C\left\|
              E\left[(Z-EZ)e^{i\sqrt{2a_{m,\alpha}}\Phi(Fu)}\right]
                                              \right\|_{L^2(\gamma_d(du))}
                \le C_n(r/R)^{a_n}
                                \big(1+\sqrt{B(1+\log m)}\big).
$$
这里用[外相位幂衰减 (1)](outside.md)及 $E_u\|F u\|_{\mathcal H}^2\le B$。

对 $m>M$，用 (2)、$\int\mathcal E(y,X)d\gamma_d(y)=1$ 和 Cauchy，合计的一阶代价至多
$$
                   C_n(e^{-c M}+\Pr\{|X|^2>c'M\}^{1/2}).
$$
取 $M$ 为 $\log(R/r)$ 的充分小固定倍数下取整，$3^M$ 至多为 $(R/r)^{a_n/2}$。若 $B\le M$，由[各阶矩常数多项式界 (3)](growth.md#跨尺度)及 Markov，
$$
           \Pr\{|X|^2>c'M\}\le C e^{-c(M/B)^{1/(2A)}},
$$
其中 $A$ 为该文矩指数，$B=0$ 时尾项为零。若另有所有有号源的亚高斯上界，在该式可取 $A=1/2$。合并所得两部分即为一阶结论。$E[Z\mid Y]-EZ$ 的任意固定阶矩由[有号磁矩](packet.md)和 Jensen 一致有界，插值给一般 $p$。可数表用条件鞅收敛，最后对任意后处理再用 Jensen。

该结论对比的是固定阶磁读数和受总信号方差限制的整个外部。未处理可把噪声任意压小的完整磁场，亦未对已经读取邻近环带后的条件增益作断言。
