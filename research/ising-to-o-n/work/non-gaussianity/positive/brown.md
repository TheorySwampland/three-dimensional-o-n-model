# 三、四分量的单远端没有零时间份额

**研究推导，待复核。** 三维最近邻零场铁磁单位球面，$N=3,4$。取[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$ 的平移不变态，先送热力学极限。假设 W。写
$$
      z=s^1+\mathrm i s^2,\qquad V(i,j)=\langle z_i\bar z_j\rangle,
       \qquad g_r=V(0,r e_1),\qquad
       b_r^2=\langle z_0^2\bar z_{r e_1}^2\rangle .
$$
内尺度 $r\to\infty$ 的磁核为 $G(x)=1/|x|_2$，且
$$
                  b_d\le C(r/d)^\rho b_r,\quad 1\le d\le r,
                        \qquad 1<\rho<3/2 .
$$
取 $R/r\to\infty$，在外层 $R$ 只要求同类估计对某一固定 $3/2<\rho'<3$ 成立。内外尺度间不限制 $R g_R/(r g_r)$ 及 $b_R g_r/(b_r g_R)$ 的下界。

## 结论

用[同点一访比](../saturation/dust/metric.md#结论)的记号，有
$$
                \boxed{\quad T_0(u_r,u_R)/c_r\to1 .\quad}           \tag{1}
$$
因而[单远端时间式 (1)](../arrival/hard.md#时间读数)取 $\ell=1$。具体地，给任意紧环带 $0<a\le|w|_\infty/R\le A$ 中的格点 $w$ 和任意内尺度光滑紧支非负窗 $f$，窗权为 $f(i/r)/(r^3\sqrt{g_r})$。在 $w\to f$ 的普通桥上读实际终点 $b$ 及实际占用 $L$，位置除以 $r$，时间除以 $r^3 b_r$。则
$$
     \frac{\sqrt{g_r}}{V(w,0)}\,d\mu_{wf}(b,L)
           \longrightarrow f(b)\,db\,\operatorname{Law}(\mathcal L^b).
$$
这里 $\mathcal L^b$ 为从 $b$ 出发的无限布朗占用，势核为 $G/\sqrt2$。收敛对外点一致，允许按相应权混合。特别对包住终点窗支撑于内部的任一开盒，整条路在其中的归一化实际时间有[任意前缀下的条件低尾 (5)](visible.md#取任意前缀的条件概率)，锥势有[无常数项的衰减 (3)](../arrival/hard.md#锥势的指数上界)。未由此断言支撑以外每次真实格步命中都在占用极限可见。

对任意固定有限 $N\ge3$，只要[一弱腿高矩的真空假设 (2)](../summable/weak.md#结论)成立，结论相同。

## 放大内盒

用[有序远壳](boost.md#指数条件)中的 $h,f,\psi,j_0$，每个固定 $k$ 取 $s=4^{k+j_0+1}r$，$v=v^{(k)}$。由[零余核](../plateau/selector.md#牛顿平台上的二荷余核消失)，$b_s/b_r\sim r/s$，且 $b_d/b_s\sim s/d$ 在 $r\le d\le s$ 一致。这里先固定 $s/r$ 取格距极限。故
$$
       b_d\le C'(s/d)^\rho b_s\qquad(1\le d\le s)
$$
用同一 $C'$ 对每个 $k$ 的充分晚的格距成立。$d\le r$ 时直接用原有向内界及 $s/r\le(s/r)^\rho$。普通磁轴值有同一指数的向内界，见[一弱腿高矩 (1)](../summable/weak.md)。

取光滑非负外厚壳窗 $w$，按 $V(w,0)=\sqrt{g_r}$ 规范。$W=\sqrt{g_s/g_r}\,w$ 是[辅助反端 (1)](../plateau/relay.md#两个尺度)所需的远腿，常数不依赖 $k$。事实上外宽纪录给 $X_R\lesssim R^3g_R$ 及固定环带内 $V(0,y)\asymp g_R$，而对每个固定 $k$ 都有 $s/R\to0$。令
$$
       a_i=v(i/r)/(r^3 b_r),\qquad Q=\sum_i a_i z_i^2,\qquad
                                \sigma^2=\langle |Q|^2\rangle .
$$
对 $F=h,f$，$F$ 的格点权与 $a_i$ 均支于 $Q_s$，分别至多为 $D_k/(s^3\sqrt{g_s})$ 与 $D_k/(s^3 b_s)$。$D_k$ 可依赖 $k$。由 $2\rho<3$ 及零余核，
$$
       \lim_r\sigma^2
          =\iint v(x)G(x-y)^2v(y)\,dx\,dy
          \le C/k .
$$
最后一步直接用[按壳求和](boost.md#取壳数极限时的指数)。

现在用[两轴削弱的指数界 (1)](../radiallaw/pressure.md#结论)得到
$\|Q\|_p\lesssim p\sigma$，因为实部和虚部均为旋转后的二倍非对角元。故对任意 $A>0$，一切充分大的固定 $k$ 均有
$$
                \limsup_r\langle e^{A\Re Q}\rangle<\infty .
$$
由[一弱腿小实剂量 (5)](../summable/weak.md#小实剂量和真实时间)，在 $A\sigma$ 小于与 $k,D_k$ 无关的常数时，
$$
        \limsup_r\langle z_W\bar z_F e^{A\Re Q}\rangle<\infty .
$$
$W$ 换回 $w$ 仅乘 $\sqrt{g_r/g_s}\sim\sqrt{s/r}$，随固定 $k$ 有界。反射第二色可交换两根腿的符号。故[有序远壳 (1)](boost.md#指数条件)成立，应用该页 (2) 即得 (1)。
