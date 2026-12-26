# 四维整球的体积与凸收缩的长弦

**条件推导，待复核。** 在[四维切片](slice.md)的前提下，若不共形，可以把切片内的体积条件加强到一个整球。同时得到原空间凸收缩在一段直线上的退化。以下 $C$ 可以逐项增大，均不依赖任意预定的 $D>0$。

## 结论

沿用该文的 $V,v,u,Z_v,F,G$ 和 $L$。对同样两种方式选择的 $V$，有概率至少 $L^{-C}$ 的 $v$ 满足以下结论。存在 $u_0\in V$，$|u_0|\le L^C$，置 $r=L^{-C}$，则
$$
 \boxed{\quad
       |Z_v(u_0)|\le C\sqrt{\log L},\qquad
       \operatorname{Vol}_4 Z_v(B(u_0,r))\le L^{-D}.
       \quad}                                                       \tag{1}
$$
可以令 $D$ 先充分增大。更具体地，令 $y_0=G(Z_v(u_0)+v)$，存在 $y_1$，使
$$
 \boxed{\begin{aligned}
       |y_0|+|y_1|&\le L^C,\qquad
           |(y_1-y_0)_V|=r/2,\\
       \sup_{y\in[y_0,y_1]}|F(y)-F(y_0)|
                   &\le L^{-D}.
 \end{aligned}}                                                     \tag{2}
$$
下文还给出 $y_0,y_1$ 可同时落在同一只任意预定小的负幂半径球内，此时允许 $C$ 依赖这个另选的幂。大小 $D$ 仍与 $C$ 无关。没有断言任意方向的一维直线都有退化。

## 混合坐标的局部变化

先给出一个只用凸输运的估计。写 $G=\nabla\psi$，$\psi(0)=0$，$D^2\psi\ge I$，定义
$$
    h(u,v)=\min_{z\in V}\{\psi(z+v)-u\cdot z\},\qquad
    Y(u,v)=G(Z_v(u)+v).
$$
定出 $u$ 后，$h$ 关于 $v$ 凸，因为最小化前对 $(z,v)$ 联合凸。定出 $v$ 后，它关于 $u$ 凹。最小点是 $Z_v(u)$，故
$$
             \nabla_u h=-Z_v(u),\qquad \nabla_v h=Y(u,v)_{V^\perp}.
