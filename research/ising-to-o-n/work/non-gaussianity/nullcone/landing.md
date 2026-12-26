# 从真前缀到未动侧的首次泊松观测

**研究推导，待复核。** 采用[首达后的预解式](entrance.md#全部占用矩)的三维偶周期端点、W、宽二荷纪录和实际停止前缀。旧前缀留在闭负侧，未预读终点。$M_J(h)=\int J\,d\mu_{w,h}$，$p_h=G*h$。以下先固定所有宏观窗和剂量，先热力学再格距。对停法和前缀筛选 $0\le J\le1$ 一致。

## 势序

设 $g$ 非负光滑、紧支于未动开正侧，$h$ 是任意侧的非负光滑紧支窗。若 $p_h\ge c p_g$ 于 $\operatorname{supp}g$，$c>0$，则
$$
       \boxed{\qquad M_J(h)\ge c M_J(g)-o(1).\qquad}                 \tag{1}
$$
给 $c$ 换成任一 $0<c'<c$，取
$$
        v=\frac{c'g}{\alpha(p_h-c'p_g)}
$$
在 $g$ 的支撑附近，外面置零。零窗情形直接成立。因 $(I+\alpha Gv)(p_h-c'p_g)=p_h$，有 $G_v h=p_h-c'p_g$，故 $B_vh=h-c'g$。用[正占用式 (2)](entrance.md#全部占用矩)即得。最后送 $c'\uparrow c$，因为 $M_J(g)$ 有统一上界。

取 $c=(\sup_{\operatorname{supp}g}p_g/p_h)^{-1}$，在[两个窗之间的比较](../replica/faceprobe.md#两个窗之间的比较)中把系数二去掉。$h=g$ 时此常数最优。用该文的停点 $u$、余表 $q$ 及裸前缀测度 $d\nu$ 表示，等价地有
$$
               \int (cV_q(u,g)-V_q(u,h))_+\,d\nu\to0 .
$$

## 观测处的后段

取闭包包含在未动开侧的有界开球 $D$，非负光滑窗 $v$ 在 $D$ 内严格正，外部为零。独立地在实际路径上以定标时间速率 $\lambda v(I_s)$ 取泊松点。以 $E_\lambda$ 表至少观察到一次，$Z_\lambda$ 为首次观察的位置，$L_+$ 为该时刻以后的占用。以下积分均包括该额外随机性。取任意非负非零紧支光滑基准终窗 $g$。对任意光滑紧支终窗 $h$、$\overline D$ 上连续实函数 $f$、非负光滑紧支未动侧时间势 $u$，
$$
 \begin{aligned}
    &\int J\mathbf1_{E_\lambda} f(Z_\lambda)e^{-L_+(u)}
                                                     d\mu_{w,h}\\
    &\qquad=
        \int J\mathbf1_{E_\lambda} f(Z_\lambda)
                   \frac{G_u h(Z_\lambda)}{p_g(Z_\lambda)}
                                                     d\mu_{w,g}
             +o(1).                                                \tag{2}
 \end{aligned}
$$
确实首次观察的时刻权为
$\lambda v(I_s)e^{-\lambda L_{<s}(v)}\,ds$。
在[分段公式 (5)](entrance.md#按颜色分段)中只切一次，前后用 $\lambda v,u$。两边同为
$$
            \alpha\lambda M_J(B_{\lambda v}(vf G_u h))+o(1) .
$$
右边计算时用零后势和改过的观察窗。$p_g$ 在闭球有正底，连续位置窗用一致逼近即可。这里允许完整旧前缀的任意筛选，观察位置用固定连续测试。

再设 $h$ 光滑紧支于 $D$，$u$ 非负光滑紧支于 $D$。则
$$
 \boxed{\quad
   \lim_{\lambda\to\infty}\limsup_R\sup_J
    \left|\int J e^{-L(u)}\,d\mu_{w,h}
       -\int J\mathbf1_{E_\lambda}
                  \frac{G_u h(Z_\lambda)}{p_g(Z_\lambda)}
                                           \,d\mu_{w,g}\right|=0 .
      \quad}                                                       \tag{3}
$$
内层上极限为 $O_{u,h}(1/\lambda)$。先取 $h\ge0$ 非零。$v\ge c h/p_h$，所以没有观测到的质量由[指数律 (4)](entrance.md#指数律)上控，格距极限后至多 $\langle w,Gh\rangle/(1+c\alpha\lambda)$。又 $u\le C v$，用均值一的独立指数阈值生成首次观测，此前的 $L(u)$ 在成功时至多为该阈值乘 $C/\lambda$。在 (2) 中取 $f=1$ 即得 (3)。有号终窗分解处理。

## 称量首次进入球时的位置

取任意一列旧前缀筛选，沿子列使 $M_J$ 在终点空间弱收敛到 $m(x)\,dx$。存在唯一一份下述正测度 $\eta_J$，支在 $\overline D$，使
$$
   \begin{aligned}
       0\le \eta_J&\le \eta_*,\\
       m|_D&=(G*\eta_J)|_D\quad\text{几乎处处},\\
       \lim_R\int J e^{-L(u)}\,d\mu_{w,h}
                           &=\int G_u h(z)\,d\eta_J(z)
               \qquad (\operatorname{supp}u,\operatorname{supp}h\subset D).
   \end{aligned}                                                     \tag{4}
$$
这里 $\eta_*$ 为从 $w(x)\,dx$ 起步的[参考过程](../polar/jordan.md#参考段及相互奇异)在死亡前首次进入开球的位置分布，保留未归一质量。取首次入开球的时刻下确界处的右连续位置，允许在边界。$\eta_J$ 是按筛选取极限的测度，未将它等同于实际入步的位置分布。

为证，以 $\mu_{w,g}$ 下
$J\mathbf1_{E_\lambda}/p_g(Z_\lambda)$
加权首次观测的位置分布。对固定 $\lambda$ 可取弱极限，沿 $\lambda\to\infty$ 再取聚点。上界用**完全去掉停法和筛选**的普通桥。该桥的首次观测由[无筛选的两段式 (2)](../saturation/zero.md#宽纪录)给出参考值。按参考桥的定义，取到观测以后把终止时间和终窗 $g$ 积掉，强 Markov 性恰给 $p_g(Z_\lambda)$。剩余为从 $w(x)\,dx$ 起步的参考过程的首次观测。用同一个指数阈值，$\lambda\uparrow\infty$ 时观测时间单调降至入球时刻，因一旦在开球内，右连续性使 $v$ 在随后一小段有正底。故位置由右连续性收敛，得到 $\eta_*$ 上界。由 (3) 及 $u=0$ 情形得到其余结论。

为证明唯一性，强 Markov 性和非负参考时钟给 $G*\eta_*\le p_w$ 在全空间几乎处处成立，因首次进入以后的势积分不超过全程。左边下半连续，右边连续，所以逐点成立。于是任意两份候选之差 $\xi$ 满足
$$
                 \iint G(x-y)\,d|\xi|(x)d|\xi|(y)<\infty .
$$
该测度可在 $G$ 的能量范数中用球内光滑紧支密度逼近。确实平移球心至零，先按因子 $t\uparrow1$ 从内缩放，Fourier 侧作用为 $\widehat\xi(p)\mapsto\widehat\xi(tp)$。在 $L^2(\widehat G(p)\,dp)$ 中算子范数至多 $t^{-3/2}$，由 $\widehat G$ 径向递减，再用稠密紧支连续函数得强收敛。内缩以后再作小支撑卷积即可。能量的 Fourier 表示逐个 Yukawa 核用热核积分及 Fourier 反演，最后用绝对能量有限求和。因 $G*\xi$ 在球内为零，$\xi$ 与这些逼近全部正交，故自身能量为零，由 $\widehat G>0$ 得 $\xi=0$。于是 (4) 的表示不依赖额外聚点。

这里首次泊松观测在未动侧的正距离内部，(4) 没有证明观测在格距极限后紧贴真实首达格点。特别，[换时布朗曲线](../continuation/first.md#连续对照保留换时以前的布朗曲线)中不可见时段造成的错位仍须另行排除。
