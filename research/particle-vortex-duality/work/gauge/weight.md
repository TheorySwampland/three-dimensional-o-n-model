# 截面能量的两种谱读法

**研究推导，待复核。** 保持[双质量柱](droplet.md#柱内改权)的参数。$b_W/W^2\to B$，$u_W=(s-t)\mathbf1_{D_W}$，实磁源 $H$ 只在 $D_W$ 中。取与柱高无关的底面纯点表，在给定正距离 $d/2$ 制备点词 $v_W$，上端为其镜像。记
$$
      \mathcal H_W=H_{b_W,W}(H)-E_{0,W}(0),\qquad
      \nu_W(C)=
            (v_W,\mathbf1_C(\mathcal H_W/W^2)v_W).
$$
生成元及中心化同[实磁源板](plate.md#结论)。$\nu_W$ 允许未归一，其总质量不超过 $e^{O(W^2)}$。以
$$
            c(B,H)=\inf_D\{a_s(D)-H D+h_t|B-D|\}
$$
记[先放大再送长柱](droplet.md#校准与截面内磁通)的每体积费用。外部真空不随 $W$ 改变。

## 谱权的界

简记 $c=c(B,H)$，$R(\tau)=\mathcal C_\tau(B,H)-\tau c$，$R_\infty=\lim_{\tau\to\infty}R(\tau)$。$R$ 非负、凹且不减，允许 $R_\infty=+\infty$。有
$$
 \boxed{\begin{aligned}
     \limsup_W W^{-3}\log\nu_W((-\infty,c-\epsilon])
                                         &=-\infty\qquad(\epsilon>0),\\
     \lim_{\epsilon\downarrow0}\liminf_W
           W^{-3}\log\nu_W([c-\epsilon,c+\epsilon])
                                         &=-R_\infty,\\
     \lim_{\epsilon\downarrow0}\limsup_W
           W^{-3}\log\nu_W([c-\epsilon,c+\epsilon])
                                         &=-R_\infty .
 \end{aligned}}                                                     \tag{1}
$$
因此若[静态谱底](radius.md#未限制截面内的磁通)低于 $c$ 一个固定余量，则那一段谱权比每个固定 $e^{-aW^3}$ 都小，尽管对 $H=0$ 每张固定纯点端表均能见到全谱底。这里静态谱底也除以 $W^2$，并扣取同一个中性底。满足[直柱条件 (3)](droplet.md#校准与截面内磁通)时 $R\equiv0$，任一固定 $\epsilon$ 的闭区间都给极限零。

**证明。** 对每个 $\tau>0$，按[带热磁源的真实积分 (1)](droplet.md#柱内改权)，
$$
     \lim_W W^{-3}\log\int e^{-\tau W^3 x}\,d\nu_W(x)
                                     =-\mathcal C_\tau(B,H).
                                                                    \tag{2}
$$
确实已由[静态真空的面积项](reservoir.md#有限面积上的压力代价)抵消了体积中心。若仅在取整后的允许长度上用该式，可用 $\mathcal H_W/W^2$ 的[共同下界](plate.md#板范数的上界)对时间上下夹逼。右端在 $\tau>0$ 连续，由时间方向伸缩即得。伸缩 $\lambda$ 时法向场保持，切向场除以 $\lambda$，见[单质量的平板](../match/sheet.md#规范侧的有限形状)。因 $A(2v)\le4A(v)$，见[密度二阶差分 (5)](../convex/constant.md#导数与平台)，径向单调及凸性给 $\lambda\to1$ 时 $A$ 的相对改变一致趋零。柱内线性项乘 $\lambda$，在近最优场上各项一致有界，由二次下界即可。取极小值仍连续。(2) 给出 $\mathcal C_\tau$ 的凹性，结合[长柱斜率](droplet.md#校准与截面内磁通)，得 $R$ 的全部所述性质。

对各个固定 $\tau$ 用指数 Markov，(1) 首行上极限至多 $-\tau\epsilon$，送 $\tau\to\infty$ 即得。闭区间的同一上界为 $-R(\tau)+\tau\epsilon$，先送 $\epsilon\downarrow0$，再送 $\tau\to\infty$。反向先给 $\epsilon>0$，取 $\tau$ 充分大使 $\mathcal C_\tau/\tau<c+\epsilon/2$。高于 $c+\epsilon$ 的谱按总质量界对 (2) 贡献指数小的比例。低于 $c-\eta$ 的谱对任意 $0<\eta<\epsilon$ 由第一行和共同下界也可忽略。中间谱对数质量按 $W^3$ 除后的下极限因而至少为 $-R(\tau)-\tau\eta$。取 $\eta\downarrow0$ 得 $-R(\tau)\ge-R_\infty$，故证。

## 零平台的单个端面

以下令 $h_t=0$，于是 $c=-g_s(H)$。记 $K=\partial g_s(H)\subset\mathbb R$，$\delta=\operatorname{dist}(B,K)$。令 $Q_+=(0,\infty)\times D_1$，定义非负局部费用
$$
  L(x,v)=
    \begin{cases}
      A(s,v)-H v_0+g_s(H), & x\in Q_+,\\
      A(t,v), & x\notin Q_+ .
    \end{cases}
$$
在 $Q_+$ 的零点集是 $K e_0$。由有限块上的凸弱下半连续性，
$$
   \boxed{\quad
      R_\infty=2\inf\left\{\int_{\mathbb R^3}L(x,v(x))\,dx:
          v\in L^2_{\rm loc},\
          \operatorname{div}v=B\delta_0\otimes\mathbf1_{D_1}d^2y
                         \right\}.
          \quad}                                                   \tag{3}
$$
具体地，在开半空间 $x_0<\tau/2$ 上做同一极小化，截口不规定通量。下确界正好为 $R(\tau)/2$。双端场可裁成两份，反向可将任一左半场按时间分量偶、空间分量奇反射到右半，散度无缝。用反射前后两测试的差在镜面为零即可在弱式中验证。若半场费用有限，则它在此半空间平方可积，因为 $Q_+$ 的所用部分体积有限。送 $\tau\to\infty$，单端上界由截断得到。若半场下确界一致有界，在每一固定球上近最优场的平方积分一致有界，抽局部弱子列并穷尽球，得到反向及有限时的取到。

## 漏向柱外的代价

若 $\delta=0$，直柱已给 $R_\infty=0$。若 $\delta>0$，则
$$
  \boxed{\qquad R(\tau)\asymp
                    1+\int_1^\tau r^2 a_t(r^{-2})\,dr
                  \qquad(\tau\ge 8).\qquad}                         \tag{4}
$$
两边常数可依赖固定参数。因此 $R_\infty>0$，其有限当且仅当
$\int_0^1 a_t(z)z^{-5/2}\,dz<\infty$。例如 $w_{t+}>0$ 时一定有限，由[稀释率](../current/dilution.md#结论)。若在某个质量上有 $a_t(z)\sim \kappa_0 z^{3/2}$，$\kappa_0>0$，则
$$
             R(\tau)\sim
                \frac{2\kappa_0\delta^{3/2}}{\sqrt{4\pi}}\log\tau .
                                                                    \tag{5}
$$
这把[同心球远壳](../current/concentric.md#远壳的两种读数)的系数读成平板配对的谱端费用。此处没有假定某个临界点已满足该幂律。

**下界。** 在左半场上，取以底面中心为球心、$2<r<\tau/2$ 的球。由散度，几乎处处的球面总通量为 $B$。它在柱中的小帽正投影至 $D_1$。记小帽通量为 $z$，费用为 $l$。对任意固定 $\eta>0$，存在 $l_0>0$，使得
$$
             l<l_0\quad\Longrightarrow\quad
                          \operatorname{dist}(z,K)<\eta
$$
对以上全部半径成立。确实帽面积一致有界，$L$ 到零点集距离至少 $\eta'$ 时严格正，大场时至少二次增长，故 $l\downarrow0$ 使 $\int_{\rm 帽}\operatorname{dist}(v,K e_0)$ 一致趋零。投影的法向 Jacobian 恰为 $n_0$，$\int_{\rm 帽} n_0=1$，所以用 $K e_0$ 内的最近场算出的通量属于 $K$。帽外面积 $S=4\pi r^2-O(1)$，用 Jensen，整个球面费用至少为
$$
                    \min\{l_0,\ S a_t((\delta-\eta)/S)\}
                                      \qquad(0<\eta<\delta).
$$
第二项随 $r\to\infty$ 趋零，因为 $h_t=0$。由单调、凸性和 $a_t(2z)\le4a_t(z)$，它与 $r^2a_t(r^{-2})$ 可比，且该函数不增。沿半径积分、再乘二，即得 (4) 的下界。有指定幂律时先用第二项的精确渐近，再送 $\eta\downarrow0$，得 (5) 的下界。

**上界。** 用 $C\in K$ 使 $|B-C|=\delta$。先在柱内放 $C e_0$，只须另运送 $B-C$。从底面朝负时间方向沿直线展开，在 $x_0=-u$，$0<u<\tau$ 时横截面为
$$
                     u z_*+(1+u)D_1,\qquad z_*=(3,0).
$$
随后保持终端横截面，向正时间走至 $x_0=2\tau$，再按第一段的镜像向后收至顶面。三段都在柱外。从 $y\in D_1$ 出发，沿这些折线推动 $(B-C)d^2y$，即在各段按切向量积分。各处的密度模受 $C_\delta(1+u)^{-2}$ 控制，中段取 $u=\tau$。交叠处以凸性及二倍界处理。故总费用至多为常数乘
$$
                  \int_1^{1+\tau}r^2a_t(r^{-2})\,dr
                      +\tau^3 a_t(\tau^{-2}),
$$
第二项由前项控制。

**对数常数。** 在指定幂律下改用径向试场。取一个固定散度场 $w$，在半径二以外恰等于 $x/(4\pi|x|^3)$，在内部有界，散度为 $\delta_0\otimes\mathbf1_{D_1}d^2y$。构造时先把上述远场在半径一到二光滑切断，再在包含 $D_1$ 的小盒内用随时间跳跃、随后截断的 $e_0\mathbf1_{D_1}$ 放入底面散度。余下有界的零均值散度修正可在一个固定大盒用依次减行均值并原函数积分解出，边上法向量为零。这样只须将远场起始半径二换成某固定半径。用
$$
              C e_0\mathbf1_Q+
                     (B-C)[w(x)-w(x-\tau e_0)] .
$$
柱内的额外费用一致有界，因为在固定有界集上费用 Lipschitz，沿柱两份衰减 $(1+r)^{-2}$ 可积。柱外在两端半径 $r\le\eta\tau$ 的邻域，各自主项为 $\delta/(4\pi r^2)$，另一端的相对误差在远场至多 $C\eta^2$，故每端的对数上系数至多
$\kappa_0\delta^{3/2}(1+C\eta^2)^{3/2}/\sqrt{4\pi}$。余下距底面中心 $O(\tau)$ 的部分有界于 $C_\eta\tau^3a_t(C_\eta/\tau^2)=O_\eta(1)$。最远区域中两场差为 $O(\tau/r^3)$，其 $3/2$ 次幂在 $r>3\tau$ 的积分也一致有界。送 $\eta\downarrow0$ 即得 (5)。

## 接近谱端的窗

仍在 (5) 的假设下，记 $L_\delta=2\kappa_0\delta^{3/2}/\sqrt{4\pi}$。则
$$
     \lim_{\epsilon\downarrow0}\limsup_W
        \frac{\log\nu_W([c-\epsilon,c+\epsilon])}
             {W^3\log(1/\epsilon)}
    =\lim_{\epsilon\downarrow0}\liminf_W
        \frac{\log\nu_W([c-\epsilon,c+\epsilon])}
             {W^3\log(1/\epsilon)}
    =-L_\delta .
$$
用 (1) 证明中的有限参数上界 $-R(\tau)+\tau\epsilon$，取 $\tau=1/\epsilon$。下界用 $-R(\tau)$，取 $\tau=\epsilon^{-1}\log^2(1/\epsilon)$ 即可，因为 $R(\tau)<\tau\epsilon/2$。这里每个测试仍先送 $W$，未将 $\epsilon$ 随 $W$ 任意变化。
