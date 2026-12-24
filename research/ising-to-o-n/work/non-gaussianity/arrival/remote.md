# 同号远腿在逐腿上界中的真实单位

**研究推导，待复核。** 三维最近邻、固定有限 $N\ge3$、[周期磁化率端点](../../continuity/endpoint.md#定理) $\beta_*$，取[两尺度记号](hard.md)，只要求 $r$ 为可积二荷纪录、$s/r\to\infty$ 且 $s$ 为宽二荷纪录。这里不需 W 或牛顿核。设 $A^{-1}s\le|w|_\infty\le As$，$A$ 固定。可用外端分离普通二点下界时 $W_w=V(0,w)/\sqrt{g_r}\asymp g_s/\sqrt{g_r}$。未用这个下界时本页一律把 $W_w$ 写作 $g_s/\sqrt{g_r}$。平面 $z=(X+\mathrm iY)/\sqrt2$，实色带 $\sqrt2$。$C(P)$ 是未定标的 $z,\bar z$ 标签表矩。

## 任意固定数目的同号远腿

取固定数目内窗腿 $z_f,\bar z_f$，窗非负、由 $C/(r^3\sqrt{g_r})$ 控制，及 $n$ 枚二荷 $z_{x_i}^2$ 或 $\bar z_{x_i}^2$，所有内位置在半径 $Cr$ 的盒中。再取任意固定数目同号腿 $\bar z_{w_a}$，允许同点。令 $d_i$ 为每个二荷中心到最近其它二荷中心的距离，截在 $[1,r]$。对内端纪录的 $1<\rho<3/2$，
$$
   \boxed{\quad C(P)\lesssim
            \prod_a W_{w_a}\ \prod_i b_r(r/d_i)^\rho .\quad}         \tag{1}
$$
特别对二荷位置各乘 $r^{-3}$ 求和，常数一致。限制任一对定标位置间距小于 $\epsilon$ 的部分，去掉共同的 $\prod_a W_{w_a} b_r^n$ 后，积分上极限随 $\epsilon\downarrow0$ 趋零。

选 $3/2<\rho'<3$ 同时宽于两端所用指数，以此定义 $B(d)=\max_{l\le d}(l/d)^{\rho'}b_l$。则 $B(d)\lesssim b_r (r/d)^\rho$ 于 $d\le r$。在[把窗当作单腿](../offdiagonal/window.md#把窗当作单腿)的递推中，给每根远腿 $w$ 赋普通孤腿权 $W_w$。只需增加以下普通配对和三点。$x,y$ 都在内端的固定倍数盒内，$a\le r$ 是 $x$ 处辅助距离。采用 $H_{uv}(x)=C(2x-u-v)$。有
$$
 \begin{aligned}
       V(x,w)&\lesssim W_w\sqrt{g_r},&
                    V(f,w)&\lesssim W_w,\\
       H_{wy}(x)&\lesssim W_w\sqrt{g_r}\,B(a)
                                 &&(|y-x|_\infty\ge a),\\
       H_{wf}(x)&\lesssim W_w b_r,&
       H_{ww'}(x)&\lesssim W_w W_{w'} b_r .
 \end{aligned}                                                       \tag{2}
$$
普通配对用[外纪录处的固定倍率](../twoplane/envelope.md#二荷纪录处的普通轴值)。第二行用[固定远端三点 (3)](../twoplane/regular.md#结论)在 $s$ 处的 $g_s B(|y-x|_\infty)$ 界，以及 $B$ 随半径不增。窗腿先用同一界再求和，$|y-x|\le r$ 用内端的 $\rho$ 可积，较远处用 $B(r)$，同点按普通配对。最后一项由[相近两腿的估计](../twoplane/average.md#从近端换到一座可平均的盒)至多 $C g_s b_s$，再用[单向比例 (1)](../twoplane/regular.md#结论)的 $b_s/g_s\lesssim b_r/g_r$。若 $|w'-x|_\infty>s$ 也可直接在 $x$ 处以一个内窗 $f$ 作[中间腿](../traceaxis/active.md#换端时的两项)，取 $V(x,f)\gtrsim\sqrt{g_r}$，用前面已证的 $H_{wf},H_{w'f}$ 即得。

具体核对[逐腿递推](../../large-charge/tensorhardy.md#从标签交换到逐腿权)时，各个标记处的三点初步估计给有辅助腿的二荷付 $B(a)$。第二行中的 $\sqrt{g_r}$ 不超过 $y$ 的普通权乘常数，包括它是本处的辅助点时。窗和第二根远腿的两项用 $b_r\le B(a)$，有界小距离的二荷则拆作两根普通腿。普通配对时不会有两根远腿互配，因为它们始终同号。交换中若整个表作了共轭，所有远腿仍同号，且交换用的辅助表没有新远腿。若移走一根普通远腿，另一表照付其孤腿权。其余初步估计、各辅助偶极分母以及丢掉辅助腿时的改进完全不变。故[首次倍增](../twoplane/envelope.md#分离多点)给每枚二荷付 $C B(d_i)$，得 (1)。积分与去对角由[最近距离乘积的求和](integral.md#在一枚固定位置下求和)给出。

## 标记及末图的矩

对两远腿定义
$$
        d\nu=\frac{d\mu_{ww'}}{W_w W_{w'}},\qquad
        q=\mathbf1-T^\gamma,\qquad
        D(v)=\frac1{2m_r}\sum_i v(i/r)(X_i^2-Y_i^2).
$$
$\nu$ 的总质量可能无界。$L(v)$ 为定标实际时间，$v$ 是内区光滑非负紧支窗，在 $q$ 上读 $D^q$ 时两轴都含剩余半径。任意固定 $j\ge1$ 有
$$
 \boxed{\quad
     \int L(v)^j\,d\nu\lesssim_j1,\qquad
     \int L(v)\langle D^q(u)^{2j}\rangle_q\,d\nu\lesssim_{j,u}1 .
     \quad}                                                         \tag{3}
$$
第二式可取任意内区的光滑实窗 $u$。同样可把 $D^q$ 换成任意方向的无迹实对称张量，或一枚定标实磁窗。这里对固定图先取正配对等式，再作热力学上极限。

确实定义
$$
              \Sigma=\frac{X_w X_{w'}-Y_w Y_{w'}}{W_w W_{w'}} .
$$
对奇数 $n$ 有
$$
  \langle\Sigma D(v)^n\rangle
        =2\sum_{\substack{1\le a\le n\\a\ {\rm 奇}}}
                    \binom na\int L(v)^a
                       \langle D^q(v)^{n-a}\rangle_q\,d\nu .         \tag{4}
$$
这只是[实色切口](../tensor/cut.md#原格点恒等式)在两个特征轴上相减，只有标记实际在外桥上且总数奇时留下。所有项非负。左边因 $X_w X_{w'}-Y_wY_{w'}=z_w z_{w'}+\bar z_w\bar z_{w'}$，直接由 (1) 有界。可用共同正大窗控制 $v,|u|$，平方差偶矩逐窗不减，因在每份无场余图上用平面荷展开。取 $a=1,n$，以及一阶和高奇阶插值，即得 (3)，旋转与线性分解给一般无迹张量。

若需要 $L$ 和一个末图实磁窗 $Z_f$ 的偶次幂，可在 (4) 用 $n=1$ 并乘与 $X,Y$ 正交的 $Z_f^{2j}$，此时它们都在余图。取非负包络控制有号窗。上界可用 (1)，因为每个指定配对的颜色权绝对值可由把 $Z_f$ 换成 $X_f$ 后的正展开控制。在这后一展开中，改用 $\bar z_w\bar z_{w'}$ 及 $z_w z_{w'}$ 的和，与这两枚同号端点相接的两条磁路或经过奇数枚标记的外桥均有正系数，允许的接法包含所需直接外桥。最后旋转即可。
