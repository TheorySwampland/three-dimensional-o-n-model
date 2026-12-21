# 由实环上的 Laplace 幂估计延拓复快度

**研究稿，待复核。** 以下为解析引理。它允许在第一条磁腿的相反半空间仅有幂损失的相位差商，不必先取得整个反向管域上的多项式界。等式中的 $|\cdot|$ 在实空间表 Euclidean 范数，复空间平方 $w^2=\sum_i w_i^2$ 不带共轭。

设 $H$ 在 $\mathbb R^3\setminus\{0\}$ 上光滑。设某个 $0<\delta<2/3$ 及常数 $C$ 使每个 $r>0$ 及 $k=0,1,\ldots$ 有
$$
  \sup_{|y|=r} (|\Delta^k H(y)|+|\nabla\Delta^k H(y)|)
     \le C^{k+1}(1+r^{-1})^C e^{Cr}
                    ((2k)!)^\delta r^{-2\delta k}.                 \tag{1}
$$
还设相对于第零、第一轴的两个正管域分别有延拓
$$
         \Re y_i>|\Im y_{\perp i}|,\qquad i=0,1,                    \tag{2}
$$
其中 $\perp i$ 是除 $i$ 以外的两个坐标。在各管域中有
$|H(y)|\le C(1+|y|+(\Re y_i-|\Im y_{\perp i}|)^{-1})^C$。固定 $t>0,\ c\in\mathbb R$，令
$$
            h(s)=H(t\cosh s,-{\rm i}t\sinh s,c)
                           \qquad(s\in\mathbb R).
$$
则 $h$ 是 $e^s$ 的有限 Laurent 多项式，次数界只需 (2) 中的增长幂。下文用到 $\delta=3/5$。

## 迭代 Green 公式

写
$$
       \Gamma_k(x)=\frac{(-1)^k |x|^{2k-1}}{4\pi(2k)!}
                              \qquad(k=0,1,\ldots).
$$
以 $D=-\Delta$ 记正 Laplace，则 $D\Gamma_0=\delta_0$，$D\Gamma_k=\Gamma_{k-1}$ 于 $k\ge1$。取任一同心环域 $A=\{a<|x|<b\}$，$a>0$。对实 $y\in A$，反复使用 Green 公式有
$$
 H(y)=\sum_{k=0}^\infty\int_{\partial A}
       \Big[\Gamma_k(y-x)\partial_n D^k H(x)
            -D^kH(x)\partial_{n_x}\Gamma_k(y-x)\Big]\,dS_x .         \tag{3}
$$
这里 $n$ 是该环域的外法向。保留至 $k=N$ 时余项是
$\int_A\Gamma_N(y-x)D^{N+1}H(x)\,dx$，对固定环域由 (1) 及 $\delta<1$ 趋零。也可先打去以 $y$ 为中心的小球，$k\ge1$ 时它的边界项都趋零。

## 两个不同大小的球面

写 $w(s)=(t\cosh s,-{\rm i}t\sinh s,c)$，有 $w(s)^2=t^2+c^2=:d>0$。给 $U\ge1$，在 $|\Re s|\le U$ 一致有 $\|w(s)\|\le L=C_{t,c} e^U$。取 $L$ 足够大，令
$$
                      a=d/(10L),\qquad b=10 L .
$$
在两个边界上 $\Re((w(s)-x)^2)$ 分别至少 $d/2$ 与 $b^2/2$。因此在 (3) 的边界核中使用主支平方根得到关于 $s$ 的全纯函数。它在 $s=0$ 附近等于由 (2) 给出的原函数，因 (3) 本来在实 $y$ 的开球上相等，且右侧在该球的某个复邻域全纯。

估算每项时，外球的核和法向导数至多付 $C^{k+1}(1+k)L^{2k}/(2k)!$，内球只付 $C_{t,c}^{k+1}(1+k)L/(2k)!$，后者因为不带共轭的平方有固定上界。代入 (1)，吸收面积和固定多项式，两个级数分别受
$$
 C e^{C L}\sum_{k\ge0}
                \frac{(C L^{2-2\delta})^k}{((2k)!)^{1-\delta}},
 \qquad
 C L^C\sum_{k\ge0}
                \frac{(C L^{2\delta})^k}{((2k)!)^{1-\delta}}
$$
控制。常数允许依赖 $t,c$。由阶乘下界或按项比值在最大项处分开，得到
$$
       \sup_{|\Re s|\le U}|h(s)|
                      \le C\exp(C e^{\gamma U}),\qquad
              \gamma=\max\{1,\delta/(1-\delta)\}<2 .              \tag{4}
$$
两个级数局部一致收敛，因原点附近相同，各条带定义相容，遂得 $2\pi{\rm i}$ 周期整函数。这里选择半径反比于 $L$ 的内球是为了使内边界项的增长幂严格小于二。

## 留一个象限

在 $\cos(\Im s)>0$ 或 $\sin(\Im s)>0$ 处，(2) 的余量分别为
$$
          t\cos(\Im s)e^{-|\Re s|},\qquad
          t\sin(\Im s)e^{-|\Re s|}.
$$
在相应的连通带中，原管域的值等于整函数，先在含实轴的第一带，再从与它相交的第二带作唯一延拓，其余用周期性。故 $F(\zeta)=h(\log\zeta)$ 是穿孔平面上的单值全纯函数。在去掉扇形
$$
                \pi-\epsilon\le\arg\zeta\le 3\pi/2+\epsilon
$$
之后有 $|F|\le C_{t,c,\epsilon} (|\zeta|+|\zeta|^{-1})^M$，其中 $M$ 只依赖管域幂。边界射线上也有同一估计。取 $\epsilon>0$ 小，使开角 $\omega=\pi/2+2\epsilon$ 满足 $\gamma<\pi/\omega$。在该扇形内 (4) 给一致的指数型上界
$C\exp(C(|\zeta|^\gamma+|\zeta|^{-\gamma}))$。

在扇形外圆部分 $|\zeta|\ge1$ 将 $F$ 除以足够高的整数次 $\zeta^m$，$m\ge M$。取 $\gamma<\gamma'<\pi/\omega$，再乘 $\exp(-\eta (e^{-{\rm i}\theta_0}\zeta)^{\gamma'})$，其中 $\theta_0$ 为扇形中线，取中线处为正的幂支。因余弦在扇形闭角上严格为正，任意固定 $\eta>0$ 时可将外圆送至无穷后用最大模原理，得到不依赖 $\eta$ 的界。再令 $\eta\downarrow0$。对倒数变量重复，故 $F$ 在零与无穷处均至多有 $m$ 阶极点。这证明了有限 Laurent 结论。
