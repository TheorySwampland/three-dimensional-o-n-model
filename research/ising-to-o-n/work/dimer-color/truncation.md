# 厚面净流的压强与四点亏损倒数

本页给出[固定实指数判据](sixth.md)的定量版。直接在一批磁荷上用实轴多项式估计。只需[无重复谱](spectrum.md)的低碰撞概率，不需要对特征函数取商或除以可能很小的压强比。

取[闭盒六面](pressure.md)相同的三维最近邻铁磁 XY 自由态、两个非负磁窗 $f,g$ 以及同一光滑偶截断 $\chi$。令 $\rho>0$，假设
$$
 \operatorname{supp}f\subset[-R/4,R/4]^3,\quad
 \operatorname{supp}g\subset4Re_1+[-R/4,R/4]^3,\quad
 U=\langle z_f\bar z_g\rangle\ge\rho N(f)N(g)>0.
$$
写
$$
 d=1-\frac{\langle z_f^2\bar z_g^2\rangle}{2U^2},\qquad
 P_R(T)=\log[1;e^{T I(u_{1,+})}].
$$
则存在只依赖 $\rho$ 与固定转移谱锥的常数 $c>0,C,T<\infty$，使
$$
 \boxed{\qquad
 P_R(T)\ge c\min\{R,1/d\}-C .
 \qquad}                                                           \tag{1}
