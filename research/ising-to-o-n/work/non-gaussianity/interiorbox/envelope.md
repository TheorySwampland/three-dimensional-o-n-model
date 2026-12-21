# 任意阶相对矩的全尺度平滑版

**研究推导，待复核。** 这里不用 W，也不排除纯接触子列。三维最近邻临界自由 XY，有限图 $0\le J\le\beta_\chi$。采用[相对矩](power.md)的 $F,h,\mu,D,w$ 及该页的局部二点下界 (1)，$D$ 边长为 $r$。固定 $3/2<\rho<3$，取全格
$$
    a_l=X_l/l^3,\qquad B(l)=\max_{1\le i\le l}(i/l)^\rho b_i,
                 \qquad m(l)=l^3 B(l).
$$
这里 $g_l$ 是点积轴值，$b_l^2$ 是荷二二点轴值。对任意固定 $p\ge1$ 有
$$
 \boxed{\begin{aligned}
        \sum_{t\in D}\int T_D^p\,d\mu_{wt}
                &\lesssim_p h(D)\,m(r)^p ,\\
        \int T_D^p\,d\mu_{wt}
                &\lesssim_p\frac{a_s}{r^3g_r}\,h(D)\,m(r)^p
                       &&(\operatorname{dist}(t,D)\ge s\ge4r).
 \end{aligned}}                                                       \tag{1}
