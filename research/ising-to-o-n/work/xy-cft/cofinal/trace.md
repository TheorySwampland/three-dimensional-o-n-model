# 立方压强余项由同一边长的一次加倍控制

**原格定理，研究推导待复核。** 取三维零场最近邻铁磁 XY，固定 $\beta>0$。$p(a,b,c)$ 是边长 $a,b,c$ 的周期盒每点对数配分，$p_n=p(n,n,n)$，$\mathsf p$ 是体极限。$H(a;b,c)$ 表[周期截面的归一化热迹对数](../../ising-ii/thermal.md)，首个自变量是时间长度。沿用[立方绕数](../../ising-ii/winding.md) $W_n$，取任一坐标方向。以下在每个整数 $n\ge4$ 分别成立，不假设其它边长的热迹受控。

## 一次加倍

有
$$
 \boxed{\quad
     n^3(p_n-p_{2n})\le\Pi_n:=n^3(p_n-\mathsf p)
                          \le 8n^3(p_n-p_{2n}).
       \quad}                                                      \tag{1}
$$
此式适用于每个方向都有正层转移的模型。证明只用
$$
   p(2n,b,c)\le \tfrac12[p(n,b,c)+p(\infty,b,c)] .                 \tag{2}
$$
固定截面，正转移 $K$ 有 $\operatorname{Tr}K^{2n}\le\|K\|^n\operatorname{Tr}K^n$，取对数便有 (2)。其余边长的任意部分取无穷时亦成立，因为每点压强沿各轴不增，逐次极限都是相应边长上的下确界。对 $p(2n,2n,2n)$ 逐坐标用 (2)，末端的八项中一项是 $\mathsf p$，其余七项不超过 $p_n$。这就给出 (1) 的上界，下界也是单调性。

## 单点质量

设 $z_n=\Pr(W_n=0)$。对任意 $A<\infty$ 和 $0<\epsilon<1$，下列任一输入都给 $\Pi_n\le C_{A,\epsilon}$。

* $z_n\ge\epsilon$，或 $\Pr(|W_n|\le A)\ge\epsilon$。
* $\Phi_n(\pi/2):=\mathbb E e^{\mathrm i\pi W_n/2}\ge\epsilon$。
* $H(n;n,n)\le A$。

反之若 $\Pi_n\le A$，则 $H(n;n,n)\le A$、$z_n\ge e^{-A}$，且 $\inf_{\theta\in\mathbb R}\Phi_n(\theta)\ge c_A>0$。因此在同一无界列上这些条件等价。无需对该列的任何固定倍率假设统一的零绕数质量。

说明各常数的来处。[零绕数质量下界 (3)](../../ising-ii/winding.md#从一个原子到所有实角)给 $z_n\ge e^{-H(n;n,n)}$。特征函数是严格正的扭转配分比，故每个 Fourier 系数都不超过常数项，$\Pr(|W_n|\le A)\le(2\lfloor A\rfloor+1)z_n$。又由[单个角与热迹 (6)](../../ising-ii/winding.md#横向加倍的关键比较)，$H(n;n,n)\le-2\log\Phi_n(\pi/2)$。给定 $z_n$ 的正下界后，[全角上界和三次变边长](../../ising-ii/winding.md#从三个加倍步骤到热力学极限)给
$$
    n^3(p_n-p_{2n})\le C(z_n),\qquad
    \sup_{\theta}[-\log\Phi_n(\theta)]\le C(z_n) .
$$
这里 $C(z)$ 在 $z$ 的每个正下界以上有界。证明依次将三条边各加倍一次，尚未加倍方向上的全角上界由横向双盖的零绕数投影传递。此后直接用 (1)，不再对更大的二进格盒求和。反向用 $H(n;n,n)=n^3(p_n-p(\infty,n,n))\le\Pi_n$ 即可。

## 只要求一只柱

还有更直接的充分条件。对所有充分大的整数 $r$，
$$
       \Pi_{32r}\le C\mathcal T_r ,
$$
其中 $\mathcal T_r$ 是[标准柱曲率](../../lee/spectrum.md)。事实上取 $n=32r$。由[周期贴片比较 (7)](../../continuity/winding.md#全部指数矩与固定端曲率)，$\log E e^{W_n}\le C\mathcal T_r$。用[逐次支付三向加倍的代价 (4)–(5)](../charge/mean.md#逐次支付横向加倍的代价)即有 $n^3(p_n-p_{2n})\le C\mathcal T_r$。该步对任意整数立方盒只作三次变边长，再用 (1)。

在磁化率端点 $\beta_\chi$，本页没有证明这些单尺度输入在无界多处成立。
