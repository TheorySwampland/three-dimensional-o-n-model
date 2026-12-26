# 先比较整桥的一访，再扣除真实首段

**原格推导，待复核。** 采用[体窗和面窗](window.md)的 W、H、$Q,f,A_x,A$ 和 $B$。固定窗内起点 $x$，从 $x$ 到 $w$ 的普通复桥记为 $\Pi_{xw}$，质量 $A_x$。$T^>$ 计首次到达 $x+\partial Q_s$ 后的时间，不计该次停留。$T^<$ 只计此前。按起点可在每一档独立指定[单侧时间](cone.md)的 $I_j(x)$。$B_x(l)$ 为其中半径不小于 $l$ 的各档之并，形状须在读桥以前给定。

## 结论

存在固定 $c>0$，对 $1\le r,l\le s$、$0<u\le1$，
$$
 \boxed{\begin{aligned}
  \sum_x f_x\int T_{x+Q_r}^>\,d\Pi_{xw}
                &\le C(r/s)^c \Gamma_r A,\\
  \sum_x f_x\Pi_{xw}\{T_{B_x(l)}^<\le u\Gamma_s\}
                &\le C [u^c+(l/s)^c] A .
 \end{aligned}}                                                     \tag{1}
$$
$Q$ 可以是完整体窗或一张面窗。第一行的时间始终取在三维盒中。这里去掉了[晚到切口 (1)、(4)](../arm/weaktail.md#回到近端的实际时间)的对数费用，未保留原文中显式的 $\sqrt{b_s/b_r}$ 指数。第二行仍要求向端点附近取档。只取固定的远环时，误差 $(l/s)^c$ 不能送至零。

若不对起点平均，在[固定完整内点](prefix.md)的图中有
$$
 \boxed{\qquad
       \int T^>_{Q_r}\,d\Pi_{0w}
             \le C_\epsilon M_1(s)^\epsilon
                       (r/s)^c\Gamma_r A_0
                 \qquad(\epsilon>0).
       \qquad}                                                      \tag{2}
$$
同一 $c>0$ 适用于任意 $\epsilon$。首达前的固定点下尾见[固定点 (2)](prefix.md#结论)。

## 用全格的普通短腿作参照

以下对 $x$ 作 $f$ 平均，置 $D=1$。固定点版本令 $Q=\{0\}$、$f=\delta_0$、$A=A_0$，置 $D=M_1(s)^\epsilon$，所有常数可依赖 $\epsilon$。取
$$
     \eta=r/s,\qquad h=\lfloor s\eta^{1/2}\rfloor,\qquad
     t=\lfloor s\eta^{1/4}\rfloor,\qquad y_x=x+te_1 .
$$
只须考虑 $\eta$ 足够小，故 $r\ll h\ll t\ll s$。参考律 $P_x^*$ 取完整全格 $x\to y_x$ 的普通桥，除以总质量 $g_t$。用 $E^*$ 表其期望，所有位置以 $x$ 为原点，因此该期望不依赖 $x$。$P_x$ 为当前图的 $x\to w$ 归一普通桥。

对 $i=x+v$、$|v|_\infty\le r$，写 $d=1\vee |v|_\infty$，
$$
      H_{ab}(i)=C(2i-a-b).
$$
按[同号三角](../../large-charge/collisionlimit.md#两条格点比较)，
$$
  H_{xw}(i)G(i,y_x)
         \le A_i H_{x y_x}(i)+G(i,x) H_{y_x w}(i).
$$
两个普通内点之间，
$$
        G(i,y_x)\ge [1-C(r/t+g_s/g_t)]g_t
$$
由全格位置比较、六面截断及只留完整盒内路径得到，$G(i,x)\le C g_d$。第一项中的三点可用 Ginibre 补至全格。对同一 $v$，由[平移估计 (2)](window.md#结论)和[辅助腿 (3)](window.md#辅助腿的平均)，有某个固定 $\sigma>0$ 使
$$
 \begin{split}
       \sum_x f_x A_i &\le (1+C D\eta^\sigma) A ,\\
       \sum_x f_x H_{y_x w}(i)&\le C D b_t A .
 \end{split}                                                        \tag{3}
$$
第二式是对平移后的窗使用辅助腿证明，$y_x$ 离 $i$ 仍在 $t$ 的固定倍率；面窗发生垂直平移时使用该页末段。固定点时，第一式按[一阶格差](regular.md#单点和差分)，第二式按[保留到短距离 (3)](visit.md#保留到短距离)。其中 $A_i\lesssim_\epsilon M_1(s)^\epsilon A_0$，$d_s/d_t\lesssim1$。

将上述同号三角求和，使用 $H_{ab}(i)=2\int T_i\,d\Pi_{ab}$、$\sum_{v\in Q_r}g_d\lesssim r^3g_r$，得到
$$
  \frac1A\sum_x f_x\int T_{x+Q_r}\,d\Pi_{xw}
     \le E^* T_{Q_r}
          + C D \Gamma_r
                [\eta^\sigma + r/t +g_s/g_t + d_t/d_r] .           \tag{4}
$$
这里 $E^* T_{Q_r}\lesssim\Gamma_r$ 由[双弱端上矩 (1)](../wire/pair.md#结论)或全格一访。式中 $d_t,d_r$ 为二荷与一荷轴值之比。括号由正规变化小于某个 $\eta$ 正幂乘常数。

## 扣掉前缀

将时间 $Z=T_{x+Q_r}/\Gamma_r$ 截到首次到达 $x+\partial Q_h$ 以前，记为 $Z^-$。两种律下它都是前缀可测的。由[窗口前缀 (1)](window.md#结论)或[固定前缀 (1)](prefix.md#结论)，再由[全格换端 (2)](../amplitude/fresh.md#真实前缀)将普通单臂换成 $P_x^*$，有
$$
   A^{-1}\sum_x f_x A_x\|P_x|_{\rm 前缀}-P_x^*|_{\rm 前缀}\|_{\rm TV}
                      \le C D [(h/s)^\sigma+(h/t)^\sigma].
$$
两种律下 $Z^-$ 的二阶矩一致有界，由双弱端上矩。把 $Z^-$ 在常数 $L$ 截断，截去的一阶矩至多 $C/L$；令 $L$ 为上式中方括号的负二分之一次方，得到
$$
       A^{-1}\sum_x f_x A_x E_{P_x} Z^-
                      \ge E^* Z^- - C D\eta^{c_1}
$$
对某个 $c_1>0$。在全格桥上，[晚返一访 (2)](../amplitude/first.md#首达前的时间和回头的代价)求和给
$$
                  E^*(Z-Z^-)\le C \sqrt{b_h/b_r}.
$$
右边亦有 $\eta$ 的正幂。因为 $r<h$，首达点的停留不在 $Q_r$ 中。用 (4) 减去早段，得到 $T^>$ 所需两式，甚至可从首达半径 $h$ 后就开始计时。$\eta$ 有固定正下界时直接用双弱端上矩。

对于 (1) 第二行，按[固定点下尾的末段](prefix.md#首达前的固定指数)，用 $h=\lfloor s\max(u,l/s)^{1/6}\rfloor$ 读前缀。不同 $x$ 对应不同的事件，故先对各 $x$ 作全变差比较，再以 $f_x A_x$ 加权，恰由[窗口前缀 (1)](window.md#结论)支付。全格单臂用[指定方向的首达截断](../arm/cone.md#内半径和首达截断)。这证明了第二行，未用 (4)。

两式及固定点版本均可加支在完整邻域充分大固定倍数以外的非负时间剂量与非负纵场，时间仍取真实路的时间。按[远处删圈 (3)](../fractal/protect.md#先读一条普通桥)及[先抽场路 (4)](../wire/field.md#完整格块的保护)，保留整个所需邻域，逐图应用后放开保护。右侧使用相应真实总质量。