$$
由 $|Z_v(u)|\le |u|+|G(v)|$ 和[增长上盖](slice.md#输运一阶矩在稀有集上的质量)，$h$ 与一阶导数在 $|u|,|v|\le L^{C_1}+2$ 上各有固定幂上界。全空间中至多 $L^{C_2}(1+|u|+|v|)^2$，这些幂不看高阶导数。

给定任意固定 $C_1,C_3,C_4>0$，有 $b<\infty$ 使除去 $du\,d\gamma_{V^\perp}(v)$ 质量至多 $L^{-C_3}$ 的位置外，在 $|u|,|v|\le L^{C_1}$ 内有
$$
               \sup_{|u'-u|\le L^{-b}}
                    |Y(u',v)-Y(u,v)|\le L^{-C_4}.                   \tag{3}
$$
这里的 $du$ 是未归一的四维 Lebesgue 测度。特别地，例外位置的质量直接在**混合坐标**中计算。

为证此式，固定 $u$，给 $v$ 的凸性余项记号
$$
       R(a)=h(u,v+a)-h(u,v)-\nabla_v h(u,v)\cdot a\ge0 .
$$
对标准高斯 $\xi\in V^\perp$ 及 $0<\sigma\le1$，有
$$
    \sup_{|a|\le\sigma}R(a)\le C\mathbb E_\xi R(\sigma\xi).
$$
确实在指定 $a$ 作支撑超平面，事件
$\nabla R(a)\cdot(\sigma\xi-a)\ge0$ 概率有绝对正下界。其上 $R(\sigma\xi)\ge R(a)$。这里不按高维球体积取平均。再对独立标准高斯 $v$ 积分，右侧除去常数即
$$
       \mathbb E_v\big[h(u,\sqrt{1+\sigma^2}\,v)-h(u,v)\big]
                          \le L^{C_5}\sigma^2 .
$$
最后一步沿直线积分，所用高斯矩由 $n\lesssim L^3$ 及增长上盖支付，对 $|u|\le L^{C_1}$ 一致。

在 $u$ 球上积分，用 Markov 可得除去所列例外位置后，
$\sup_{|a|\le\sigma}R(a)\le L^{C_6}\sigma^2$，其中 $C_6$ 不依赖 $\sigma$。对 $|u'-u|\le\sigma^2$ 及任一单位向量 $e\in V^\perp$，有
$$
 \begin{aligned}
   \sigma\big(\nabla_v h(u',v)-\nabla_v h(u,v)\big)\cdot e
   &\le h(u',v+\sigma e)-h(u',v)-\sigma\nabla_v h(u,v)\cdot e\\
   &\le R(\sigma e)+2L^{C_7}|u'-u|.
 \end{aligned}
$$
最后一步只在 $u$ 方向用一阶导数上盖。取 $\sigma=L^{-b/2}$，$b$ 充分大，同时 $Y(u',v)_V=u'$，就得到 (3)。

## 整球

取[切片质量 (6)](slice.md#换成四维体积)的混合坐标版本。其中报告事件 $E$ 是
$\{|d\Omega|\ge L^{-C_8}\}$。在选择 $\Omega$ 时，$J$ 可任意大，且
$$
  \|d\Omega\|_{2,\mu}\le L^{-J},\qquad
                \|\nabla d\Omega\|_\infty\le L^{C_9}.
$$
高一阶上盖同样来自[频带上的原函数输入](../hodge/fixed.md#选一张有信号的局部表)的固定阶导数界。把形式乘大球截断时，截断的正阶导数皆可取至多固定常数。$C_8,C_9$ 与 $J$ 无关。

按该文 (6) 及其截断，对允许的 $V$，满足
$$
        |u|,|v|\le L^{C_1},\quad |Z_v(u)|\le C_1\sqrt{\log L},
                    \quad |d\Omega(Y(u,v))|\ge L^{-C_8}
$$
的 $du\,d\gamma_{V^\perp}(v)$ 质量至少 $L^{-C_{10}}$。这里还加了 $|v|$ 的截断，可用该文 (3) 后的全向高斯权。取 (3) 的 $C_3>C_{10}+1$，$C_4>C_8+C_9+2$。则在下界的至少一半质量上，以所给 $u$ 为中心、半径 $r=L^{-b}$ 的四维球内恒有
$$
       |d\Omega(Y(u',v))|\ge L^{-C_8}/2,\qquad
           |Z_v(u')|\le C_1\sqrt{\log L}+1 .
$$
投影到 $v$ 的概率至少固定负幂，因 $u$ 球的体积有多项式上盖。

另一方面，由 $\mu(|d\Omega|\ge L^{-C_8}/2)\le4 L^{2C_8-2J}$，按原本高斯坐标 $(z,v)$ 积分再用 Markov，除概率至多 $L^{-J+2C_8}$ 的 $v$ 外，
$$
       \gamma_V\big\{ z:\ |d\Omega(G(z+v))|\ge L^{-C_8}/2\big\}
                                                  \le 4 L^{-J}.
$$
在 $|z|\le C_1\sqrt{\log L}+1$ 上四维高斯密度有固定负幂下界。故选 $J$ 充分大可得 (1)，$u_0$ 即取上述任一合格的 $u$。整个半径及根概率均在选 $J$ 以前取定。

## 由体积到直线

写 $g(u)=-h(u,v)$，$\nabla g=Z_v$，$0<D^2g\le I$。设
$$
       \delta=\min_{|x|=r}
              \{g(u_0+x)-g(u_0)-Z_v(u_0)\cdot x\}.
$$
若 $|p-Z_v(u_0)|<\delta/r$，则 $g(u)-p\cdot u$ 在闭球上的极小点必在内部。因而梯度像含半径 $\delta/r$ 的开球。由 (1)，$\delta\le C r L^{-D/4}$。在给出极小的 $x$ 所在的半径上，由凸性，相对 $u_0$ 的支撑超平面的余项至多 $\delta$。对任意 $0\le D^2 f\le I$ 的光滑函数，
$$
      \tfrac12|\nabla f(b)-\nabla f(a)|^2
             \le f(b)-f(a)-\nabla f(a)\cdot(b-a).
$$
这是在 $b$ 对 $f-\nabla f(a)\cdot(\,\cdot\,)$ 沿负梯度走一步。故取
$y_1=Y(u_0+x/2,v)$，由上述不等式用于 $g$ 得
$|F(y_1)-F(y_0)|\le\sqrt{2\delta}$。再对 $F$ 的凸势使用同一不等式。整段上相对 $y_0$ 的余项至多
$(F(y_1)-F(y_0))\cdot(y_1-y_0)\le |y_1-y_0|\sqrt{2\delta}$。在 (1) 先增大 $D$ 即得 (2)，取 $C_4$ 任意大可同时缩短 $|y_1-y_0|$ 的上限。
