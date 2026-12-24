# 任意稀少的同号表以后，横色在余图上的 Wick 系数

**研究推导，待复核。** 有限零场铁磁单位球面图，固定整数 $N\ge3$。写 $z=s^1+\mathrm i s^2,\ Y=\sqrt2(s^3,\ldots,s^N)$，$V(p,q)=\langle z_p\bar z_q\rangle$。在[一枚额外同号探针](../replica/coefficient.md)中，新桥和旧桥有同一个反端。这里允许新桥的两个端都在近处。在[双臂一访的交错](../reconnect/relative.md)中再给第三轴独立的变元，把余图上的直达项和经过原有端点的项分开。

## 任意多枚旧标记

取 $k$ 个非负窗 $f_i$ 和非负窗 $W,p$。令
$$
 \begin{aligned}
       H&=\prod_{i=1}^k z_{f_i},\qquad
             A(B)=\langle H e^{\bar z_B}\rangle
                              =\langle H\bar z_B^k\rangle/k!,\\
       \lambda&=\partial_p\log A(W),\qquad
       S_W(p,p)=V(W,p)^2-\tfrac12\langle z_p^2\bar z_W^2\rangle,\\
       \eta&=\lambda\sqrt{S_W(p,p)}+\sqrt{S_p(p,p)} .
 \end{aligned}
$$
假定 $A(W)>0$。$\lambda$ 是整个对数导数，比[两窗角流](../replica/ward.md)中每枚标记的读数多一个 $k$。对任一实向量窗 $u$，$|u_i|\le p_i$，置
$$
    Y(u)=\sum_i u_i\cdot Y_i,\qquad
    \sigma_u^2=\sum_{a=3}^N V(u^a,u^a).
