# 单个普通增长纪录上的固定端迟返

**研究推导，待复核。** 取[停后小集](cell.md)的临界自由 XY、端点 $a,t$，$|a-t|\asymp R$，二进 $R$ 只用该文 (1) 的超一次普通历史。沿 $a\to t$ 按二点归一，$\sigma_s$ 为首次距 $a$ 达到 $s$ 的步号。对 $1\le h\le s\le|a-t|$，记
$$
       n(h,s)=\#\{j\in\mathcal E:h\le 2^j\le s\},
$$
其中 $\mathcal E$ 是[非高斯联合纪录](../virial/slope.md)。则对任意固定 $c_0>0$，有
$$
   \boxed{\qquad
     \Pr_{a\to t}\{\sigma_s\text{ 后访问 }a+Q_h\}
                         \lesssim_{c_0} (h/R)^\gamma+ e^{-c n(r,s)}
                   \qquad (s\ge c_0 R)
            \qquad}                                                  \tag{1}
$$
其中 $r=\lceil R(h/R)^{\gamma/4}\rceil$，$c,\gamma>0$ 固定，约定空区间的计数为零。若在 $\mathcal E$ 中再取[过去有正密度的末端](../drift/departure.md#真实的幂下尾)，则为 $(h/R)^\eta$。这是[固定两端的迟返](../amplitude/late.md)的单纪录版本。这里尚要求终点距离与迟返半径同阶。

## 在未动小盒内更换终点

沿反向 $t\to a$ 读路，在未预读终止的任意到达步停下，采用[停后小集](cell.md)的 $\mathcal P,T^+$。记 $\delta=h/R$，
$$
        A=\{\operatorname{dist}(a,\mathcal P)\le h\},\qquad
                  U=a+Q_{\lfloor c_1 R\rfloor},
$$
取 $c_1$ 固定使 $4c_1 R\le |a-t|$。则对某个 $\chi>0$，
$$
      \mathbb E_{t\to a}[\mathbf1_A T^+(U)]
                      \lesssim\delta^\chi\Gamma_R .                  \tag{2}
$$
只须考虑 $\delta$ 小。取 $z=\delta^\epsilon$，$\epsilon>0$ 足够小，置 $u=\lfloor zR\rfloor$。在不超过 $z^2R$ 的二进半径中取 $l$ 最大化 $X_l/l^{1+\alpha/2}$，其中 $\alpha$ 如[普通历史](cell.md)。有
$$
          z^{4/\alpha}R\lesssim l\le z^2R .
$$
事实上 $X_{\lfloor z^2R\rfloor}\gtrsim z^4 X_R$，结合外尺度 (1) 即得。故可取 $\epsilon$ 小到即使 $h=1$ 也有 $l$ 趋于无穷。$l$ 自身满足指数 $1+\alpha/2$ 的普通历史，故在它上面可另用任意 $3-\alpha/2<\rho'<3$，有真二荷合格性。

令 $L$ 足够大固定。距前缀 $2Ll$ 以内的点由[停后小集 (2)](cell.md)付 $O((l/R)^\theta\Gamma_R)$，距 $a$ 不足 $2u$ 的点用该文 (4) 付 $O(z^\xi\Gamma_R)$，其中 $\theta,\xi>0$。对其余每个 $y\in U$，余图在 $y+Q_{Ll}$ 内完整。以 $v$ 表停点，$H^*$ 为包含外腿振幅的余图三点，按[未动的一枚标记](../amplitude/late.md#一枚未动的标记)有
$$
        H^*_{va}(y)\lesssim\frac{a_u}{l^3 a_l}
                         \sum_{w\in y+Q_l}H^*_{vw}(y).               \tag{3}
$$
说明此处所用的尺度条件。该文证明对半径 $l$ 的[分离三点下界](../../embedding/association/harmonic-bridge.md#结论)只需真二荷合格性，截掉大盒外的路时用[全程小盒占据 (4)](cell.md)，按刚才的 $l,\rho'$ 作整份估计。故平移一个保留标记后，所需的 $\sum_{w,w'}'H^*_{ww'}(y)\gtrsim l^6 a_l b_l$ 仍成立，撇号要求三点两两分离固定比例 $l$。在同号三角式中，$G^*(y,w)\asymp a_l$ 对分离的 $w$ 由六面截断，$G^*(y,a)\lesssim a_u$，$H^*_{aw}(y)\lesssim a_u b_l$ 由[单远端](../../embedding/association/residence-power.md#结论)。上下界无需 $u$ 的合格性。

保持同一停止规则并把 (3) 积回前缀。原来 $t\to a$ 的已读路曾到过 $a+Q_h$，换端到 $w$ 后这仍是整条路的事件。因此余下的 (2) 左端除以 $\Gamma_R$ 后至多
$$
 \frac{C a_u}{a_R\Gamma_R l^3 a_l}
       \sum_{\substack{w\in a+Q_{2c_1 R}\\ |w-a|\ge u}}
          \int T(U)\mathbf1_{\{\gamma\cap(a+Q_h)\ne\varnothing\}}
                                                       d\mu_{tw}.
$$
这里 $\mu$ 未归一，固定 $w$ 后每个 $y$ 的停后时间只计一次。命中质量至多 $C(h/u)a_u$，由[小盒命中](../../non-gaussianity/transport/box.md)。
对 $T(U)$ 用 (4) 的二次矩及 Cauchy，所得至多
$$
      C\frac{R^3 a_u}{l^3a_l}
                          \sqrt{\frac{h a_u}{u a_R}}
                   \lesssim z^{-12/\alpha}\sqrt{\delta z^{-3}}.
$$
取 $\epsilon$ 充分小即得 (2)。

## 以纪录数计费

令 $v=\delta^\gamma$，$\gamma$ 充分小。取 $r=\lceil R\,\delta^{\gamma/4}\rceil$ 及 $s_0=\lfloor c_2 R\rfloor$，$c_2<\min(c_1,c_0)/4$ 固定。则 $n(r,s_0)\ge n(r,s)-O(1)$，只处理 $r<s_0$ 的情形。又 $r^3B(r)\ge r^3 b_R\ge v\Gamma_R$，对任意所用的二荷平滑指数均成立。令 $S$ 为从 $a$ 起首达 $s_0$ 前的时间。由[单臂首达 (1)](../drift/departure.md)，
$$
        \Pr\{S\le v\Gamma_R\}\lesssim e^{-c' n(r,s)}.
$$
$U$ 内总时间大于 $\Gamma_R/v$ 的概率至多 $C v$，由全程上占据。还可假设 $v\Gamma_R\ge16$，因 $\Gamma_R\gtrsim R^{3-\rho}$ 且 $\delta\ge 1/R$。

余下路径按[在真终端的首段内停止](../amplitude/late.md#在真终端的首段内停止)，反读 $t\to a$，在 $U$ 中累计时间依次达到 $jv\Gamma_R/8$ 后的下一次到达步停止，$1\le j\le\lceil 8/v^2\rceil$。发生迟返时，反读已经访问 $a+Q_h$ 后才到达原路的首达 $s$ 处，随后还有全部首达 $s_0$ 前的时间。因此至少一次停止已发生 $A$，且停后 $U$ 内时间至少 $v\Gamma_R/4$，这里用每次停留至多一。按 (2) 合计概率至多 $C v^{-3}\delta^\chi$，取 $\gamma<\chi/4$ 即得 (1)。
