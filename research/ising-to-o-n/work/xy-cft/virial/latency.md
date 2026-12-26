# 时间标记后的全半径迟返与单侧首达

**研究推导，待复核。** 在[内点迟返](../axis/inner.md)中增加 $Y_R=R^{o(1)}$ 的假设，仍取三维临界自由 XY 与其正下密度的 $R=2^j,\ j\in\mathcal D$。令 $f$ 为概率窗，支在距给定 $x$ 为 $[cR,CR]$ 的壳上，点权至多 $C R^{-3}$。$\mu_{ff}$ 是未归一复普通桥。记 $M_R=a_R b_R,\ \Gamma_R=R^3 b_R$，按
$$
         \mathcal P_x(F)=M_R^{-1}\int\!\!\int_{\{x_v=x\}}
                                      F(\gamma,v)\,dv\,d\mu_{ff}
$$
取积分。这是有界正测度。可取切口任一方向，从标记 $v$ 后首次距 $x$ 至少 $hR$ 时起的时间记为 $T^+$，此前时间为 $S_h$。设 $1/R\le h\le c_1$，$c_1$ 固定充分小。则存在固定 $D,\epsilon>0$ 使
$$
 \boxed{\quad
     \mathcal P_x[T^+(x+Q_s)]\lesssim
                R^{o(1)}h^{-D}s^{3/2}(s/R)^\epsilon
                          \qquad(1\le s\le hR/20).
        \quad}                                                      \tag{1}
$$
此外，对每个充分小的固定 $\delta>0$，可选 $\sigma>0$，使 $h\ge R^{-\sigma}$ 时
$$
           \boxed{\quad
          \mathcal P_x\{S_h<R^{-\delta}\Gamma_R\}\lesssim R^{-\nu}
                                     \quad}                         \tag{2}
$$
其中 $\nu>0$ 可依赖 $\delta$。

## 小半径直接换终点

