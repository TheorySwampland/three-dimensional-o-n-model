# 第一矩与表面压强的对数积分

研究推导，待复核。采用[反向插值](reverse.md)的三维最近邻单位球面模型，$N\ge2$ 固定，$\beta$ 在正紧区间，$h\in(0,h_0]$。写
$$
     W(h)=\frac{\Sigma_\beta(h)}{\sqrt{P(h)}},\qquad
     V(h)=\frac{J(h)}{\sqrt{P(h)}},\qquad l(h)=\log(e/h)
$$
其中 $P$ 是实场增压，$J$ 为带齐次场横向核按一根格轴的一次矩乘 $h^2/2$，$\Sigma$ 是[互补单荷的表面压强](surface.md)。可取 $h_0\le1$。$W$ 有一致上界，由 $g(t)\lesssim t^2$ 及[对偶上界 (1)](upper.md#有限盒和体极限)。

## 方向和常数

有
$$
             \boxed{\qquad 4J(h)\le\Sigma_\beta(h).\qquad}           \tag{1}
$$
这是[实场比较 (4)](pencil.md#实场两侧)中
$4 f_0(x)^2\le\log(1+4x^2)$。确实在 $0\le y=x^2\le1$，
$$
       \frac{d}{dy}\left[\log(1+4y)-\frac{4y}{(1+y)^2}\right]
                  =\frac{4(7y^2+y^3)}{(1+4y)(1+y)^3}\ge0,
$$
$y>1$ 用 $f_0=1/2$。当 $\beta\notin\mathcal D_N$，由[复场指数尾](../disorder/stable.md)及[面积项的二次式](surface.md#结论)，$h\downarrow0$ 时 $\Sigma_\beta(h)/J(h)\to4$，所以常数不能提高。

当 $m=m_*(\beta)>0$，由[开迹终点公式 (1)](../thermal/endpoint.md#终点)有
$$
         J(h)/\sqrt h\to\tfrac12\sqrt{\rho m},\qquad
         \Sigma_\beta(h)/J(h)\to16\sqrt2 .
$$
确实将终点位移除以 $R=h^{-1/2}$，第一坐标的极限边缘密度为
$\sqrt{m/\rho}\exp(-\sqrt{m/\rho}|x|)/2$，二次矩有界允许取绝对一次矩。第二式再用[表面首项](shore.md#结论)。反向比较尚须处理的是 $\beta\in\mathcal D_N$ 且 $m=0$。

## 对数尺度的反向

对任意 $p>0,\ b\ge0,\ \epsilon>0$，
$$
 \boxed{\quad
    \int_0^{h_0} W(h)^p l(h)^b\,\frac{dh}h
       \ \lesssim_{p,b,\epsilon}\,
       1+\int_0^{h_0} V(h)^p l(h)^{4b+3+\epsilon}\,\frac{dh}h .
       \quad}                                                      \tag{2}
$$
特别是 $p=2,b=0$，左端为 $\Sigma^2/P$ 的对数积分，右侧只需 $J^2/P$ 多带 $3+\epsilon$ 次对数。另有不改幂权的版本。固定 $0<\delta<1$，若 $a\in(0,h_0]$，则
$$
 \boxed{\quad
    \int_0^a\frac{W(h)^{4p}}{\log^{3p}(C/W(h))}\,\frac{dh}h
         \lesssim_p \int_0^a V(h)^p\,\frac{dh}h ,
      \qquad
    W(h)\lesssim_\delta V(h)^{(1-\delta)/9}.
       \quad}                                                      \tag{3}
$$
$C$ 可取任一大于 $e\sup W$ 的常数。两条积分均不要求预设有限性。

证明由[余项式 (2)](reverse.md#带余项的反向估计)，对 $0<s\le1$ 及全部 $h$ 有
$$
               W(h)\le C_0\left[
                    s^{-3/2} V(sh)+\sqrt s\log(2/s)\right].          \tag{4}
$$
这里用 $P(sh)\le sP(h),\ E(h)\lesssim\sqrt{P(h)}$。在 (2) 中取 $s=l(h)^{-2(b+1+\epsilon/4)/p}$。余项的 $p$ 次幂乘 $l^b$ 对 $dh/h$ 可积。第一项改用 $u=sh$，$d\log u/d\log h\ge1$ 且 $l(u)\ge l(h)$，所需指数至多 $4b+3+3\epsilon/4$，即得 (2)。

对 (3)，将 $W(h)/C$ 按 $2^{-k-1}<W(h)/C\le2^{-k}$ 分组，$k\ge0$。取
$$
                  s_k=c\,2^{-2k}(1+k)^{-2}
$$
其中 $c$ 充分小，(4) 末项至多 $W(h)/2$。因此该组内 $V(s_k h)\ge c'2^{-4k}(1+k)^{-3}=z_k$。左端该组至多
$$
               C_p z_k^p\int_0^a\mathbf1_{\{V(u)\ge z_k\}}\frac{du}u.
$$
固定 $u$，$V(u)\ge z_k$ 的全部项对 $z_k^p$ 求和至多 $C_p V(u)^p$，故首式成立。逐点估计则用[反向插值 (3)](reverse.md#带余项的反向估计)。

这些结果没有给出同一 $h$ 上全温区一致的 $W(h)\lesssim l(h)^C V(h)$。允许把场改到 $h\,l(h)^{-B}$ 时，(4) 可以达到任意给定的负对数次余项，不能自动将此余项换成 $V$ 的倍数。
