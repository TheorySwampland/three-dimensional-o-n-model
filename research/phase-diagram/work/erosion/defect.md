# 一颗星对远端与本端的不同影响

研究推导，待复核。三维最近邻铁磁 XY、零场、全格自由极限，写 $G(x)=\langle z_0\bar z_x\rangle$，$z_v=e^{\mathrm i\theta_v}$。只对以 $0$ 为端点的六条边作相同的局部扰动，将边强从 $\beta$ 改为 $t\beta$，点积记作 $G^t(i,j)$。以下把本端二点的有限距离偏差和远端单源的读数作比较。

## 两种读数

在 $\beta_\chi\le\beta\le\beta_c$，对 $0<t<\infty$，置
$$
  U_t(x)=\frac{G^t(0,x)}{G(x)},\qquad
  V_t(x)=\lim_{|y|\to\infty}\frac{G^t(x,y)}{G(x-y)},\qquad
  U_t(\infty)=V_t(0).
$$
极限由[一荷秩一](../../../ising-to-o-n/work/xy-threshold/separation.md#结论)给出，下文也会使用它的局部一致性。记
$$
  B(x)=\left.\partial_t V_t(x)\right|_{t=1},\qquad
  D(x)=\left.\partial_t[U_t(x)-U_t(\infty)]\right|_{t=1}.
$$
距离 $r=|x|$ 本页取欧氏范数。取[普通二点严格幂](../xy/endpoint.md#结论)的 $p>1$。有带原符号的
$$
 \boxed{\qquad
 \liminf_{R\to\infty}\frac{1}{\log R}
  \sum_{x\ne0}\frac{(1-r/R)_+^3}{4\pi r}\,D(x)
                   \ \ge\ \beta p(p-1) .
 \qquad}                                                          \tag{1}
$$
特别有 $r\to\infty$ 的一列位置满足 $D(x)\ge c_\beta/r^2$。

若 $\beta_\chi<\beta_c$，在开温带中几乎每个 $\beta$ 上还有
$$
 \boxed{\begin{aligned}
        &0\le B(x)\le C_\beta\log^C(2+r)/r^3,\
        &\sup_{0\le t\le T}|V_t(x)-1|\le r^{-3+o(1)}
                                     &&(T<\infty).
 \end{aligned}}                                                    \tag{2}
$$
存在 $x_n$，$r_n=|x_n|\to\infty$，使对几乎每个固定 $0<t<\infty$ 都有
$$
 \boxed{\qquad
   |U_t(x_n)-U_t(\infty)|\ge r_n^{-2-o(1)} .
 \qquad}                                                          \tag{3}
$$
将 (3) 中的 $U_t(\infty)$ 换成 $U_t(\infty)V_t(x_n)$ 也成立。$x_n$ 可以依赖 $\beta$，但不用随 $t$ 选取。两式中的 $o(1)$ 只表达幂次，常数可并入其中。

因而若有假设温带，同一个六键改动在两种读数上会差至少一个幂次的量级。在开温带内正测度的一组 $\beta$ 上，若对正测度的一组 $t$ 有
$$
       |U_t(x)-U_t(\infty)|\le C_{\beta,t} r^{-\epsilon_{\beta,t}}
                                    |V_t(x)-1|^a,\qquad
                 a\ge 2/3,\quad \epsilon_{\beta,t}>0
$$
对全部充分远位置成立，便可排除开温带。导数版本只需 $D(x)$ 的单侧上界，例如 $D(x)\le C_\beta B(x)^a$ 且 $a>2/3$。这些上界都还没有证明。

## 一端六键的消去

设 $k$ 遍历 $0$ 的近邻。对 $\theta_0$ 分部积分，$x\ne0$ 时得
$$
 \frac{\beta}{2}
       \sum_k\left[G(x-k)-\langle z_0^2\bar z_k\bar z_x\rangle\right]
                                                     =G(x).
$$
算 $U_t(x)$ 在 $1$ 处的导数时，方括号内改用加号，再扣去配分函数的导数。因此
$$
 \left.\partial_t U_t(x)\right|_{t=1}
    =\frac{\beta\sum_k G(x-k)}{G(x)}-1-6\beta G(e_1).
$$
送 $x$ 至无穷，各个固定平移比趋于一，得到
$$
        D(x)=\beta\frac{\Delta G(x)}{G(x)},\qquad
        \Delta f(x)=\sum_{k\sim0}\big[f(x+k)-f(x)\big].             \tag{4}
$$
选择六条键同时改变的用途正是消去一阶空间差分。这里没有取 $D(x)$ 的正部。

## 对数格林权

说明 (1) 的格点估计。置 $f=-\log G$，有
$$
     p\log(2+r)-C\le f(x)\le C\log(2+r),\qquad
     |f(x)-f(y)|\le C\log^2(2+r)/(1+r)\quad (y\sim x).
$$
左边来自严格幂，上界由[轴值及位置比较](../../../ising-to-o-n/work/infrared/scale.md)得到。差分界用[任意方向的相对差分](../../../ising-to-o-n/work/large-charge/relativegradient.md#一侧有界的插值)，参见[在多项式小的量级上插值 (2)](../xy/direction.md#在多项式小的量级上插值)，这一部分在整个闭温带适用。

取 $h(x)=(1-r/R)_+^3/(4\pi r)$，令 $h(0)=1$，记
$$
    L=\sum_x h(x)\Delta f(x)=\sum_x f(x)\Delta h(x).
$$
当 $2\le r\le R+1$，有
$$
        \Delta h(x)=\frac{6(1-r/R)_+}{4\pi R^2r}
                   +O\left(r^{-5}+R^{-4}\mathbf1_{|r-R|\le1}\right).
$$
确实离开边界用连续 Laplace 算子加四阶 Taylor 余项，在边界附近则函数和该主项都是 $O(R^{-4})$。误差乘 $f$ 后求和有界。主项的和为 $1+O(1/R)$，且乘 $|\log(r/R)|$ 后的和有界。前者可把单格误差用 $C/(R^2r^2)$ 控制，积分按 $4\pi r^2\,dr$ 求得，后者分二进壳。因此
$$
                 p\log R-O(1)\le L\le C\log R .
$$

对无向边 $xy$ 写 $a=f(x)-f(y)$，$w_{xy}=e^{-|a|}(h(x)+h(y))/2$。由 $e^a\ge1+a+e^{-|a|}a^2/2$ 有
$$
   \sum_x h(x)\frac{\Delta G(x)}{G(x)}
                    \ge -L+\sum_{xy}w_{xy}(f(x)-f(y))^2 .
$$
写
$$
   J=\sum_{xy:w_{xy}>0}\frac{(h(x)-h(y))^2}{w_{xy}}.
$$
则 $J\le\log R+O(1)$。在 $2\le r\le R/2$ 对三个正坐标方向各取一条边，它们的合计为
$$
       \frac{1}{4\pi r^3}
       +O\left(\frac{\log^2(2+r)}{r^4}+\frac1{Rr^2}\right).
$$
这是因为 $\nabla h=-x/(4\pi r^3)+O(1/(Rr))$，二阶导数为 $O(r^{-3})$，且 $4\pi r h(x)=1+O(r/R)$ 在这里离零有界。主项按单格积分求和为 $\log R+O(1)$。在 $R/2\le r\le R+1$，以 $2(\sqrt{h(x)}-\sqrt{h(y)})^2$ 控制 $(h(x)-h(y))^2/(h(x)+h(y))$，由 $\sqrt h$ 的 $O(R^{-3/2})$ Lipschitz 界总计为 $O(1)$。原点附近也只付有界代价。

分部求和后对 $L$ 用 Cauchy，末式中的梯度平方和至少是 $L^2/J$。故保留 $x=0$ 时总和的下界为
$$
      -L+\frac{L^2}{\log R+O(1)}\ge p(p-1)\log R-O(1).
$$
原点项有界，由 (4) 得 (1)。若 $D(x)<c_\beta/r^2$ 在充分大处处处成立，用 $\sum_{1\le r\le R}1/(4\pi r^3)=\log R+O(1)$，取 $c_\beta<\beta p(p-1)$ 即矛盾。

## 固定大小的扰动

令 $S=\beta\sum_{k\sim0}\cos(\theta_0-\theta_k)$，$W_t=\langle e^{(t-1)S}\rangle$。则
$$
    F_x(t)=W_t U_t(x),\qquad A_x(t)=W_t V_t(x)
$$
均为整函数，在 $|t|\le T$ 上有只依赖 $\beta,T$ 的界，$F_x$ 在 $|x|\to\infty$ 时局部一致地趋于 $A_0$。为证，先取 $W_t G^t(i,y)/G(i-y)$，把指数按 $t-1$ 展开。第 $l$ 次插入的每个 Fourier 项绝对值至多 $C(l+1)G(i-y)$，这里 $i=0$ 或者 $y$ 送至无穷且 $i$ 固定。事实上由[跨团腿上界](../../../ising-to-o-n/work/xy-threshold/separation.md#固定局部更改下的短程项)，将 $y$ 处单腿与剩余各正腿逐一配对求和。每个新二点只需与 $G(i-y)$ 比较。当 $i=0$ 时用三角乘积及单键正下界，当 $i$ 固定且 $y$ 送远时各比值都趋一。于是次数 $l$ 的系数至多 $C(l+1)(6\beta)^l/l!$，对 $A_x$ 的极限系数也一样且常数与 $x$ 无关。各项极限用一荷秩一，阶乘上界给所需的局部一致性，亦能逐项微分。

设有开温带。由[逐位置预算 (1)](../xy/direction.md#结论)，在其中几乎每个 $\beta$，
$$
       B(x)=\beta\sum_{k\sim0} b_{0-k}(x)
                           \le C_\beta\log^C(2+r)/r^3 .
$$
在 $0\le t\le1$，用[同时削弱有限组键](../../../ising-to-o-n/work/xy-threshold/dormant/sprinkle.md#一次随机删块的确定下界)先对有限端点应用，再送一腿至无穷，得 $0\le1-V_t(x)\le C B(x)$。这也可以从双角展开直接看到，因为 $W_t^2\partial_t G^t(x,y)$ 有非负的 $t$ 幂级数系数，而 $W_t$ 在实紧区间离零有界。$t=0$ 时星心孤立，$V_0(x)$ 仍使用 $x\ne0$。

为将估计传到任意固定 $T\ge2$，对 $A_x-W$ 在 $1$ 处截到
$$
               n=\left\lceil\frac{10\log r}{\log\log r}\right\rceil ,
$$
只看充分大的 $r$。在 $[0,T]$ 上误差至多 $r^{-8}$。对次数至多 $n$ 的实多项式 $P$ 和测度为 $m>0$ 的可测集 $E\subset[0,T]$，有
$$
       \|P\|_{[0,T]}\le(C T/m)^n\|P\|_E .                            \tag{5}
$$
在 $E$ 的闭包中按累积测度等距取 $n+1$ 个点，相邻距离至少 $m/(n+1)$，用 Lagrange 插值，各项分母另带 $j!(n-j)!$，相加即得。取 $E=[0,1]$，放大因子 $r^{o(1)}$，这就证明 (2)。

最后对前面选出的 $D(x)\ge c_\beta/r^2$ 的位置，在 $F_x-A_0$ 上用同样的截断。截断多项式在 $1$ 处的导数恰为 $D(x)$，因为两整函数在 $1$ 处都取一。导数的多项式 Markov 界给 $\|P\|_{[0,T]}\ge c_{\beta,T} n^{-2}r^{-2}$。对任意固定 $0<\delta<1$，取
$$
       E=\{0\le t\le T:|U_t(x)-U_t(\infty)|<r^{-2-\delta}\} .
$$
则 $\|P\|_E\le C_T r^{-2-\delta}$，故由 (5)
$$
                 |E|\le C T(C_{\beta,T} n^2 r^{-\delta})^{1/n}
                               \longrightarrow0 .
$$
对 $T$ 取整数、$\delta$ 取正有理数，沿进一步同一子列使每种例外集的测度之和有限，得到 (3)。