令 $\tau$ 如[普通二点的双边比较 (2)](../axis/marked.md#纪录上普通二点的双边比较)，故 $a_R\lesssim R^{-1-\tau}$。取 $\beta=1/3+\tau/4$。先处理 $s\le R^\beta$。固定普通桥 $a\to b$ 的两端，向 $b$ 读到所述首达，记停点 $u$，余图二点 $G^*$，含端点振幅。对 $y\in x+Q_s$，按[实际时间一次切口](../drift/triangle.md#两处时间切口)及同号次乘，
$$
        \int T_y\,d\mu^*_{ub}
         =\tfrac12 C^*(2y-u-b)
           \le C G^*(u,y)G^*(b,y)
           \lesssim a_R G^*(u,y).
$$
积回前缀并将标记时间求和，得到
$$
    \int\!\!\int_{\{x_v=x\}} T_y^+\,dv\,d\mu_{ab}
      \lesssim a_R\int T^{\rm late}_x\,d\mu_{ya}
      \lesssim a_R^2\sqrt{B_{r(x,y)}B_{hR}} .                       \tag{3}
$$
确实同一标记在 $a\to y$ 路上向后到过距 $x$ 至少 $hR$ 处，故反读自 $y$ 出发已到过距 $y$ 至少 $hR/2$ 处。标记规则不读给定终点，换端后可由同一时刻恢复。
最后一步是[单臂迟返的逐点界](../drift/departure.md#首次离开前的单臂时间下尾)。$y=x$ 时同一镜像证明取空的近臂前缀，其返回项上界为一，对应 $B_1$，见[近臂镜像 (6)](../axis/palm.md#一条臂的迟返)。

因 $B_l\lesssim R^{o(1)}l^{-3/2}$ 对 $1\le l\le CR$ 一致，$b_R\gtrsim R^{-3/2}$，(3) 在 $y$ 上求和后给
$$
     \frac{\mathcal P_x[T^+(x+Q_s)]}{s^{3/2}}
       \lesssim R^{o(1)} h^{-3/4}
                  R^{1/2-\tau}(s/R)^{3/4}
       \le R^{o(1)}h^{-3/4}R^{-13\tau/16}.
$$
这给小半径的 (1)。

## 中间半径

取 $L>3/2$，充分接近 $3/2$，使
$$
               L(1/2-\tau)<3/4,\qquad L(1-\beta)<1 .
$$
对 $R^\beta\le s\le hR/20$，套用[内点迟返 (1) 的证明](../axis/inner.md)。说明放宽原门槛 $s\ge\sqrt R$ 以及 $h$ 可变的地方。

* 以较小的 $c_1$ 保持所有停止位置在原文固定的体窗邻域内。[真实标记及停后小集 (3)–(4)](../axis/inner.md#以真实标记积分代替定长时钟)只用 $1\le s\le R$ 和任意停点在这个邻域内。若停点距离比 $d$ 使 $d^2R$ 有界，其最窄层的估计直接适用，常数是 $d^{-C}$，不要求 $s\ge\sqrt R$。
* 在[近区](../axis/inner.md#距已读位置较近)所用的格距 $\lfloor R(s/R)^L\rfloor$ 至少为 $c R^{1-L(1-\beta)}$，故仍趋于无穷。原有分层中 $L>3/2$ 保证近区几何和有严格余量。其余对 $h$ 只用停止规则。
* 在[远处换端](../axis/inner.md#远处只用更短半径)中，未动小盒半径 $t$ 仍可按原文从上述格距之下的普通增长纪录选取，求和只用 $t$ 不超过该格距。若 $t$ 有界，按该文用固定距离换位。当 $h$ 改变时，反读的迟返界中按 (3) 将 $b_R$ 改为 $C B_{hR}$，由 $B_{hR}\lesssim h^{-\rho} b_R$ 至多多付 $C h^{-\rho/2}$。不改 $L(1/2-\tau)<3/4$ 留下的余量。

故原文右侧只多付 $C h^{-D}$，$W_s$ 及 $W_s/w_R$ 由 $Y_R$ 次幂和 $w_R\gtrsim1$ 均为 $R^{o(1)}$。这给中间半径的 (1)。

## 从单侧累计时间到首达时间

任取 $s$ 为 $\mathcal E$ 半径，$s\le c_1 R$，$\Gamma_s=s^3 b_s$。以 $T^\to$ 表自标记开始一直到终点的时间表。由[两枚纪录的分数阶占据 (1)](portion.md)，
$$
    \mathcal P_x\{T^\to(x+Q_s)\le t\Gamma_s\}
                           \lesssim t^\kappa\qquad(0<t\le1).       \tag{4}
$$
确实将 $x$ 和两端窗同时平移 $v\in Q_{\lfloor s/8\rfloor}$。放大两个端窗为 $f'_i=\max_v f_{i-v}$，仍有总质量 $O(1)$、支持与 $x$ 相距 $\asymp R$。保留的固定格胞 $D=x+Q_{\lfloor s/8\rfloor}$ 在所有平移后的 $x+v+Q_s$ 内。按平移平均，标记从单点求和改为在 $D$ 上求和后除 $|D|$。每路上这样的标记时间长度至多 $\min(T_D,t\Gamma_s)$，代入引式即可。

取 $\delta$ 足够小。由 $\mathcal D$ 末端的过去密度，存在固定 $a>0$ 使可取 $\mathcal E$ 半径
$$
                R^{1-\delta/4}\le s\le R^{1-a\delta}.
$$
因此 $\Gamma_s\gtrsim s^{3/2}\ge R^{3/2-3\delta/8}$，而 $\Gamma_R=R^{3/2+o(1)}$。取 $\epsilon$ 为 (1) 的指数，可先减至不超过 $1/2$。令 $t=R^{-a\delta\epsilon/4}$，再取 $\sigma$ 足够小使 $\sigma<a\delta/2$ 及 $D\sigma<a\delta\epsilon/4$。

此时 $s\le hR/20$ 且 $R^{-\delta}\Gamma_R\le t\Gamma_s/2$。若 $S_h<R^{-\delta}\Gamma_R$，或者 (4) 中的事件发生，或者 $T^+(x+Q_s)>t\Gamma_s/2$。用 (4) 及 (1) 给出后者的 Markov 上界，合计为
$$
               O(t^\kappa)+R^{-a\delta\epsilon/2+o(1)} .
$$
证明 (2)。所有结论适用于两个方向，亦可在同一时间标记上同时施加。
