# 由几何伸缩导数的符号逼出纯幂

**条件推导，待复核。** 三维自由 XY 在 $\beta_\chi$ 取一份[非高斯双向复返场](convex.md#两向同时控制振幅和整个历史)，$q=3-p=2\Delta\in(1,2)$。本页只用几何坐标伸缩下的一阶导数，**不假定**伸缩在磁场空间中已有酉实现。对原格点尚缺这条导数的符号。与[过去半轴的模读数](tip.md)相比，下面的检验不用变分、谱对数或解析带。

## 结论

对实光滑紧支窗 $k$，支在 $(0,\infty)$，在正时间轴写
$$
         X_s(k)=e^{\Delta s}\int k(r)\phi^1(e^s r,0)\Omega\,dr ,
   \qquad
         I(k)=\Im\langle X_0(k),\partial_s X_s(k)|_{s=0}\rangle .
$$
内积第二槽线性。这是正能 Wightman 表示，$X_s(k)$ 在[一次轴谱](../modular/axis.md#时间轴谱)上等于 $e^{\Delta s}\widehat k(e^s E)$，$\widehat k(E)=\int e^{iEr}k(r)dr$。只要
$$
                       \boxed{\quad I(k)\ge0\quad}                  \tag{1}
$$
对所有上述实窗成立，原场的二点必为无接触纯幂 $C|x-y|^{-2\Delta}$。这里 $\Delta$ 只在证明中需要，(1) 的实际检验中将乘子 $e^{\Delta s}$ 去掉不会改变虚部。用 $\sigma$ 记轴谱，(1) 也就是
$$
            \int E\Im(\overline{\widehat k(E)}\,\widehat k'(E))
                                           d\sigma(E)\ge0.          \tag{2}
$$
这是固定 Schwartz 函数对原格[正转移谱](angular.md#只用有限-gram-测试)的一个线性检验。

## 两个方向的匹配窗口

固定一个非负非零的上述 $k$，简记 $X_t=X_t(k)$。若 $h$ 是另一固定实窗，$Y_t=X_t(h)$，则
$$
       |\langle X_s,Y_t\rangle|
             \le C_{k,h}e^{-\Delta|s-t|}w(\max(s,t)).                \tag{3}
$$
这里 $w(u)=e^{qu}b(u)^2$ 为[高斯探针的振幅](convex.md#两向同时控制振幅和整个历史)。事实上设 $m=\max(s,t)$，先把另一窗的 Fourier 变换用常数控制，再用 $m$ 处的快速衰减。按 $e^m$ 伸缩并以 $b(m)$ 归一的场，其一次轴谱在 $[0,L]$ 的质量至多 $C(1+L^3)$，见[归一轴值上界](../modular/recurrent.md#回到真实样本)。这给 (3)。将 $X_s,Y_t$ 任意固定次对数微分，或在谱积分内先取绝对值，证明相同。

取 $0<\eta<\Delta$。在[匹配振幅的两向返回 (2)](convex.md#两向同时控制振幅和整个历史)的两列时间 $a$ 上有
$$
        w(a+v)\le C_\eta e^{\eta|v|},\qquad w(a)\longrightarrow1 .
$$
因此在 $|u|\le1$ 上一致有
$$
 \begin{aligned}
 &\int (1+|t-a-u|)|\langle X_t,X_{a+u}\rangle|dt\le C ,\\
 &J(a+u)\longrightarrow J(u),\qquad
            J(v)=\int\Im\langle X_t,X_v\rangle dt .                 \tag{4}
 \end{aligned}
$$
首式用 (3)。次式中将积分变量写成 $a+t$，每个有界段上由归一化样本复返及[谱连续性](angular.md#频带的正差)得一致收敛，尾部用首式。需要匹配的是带权的谱，因而保留 $w(a)\to1$。

## 阶梯的二次型趋零

取非负 $\psi\in C_c^\infty((-1,1))$，积分为一。对每个 $n$，从各方向选择 $n$ 个上述返回时间，排成
$$
                 a_1<\cdots<a_n<-n<n<a_{n+1}<\cdots<a_{2n}.
$$
相邻间隔大于三，(4) 次式在各个中心的误差至多 $1/n$。写 $\epsilon_j=1$ 于 $j\le n$，其余为 $-1$。取紧支光滑函数
$$
        u_n(t)=\frac1n\sum_{j=1}^{2n}\epsilon_j
                         \int_{-\infty}^{t-a_j}\psi(v)dv,\qquad
        Z_n=\int u_n(t)X_t dt.
$$
$0\le u_n\le1$，在任一固定紧区间最终为一，$\|u_n'\|_\infty\le C/n$。$Z_n$ 是一枚真实紧支轴窗，其几何伸缩导数为 $\dot Z_n=-\int u_n'(t)X_t dt$，因为 $X_t$ 的坐标伸缩恰为 $X_{t+s}$。由 (4)，
$$
 \begin{aligned}
      I(Z_n)&:=\Im\langle Z_n,\dot Z_n\rangle
            =-\int u_n'(t)u_n(t)J(t)dt+O(1/n)\\
            &=-\frac1n\sum_{j=1}^{2n}\epsilon_j u_n(a_j)
                      \int\psi(v)J(v)dv+O(1/n)=O(1/n).
                                                                    \tag{5}
 \end{aligned}
$$
第一行把另一槽的 $u_n(s)$ 换成 $u_n(t)$，用 Lipschitz 常数、(4) 首式及 $\int |u_n'|=2$。第二行再用中心附近的振幅匹配。上升段的中心值为 $(j-1+\alpha)/n$，下降段为 $1-(j-n-1+\alpha)/n$，$\alpha=\int_{-\infty}^0\psi$，所以带符号的和有界。

## 同一个虚部在所有尺度相等

对每个 $h,v$，在 (1) 用 $Z_n+\lambda Y_v$，$\lambda$ 任意实数。(5) 及二次多项式的判别式给
$$
           \Im\langle Z_n,\dot Y_v\rangle
                     +\Im\langle Y_v,\dot Z_n\rangle\to0 .
$$
第二项由 $\|u_n'\|_\infty\to0$ 和 (3) 趋零，第一项可由 (3) 通过极限，因为 $\log w(s)=o(|s|)$。因此
$$
          \Im\int\langle X_t,Y_v\rangle dt
                \quad\text{与 }v\text{ 无关}.                        \tag{6}
$$
在有界 $v$ 段上，对 $v$ 求导也由 (3) 支配。

设 $\delta=\pi\Delta/2$。直接积分第一槽，得
$$
       \int e^{\Delta t}\overline{\widehat k(e^tE)}dt
        = E^{-\Delta}e^{-i\delta}\Gamma(\Delta)
                              \int_0^\infty k(r)r^{-\Delta}dr .
$$
可在换元后乘 $e^{-\epsilon e^t E}$ 再送 $\epsilon\downarrow0$。最后的常数严格正，Fubini 由 (3) 的绝对值版保证。故
$$
      e^{\Delta v}\Im\left(e^{-i\delta}\int E^{-\Delta}
                                \widehat h(e^v E)d\sigma(E)\right)
                        \quad\text{与 }v\text{ 无关}.                 \tag{7}
$$
此式可用 $h(r)=e^{-r}\mathbf1_{r>0}$。确实以紧支正半轴光滑函数逼近，保持 $L^1$ 范数和总变差一致有界，Fourier 变换有 $C/(1+E)$ 上盖。由[轴谱累计界](axis.md)以及 $\Delta<q<1+\Delta$，(7) 在每个固定 $v$ 处均可送极限。

## 一次变号

记 $dM(t)$ 为 $E^{-q}d\sigma(E)$ 在 $t=\log E$ 下的推前。$M$ 的单位区间质量在两端至多次指数增长。代入 $\widehat h(E)=1/(1-iE)$，(7) 成为
$$
             \int a(v+t)dM(t)=\text{常数},\qquad
    a(u)=e^{\Delta u}\frac{e^u\cos\delta-\sin\delta}{1+e^{2u}} .     \tag{8}
$$
按 $z=e^u$ 换元用 Euler 积分，
$$
 \int e^{i\xi u}a(u)du
    =\frac\pi2\left(
       \frac{\cos\delta}{\cos(\delta+i\pi\xi/2)}
      -\frac{\sin\delta}{\sin(\delta+i\pi\xi/2)}\right).             \tag{9}
$$
它只在 $\xi=0$ 消失，因为通分后的分子是 $i\sinh(\pi\xi/2)$。特别 $a$ 的积分为零，且只从负到正变号一次。因此
$$
             B(u)=\int_u^\infty a(r)dr
$$
严格为正且指数衰减。$\int B(v+t)dM(t)$ 非负，由 (8) 在整条实轴仿射，故为常数。$B$ 在一个单位区间上有严格正下界，因而 $M$ 的所有单位区间质量一致有界。此时可作温和分布 Fourier 变换，由 (8)–(9) 知 $\widehat M$ 支在零点。于是 $M$ 有多项式密度，单位区间界使其为常数。还原得 $d\sigma=C E^{q-1}dE$。Laplace 变换、欧氏旋转和无接触性给所述纯幂二点。

这里的正半轴短窗已充分。双向匹配返回只用于 (4)–(5)，没有以双向比较代替完整的伸缩律。