$$
第二行 $p=1$ 时分母还能用 $X_r$。若 $r$ 二荷合格，即 $B(r)\lesssim b_r$，则 $r^3g_r\asymp X_r$，见[合格壳比较 (3)](../../embedding/association/residence-power.md#结论)。第一行保留了**实际**近端总质量。与[相对三次矩](../interior/moment.md)相比，这里使用立方胞，容许平滑指数达到三以下。

## 固定轴距代替壳平均

在[从任意弱腿开始交换](power.md#从-w-开始交换)中，$m$ 是大奇数，$x_i$ 属于同一个子胞 $B$，各自互距和到 $t$ 的距离至少 $l$，子胞边长约为 $L l$。取 $d$ 为不超过 $l/32$ 的最大正偶数，暂设 $l$ 充分大。令
$$
                 U=g_d,\qquad V=B(l).
$$
对各正标记选同胞中的 $y_i=x_i\pm d e_1$。取 $Q=\sum_{i\in I}(x_i-y_i)$，则 $C_J(Q)\gtrsim_m U^{|I|}$，因为各偶极下界为 $c U$，任意异号普通端间的二点至多为 $U$，按[双份乘积下界](../../infrared/charged.md#证明)归纳即可。这里不将 $U$ 换成 $a_l$。

从 $w$ 换到 $\xi=x_i$ 或 $y_i$ 后，第一表的估计分别为
$$
 C_J(P+w-x_i)\lesssim_m \tau U V^{m-1},
 \qquad C_J(P+w-y_i)\lesssim_m \tau U V^m ,
 \quad
 \tau=\begin{cases}1&t\in D,\\ a_s/U&\operatorname{dist}(t,D)\ge s.\end{cases}
                                                                    \tag{2}
$$
具体地，恢复全格，所有二荷给 $V$ 权，普通端给 $\sqrt U$ 权，若 $t$ 在远处则给它 $a_s/\sqrt U$ 权。按[有限桥 (3)](../../embedding/association/harmonic-bridge.md#多枚二荷的有限端费用)的二荷归纳，所有新辅助点也用**同一个**轴距 $d$。在第二表的 $x_i-y_i$ 偶极所对应的第一表输出中，若 $x_i$ 上仍有正二荷，原来的 $y_i$ 只带负腿。以后在 $x_i$ 附近新取的辅助点也只带负腿。每一中心周围只可能有与该中心原号相反的普通辅助端，因此不同中心间距至少 $l-2d$，异号普通腿间距以及普通腿到二荷的距离始终至少为 $d$。

对普通配对使用 $g_d=U$，含远端时至多 $C a_s$。只余一个二荷及两普通端时，若无远端，[逐腿反射 (1)](../../large-charge/pointmirror.md#反射和链)给 $C U b_{\lfloor d/8\rfloor}\lesssim U V$。有远端时，[近腿上界 (1)](../../embedding/association/residence-power.md#结论)给 $C a_s V$，因为近腿长度至少 $d$，远腿长度至少 $s$，$B$ 单调不增且 $B(d)\lesssim V$，$a$ 有[滑动红外](../../infrared/scale.md)比较。若最后两枚二荷都在第二份输出，所需特殊项为 $C(2x-2z-u+v)$，$u,v$ 是两个中心各自距离 $d$ 的辅助点，四点互距至少 $d$。直接由[逐腿反射 (2)](../../large-charge/pointmirror.md)得 $C U V^2$。所以[分离归纳](power.md#一个分离上界)中每个分母的 $U$ 均原样消去。这证明 (2)，没有比较 $g_d$ 与 $g_{d/2}$。

第二份输出中普通配对和单二荷的估计也用同样的 $U,V$，且不恢复含 $w$ 的腿。因此
$$
       C_J(P)\lesssim_m \tau V^{m-1}
                \left(V\sum_{i\in I}h_{x_i}
                    +\sum_{i,j\in I}H_{w y_j}(x_i)\right).
                                                                    \tag{3}
$$

## 另加一条较短的腿作平均

在 (3) 中，若 $j\ne i$，对 $x_j$ 求和时 $y_j$ 至多有两个原像，故可直接使用胞内一访总和。若 $j=i$，则不能还按独立点求和。固定 $x=x_i,\ y=y_i$。有
$$
        H_{wy}(x)
          \lesssim  l^{-3}\sum_{z\in B}H_{wz}(x)+Vh_x .             \tag{4}
$$
为证，取 $z\in B\cap(x+Q_{\lfloor d/4\rfloor})$，用
$$
        H_{wy}(x) F_{xz}\le H_{wz}(x) F_{xy}+ h_x H_{yz}(x).
$$
左边的二点求和至少 $c X_l$，因子胞内有一个完整的八分体，且 $X$ 在固定倍率下可比。右边 $F_{xy}\le U\lesssim X_l/l^3$。第二项先恢复至全格。当 $z\ne x$ 时，近腿上界给 $H_{yz}(x)\lesssim a_d B(|z-x|)$，对 $z=x$ 用 $G(x-y)$。由 $\rho<3$，
$$
              \sum_z H_{yz}(x)\lesssim a_d d^3 B(d)
                                    \lesssim X_l V .
$$
于是得到 (4)。由此对 $B$ 内所有分离标记求和，若 $Z$ 是[一访自洽计算](power.md#一访和高阶同时估计)中把 $m_a$ 换成 $m(a)$ 的常数，则 (3) 的和至多
$$
            C_{m,L}\tau Z h(B)\,|B|^{m-1}B(l)^m .
$$
有限小 $l$ 直接从 $w$ 配对，若另有远腿再将 $t$ 配掉即可。对近端 $\tau=1$，对远端 $\tau\le a_s/g_r$。在原分格递推中取 $m(3-\rho)>3$，以 $B(l)\le(r/l)^\rho B(r)$ 迭代，得到 (1) 第一行，以及第二行的大奇数阶估计。远端在底层直接用 $H_{wt}(x)\le h_x F_{xt}\lesssim a_s h_x$。

最后单独处理 (1) 的远端一次矩。对 $x\in D$ 在上一条三角式把 $y$ 改取 $t$，并对 $z\in D$ 求和。分母仍至少为 $c X_r$；由近腿估计
$\sum_z H_{tz}(x)\lesssim a_s r^3 B(r)$。所以对 $x$ 再求和并用 (1) 第一行，得到
$$
            \int T_D\,d\mu_{wt}
                       \lesssim \frac{a_s}{X_r} h(D)m(r).
$$
与大奇数阶插值即为 (1) 第二行。保留插值中的两个不同分母也可。特别，一份局部时间的命中界在任意尺度只需 $a_s/X_r$，不依赖轴值是否与平均同阶。