$$
$d=0$ 时取 $1/d=+\infty$。特别地，若 $P_R(T)=o(R)$，则在充分大尺度
$$
 d\ge \frac{c'}{1+P_R(T)} .
$$
本页没有证明 $P_R(T)$ 在临界点有界。

## 全纯函数的格点传播

固定 $a>0$。若 $h$ 在 $|\Im w|<a$ 全纯且模至多 $B>0$，在 $3\le k/R\le4$ 的整数格点 $k$ 处模至多 $D$，则有只依赖 $a$ 的 $0<\alpha<1,c,C>0$ 使
$$
 |h(0)|\le C B^{1-\alpha}D^\alpha+C B e^{-cR}.
 \tag{2}
$$
除以 $B$，可设 $B=1,0\le D<1$。取 $b=\min(a/12,1/16)$，$w_0=7/2$。对 $2\le l\le bR/4$，在 $[w_0-b,w_0+b]$ 上取 $l$ 个网格节点，各相邻节点间距至少 $b/(2l)$，例如等距分布后取最近网格点。以这些节点插值。在 $|w-w_0|\le b$ 内，第 $j$ 个 Lagrange 基多项式的模至多 $(4l)^{l-1}/(j!(l-1-j)!)$，从零编号，故其和至多 $C_0^l$。在 $|z-w_0|=5b$ 用 Cauchy 余项公式，每个 $|(w-w_j)/(z-w_j)|\le1/2$，误差至多 $2^{1-l}$。取 $l$ 为 $\min(bR/4,\log(1/D)/(2\log C_0))$ 的整数部分，$D=0$ 时取第一项。于是小盘上界为 $C(D^\eta+e^{-cR})$，其中 $\eta>0$。若 $l<2$ 增大常数即可。最后在条带内取包含 $0$ 和此闭盘的固定矩形并删除小盘。由 $\log|h|$ 的次调和性，小盘边界的正调和测度把该上界的固定正幂传到原点。这就给出 (2)。

## 一批磁荷

设 $L\ge1$ 为稍后选取的大常数，$T=100L$。取正整数 $n$ 满足
$$
 nd\le1/2,\qquad n\le\delta R
 \tag{3}
$$
其中 $\delta>0$ 可依赖 $L$。先假设 $P_R(T)\le n$，以下导出矛盾。按[磁荷记号](pressure.md#任意荷数与一片分离的测试)，
$$
 D_n=\frac{\langle z_f^n\bar z_g^n\rangle}{n!U^n}\ge e^{-n/2}
$$
由该文 (4) 得到。记各片在 $n$ 荷归一律下的均值为 $m_{i,\pm}$，闭盒的净流总和给
$$
 \sum_{i,\sigma} m_{i,\sigma}=-n .
 \tag{4}
$$
除 $(1,+)$ 外，另五片与两源均可分离。由该文 (6) 及 Jensen，
$$
 \frac T2 |m_{i,\sigma}|
 \le n\log(2/\rho)-\log D_n+P_R(T)/2
 \le n(1+\log(2/\rho)).
 \tag{5}
$$

## 横穿片的频率截断

设 $Y=I(u_{1,+})$。取 $f_k,g_k$ 为两窗沿 $e_2$ 同时平移 $k$ 格。令
$$
 B(s,k/R)=\frac{[z_{f_k}^n\bar z_{g_k}^n;e^{isY}]}{n!U^n}.
$$
有以下三种界。

* 实 $s$ 时，$B(s,w)$ 关于 $w$ 有统一条带 $|\Im w|<a$ 内的全纯插值，界为 $\rho^{-n}$，见[横穿片的磁荷转移 (5)](sixth.md#横穿片与复空间平移)。在实格点，按净流正测度还有 $|B(s,k/R)|\le D_n$。
* $3\le k/R\le4$ 时，横穿片与两磁窗可分，故在 $|s|\le 2L$ 的复盘上有 $|B(s,k/R)|\le(2/\rho)^n e^{n/2}$。这是[单侧反射](pressure.md#任意荷数与一片分离的测试)和 $P_R(T)\le n$，用了 $\Phi_R(t)$ 在 $0\le t\le T$ 不减。
* $w=0$ 时，闭盒总和等于 $-n$。用另五片的单侧反射及 Hölder，在 $|s|\le 2L$ 上得到 $|B(s,0)|\le e^{2Ln}(2/\rho)^n e^{n/2}$，即[闭盒估计 (6)](sixth.md#横穿片与复空间平移)。

对 $p\ge1$，记 $c_p(k/R)$ 为实区间 $-1\le v\le1$ 上 $v\mapsto B(Lv,k/R)$ 的第 $p$ 个 Chebyshev 系数。它在同一 $w$ 条带有模至多 $2\rho^{-n}$ 的全纯插值。确实，取 $\theta\in[0,\pi]$ 上的 Riemann 和逼近
$$
 \frac{2}{\pi}\int_0^\pi B(L\cos\theta,w)\cos(p\theta)\,d\theta.
$$
对每个 Riemann 和只需有限个频率的条带插值，再取局部一致收敛子列。格点上被积函数连续，极限给所需系数。此处不需要任选的插值随频率可测。

若 $3\le k/R\le4$，用第二种界将 $v$ 的 Taylor 级数截到 $p-1$ 次，实区间余项至多为 $2^{1-p}(2/\rho)^n e^{n/2}$，低次多项式不影响第 $p$ 个系数。故由 (2) 及第三种界分别得
$$
 \begin{aligned}
 |c_p(0)|&\le e^{C_1 n}2^{-\alpha p}+e^{C_1 n-c_1 R},\\
 |c_p(0)|&\le e^{(C_1+2L)n}2^{-p}.
 \end{aligned}                                                       \tag{6}
$$
$C_1,c_1,\alpha$ 均不依赖 $L$。第一式的第二项与第二式右侧取较小者，再用几何平均放大。选 $\delta=\delta(L,\rho)$ 足够小，使 $(C_1+L)\delta\le c_1/2$。于是
$$
 |c_p(0)|\le e^{C_1 n}2^{-\alpha p}+2^{-p/2}.
 \tag{7}
$$
第二种条带界消去高阶尾项时用到了 $n\le\delta R$。没有对实网格以外的 $w$ 声称实指数可控。

取足够大的常数 $K$，与 $L$ 无关，令 $q=\lceil Kn\rceil$。由几何级数和 $D_n\ge e^{-n/2}$，(7) 保证
$$
 \sum_{p>q} (1+p)|c_p(0)|\le D_n .
$$
所以 $v\mapsto B(Lv,0)$ 截到 $q$ 次所得多项式在 $[-1,1]$ 上模至多 $2D_n$，在零点截去的导数部分模至多 $D_n$，因为 $|T_p'(0)|\le p$。Chebyshev 级数在内点可逐项求导，由 (7) 也直接得到。由 Bernstein 内点导数不等式，
$$
 L D_n |m_{1,+}|=|\partial_v B(Lv,0)|_{v=0}
 \le (2q+1)D_n .
 \tag{8}
$$
复多项式的导数界只需转一个常相位再取实部。

最后选 $L$ 充分大，使 (8) 与五倍 (5) 的绝对值上界之和小于 $n$，与 (4) 矛盾。先定 $L$ 再定 $\delta$，全部量与 $R,n$ 无关。故每个满足 (3) 的正整数 $n$ 都有 $P_R(T)>n$。取 $n=\lfloor\min(\delta R,1/(2d))\rfloor$，若为零直接用 $P_R(T)\ge0$。这就证明 (1)。