$$
按[实际时间表](../traceaxis/active.md#普通链的绝对时间)读 $k$ 条指定 $f_i\to W$ 的普通桥。用 $\Gamma$ 表所得历史，$\mathbb E_*$ 表按质量 $A(W)$ 归一，读数 $\langle\cdot\rangle_\Gamma$ 在余图计算，始终含实际半径。则对一切 $\ell\ge1$ 有
$$
  \boxed{\quad
     \left|[v^{2\ell}]\, e^{-\sigma_u^2 v^2/2}
              \mathbb E_*\langle e^{vY(u)}\rangle_\Gamma\right|
                        \le C_k\left(\frac{C_N\eta}{\sqrt\ell}\right)^\ell .
        \quad}                                                       \tag{1}
$$
常数与各窗、图和 $A(W)$ 无关。特别对 $|a|,|b|\le p$ 两个实窗，
$$
          \boxed{\qquad
           |\mathbb E_*V_\Gamma(a,b)-V(a,b)|\le C_{k,N}\eta .
                \qquad}                                              \tag{2}
$$
这次两个端均可与 $W$ 无关。若 $\eta\to0$，则 (1) 的整函数在复紧集上一致趋于一。$\sigma_u^2$ 有界时，所有固定阶的横色磁矩都恢复为相应协方差的高斯矩。此处只对旧表平均，没有把绝对值移入 $\mathbb E_*$。

## 一根实参数上的交错

给 $t>0$、实数 $-1\le x\le1$，写
$$
      B=W+tp,\qquad Z=z_p+\bar z_B+\mathrm i x\sqrt{2t}\,Y(u),
      \qquad a(x)=\tfrac12\langle Z^2\rangle=V(p,B)-t x^2\sigma_u^2 .
$$
这是[球面实锥](../../continuity/cone-source.md#实铁磁图)内的方向。确实第一轴处处为 $p_i+B_i$，横向虚部的模方为
$(p_i-B_i)^2+4t x^2 |u_i|^2\le(p_i+B_i)^2$。令 $H_j$ 是前 $j$ 个正标签的乘积，$H_0=1$。考察
$$
      F_j(v)=\langle H_j e^{v Z}\rangle,\qquad
              [v^j]F_j(v)=\langle H_j \bar z_B^j\rangle/j! .
$$
按平面荷守恒，首项为 $j$ 次。可先假设连通图且全部窗严格正。对 $F_j$ 除去 $v^j$ 和首系数后，实稳定逼近给乘积 $\prod_i(1+\lambda_{j,i}v^2)$ 的局部一致极限。各行非负、降序，缺位补零，
$$
              \lambda_{0,i+k}\le\lambda_{k,i}\le\lambda_{0,i}.
$$
这里各列先在同一份多项式逼近中计算。具体地，将 $v$ 换成 $-\mathrm i v$，各正标签也用独立锥变量逐个偏导，代回零。逼近保持平面转动和总奇偶性，因为单点式只用欧氏二次式，各向同性边作用使用成对缩并。因此低于 $j$ 的次数严格消失，而首系数由收敛最终非零。相邻两式在实轴的根交错，约去公共因子后零点处重数增加一，故第一枚正奇点在分母，见[逐个偏导的交错](../reconnect/clock.md#一次时间和同点)。以上也可再把正背景降到零。

在第零行，$\sum_i\lambda_{0,i}$ 趋于 $a(x)$，$\sum_i\lambda_{0,i}^2$ 趋于 $-\operatorname{cum}_4(Z)/12$。有
$$
           0\le-\operatorname{cum}_4(Z)\le C_N
                 \left(\sqrt{S_W(p,p)}+t\sqrt{S_p(p,p)}\right)^2
                    =C_N E_t^2 .                                   \tag{3}
$$
说明没有付 $V(W,W)$ 的原因。按[四腿二次型](average.md#两对变量的正性)分拆，$\bar z_W$ 只能配 $z_p$。有两枚 $W$ 时只需 $S_W(p,p)$。有一枚 $W$ 时，另外两枚是 $z_p,\bar z_{tp}$ 或两枚横向腿，因子有 $t$。任一有一枚 $W$、其余三枚绝对值受 $p$ 支配的 $S$ 的模至多
$C\sqrt{S_W(p,p)S_p(p,p)}$。确实先把后三窗逐根拆为非负。在与 $W$ 同属一对的变量上用[半正定性](../traceaxis/exchange.md#正交亏损的符号)的 Cauchy，余下两项分别用 $S_W$ 的逐项非负和[四窗界 (1)](average.md#两对变量的正性)。三个指定配对的亏损都是三种 $S$ 的线性组合。没有 $W$ 时，由荷平衡，必有 $t^2$，再用四窗界即可。

交错给 $\sum_i(\lambda_{0,i}-\lambda_{k,i})\le\sqrt{k\sum_i\lambda_{0,i}^2}$，以及 $\sum_i\lambda_{k,i}^2\le\sum_i\lambda_{0,i}^2$。对复数 $w$ 用 $|(1+w)e^{-w}|\le e^{|w|^2/2}$，取极限即得
$$
       \left|e^{-a(x)v^2}\frac{F_k(v)}{v^k A(B)}\right|
               \le\exp\{C_N\sqrt k E_t|v|^2+C_N E_t^2|v|^4\}.
                                                                    \tag{4}
$$
在 $|v|^2=\sqrt\ell/E_t$ 上取 Cauchy 系数，$\sqrt{k\ell}\le(k+\ell)/2$，得 $v^{2\ell}$ 系数至多 $C_k(C_N E_t/\sqrt\ell)^\ell$，$E_t=0$ 时用常数界即可。

## 只留不接横色的旧桥

(4) 中取出的系数是 $x$ 的次数至多 $2\ell$ 的实多项式。事实上至少 $k$ 枚负荷要留下，指数校正中每个 $x^2$ 也带 $v^2$。用区间 $[-1,1]$ 上的 Chebyshev 首项界，最高次系数至多再乘 $2^{2\ell}$。在该系数里原始的 $k$ 枚反端全部来自 $\bar z_B$，其余未配平的磁腿都在第三轴及其余横色上。令
$$
         C_\ell(B)=[w^{2\ell}]\,e^{-\sigma_u^2 w^2/2}
                                    \langle H e^{\bar z_B+wY(u)}\rangle .
$$
所取的 $x^{2\ell}$ 系数恰是 $(-2t)^\ell C_\ell(B)/A(B)$。这给出
$$
         |C_\ell(W+tp)|\le C_k A(W+tp)
             \left(\frac{C_N}{\sqrt\ell}
                 \left[\sqrt{S_W(p,p)}/t+\sqrt{S_p(p,p)}\right]\right)^\ell .
                                                                    \tag{5}
$$

$C_\ell(W+tp)$ 是 $t$ 的次数至多 $k$ 的多项式。按[固定正端以后的负实根](../replica/ward.md#固定图上一个相对估计)，$A(W+tp)\le A(W)e^{\lambda t}$。故在 $[a,2a]$ 上用 (5)，取 $a=1/\lambda$，若 $\lambda=0$ 则最后令 $a\to\infty$，再把这个固定次数的多项式插值回零，费用只依赖 $k$。得 (1)，因为
$$
     \frac{\langle H e^{\bar z_W+wY(u)}\rangle}{A(W)}
                      =\mathbb E_*\langle e^{wY(u)}\rangle_\Gamma .
$$
两平面色腿不能接到第三色以后的任何腿，所有 $k!$ 种接法抵消阶乘。先前的严格正和连通性条件现在可用连续性撤去。$\ell=1$ 时对单横色分别用 $(a+b)/2,(a-b)/2$ 就得 (2)。

## 用于两窗角流

在[幂零旋转](../replica/shear.md#若一枚反端的相对响应发散)的几何下取 $p=\sqrt r\,p_r,\ W=h_s/\sqrt r$。写 $L_*=1+\partial_p\log A(W)/k$，$\gamma=S_W(p,p)+S_p(p,p)$。$H=z_o^k$ 时直接由 (2)，有
$$
         \mathbb E_* V_\Gamma(p,p)
                           =V(p,p)+O_k(L_*\sqrt\gamma).
$$
在 $H$ 后另给任意固定 $m$ 枚 $z_p$ 时亦然。确实新分母 $A_m(W)$ 与 $A(W)$ 的比趋一，由[额外同号腿 (2)](../replica/coefficient.md#一个带号方向)。对于 $0\le t\le1/L_*$，有
$$
       A_m(W+tp)\le V(p,W+tp)^m A(W+tp)\lesssim_{k,m}A(W)
$$
用[同号逐次比较](../reconnect/pin.md#钉点后的同号源)即可。由系数非负，新对数导数至多 $C_{k,m}L_*$。故 $L_*\sqrt\gamma\to0$ 时，即使 $L_*\to\infty$，附加这些标记后的横色也恢复普通高斯矩。一般发散列上，[两截面费用 (3)](../replica/shear.md#角图条件化)的下界可加强为
$$
          \mathcal E_\phi+\mathcal I_\phi
            \gtrsim_k
           \frac{L_*^2}{1+\min\{\log L_*,L_*\sqrt\gamma\}} .
$$
这是必要条件，仍需上界。此处各结论允许在固定支撑时先取热力学极限。
