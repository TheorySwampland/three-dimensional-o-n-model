# 实际首达权的单份与双份代价

**研究推导，待复核。** 沿用[三腿首达](transfer.md)的有限反射图、$F,A_\pm,M_3$。简记 $x'=\theta x$，其它点同理，$K=\langle z_x^2\bar z_{x'}^2\rangle$，$g_i=G_{ii'}$，$H=G_{SS}$。这一次只从 $a$ 读到第一次触面，让两枚 $x$ 标签留在图上。定义
$$
    k_s=\int_{\gamma\to s}\rho_\gamma\,d\omega_a(\gamma),\qquad
    u_s(Y)=\int_{\gamma\to s} r_\gamma(Y)\,d\omega_a(\gamma).
$$
这里 $d\omega_a$ 是[首达测度](../../large-charge/firstsurface.md#证明与精确余项)中 $D=L$，起点 $a$ 的自由半图首段，含最后一步 $i\to s$ 的强度 $T_{is}$，还未乘 $\rho_\gamma$。$r_\gamma(Y)$ 用[三腿首达中的配分比](transfer.md#两种镜面向量)，现在只读一条。$\rho_\gamma=\mathbb E r_\gamma(Y)$。这些量非负，且
$$
                m_a(Y)=\mathbb E[z_a\mid S]=u(Y)^{\mathsf T}Y,
                \qquad k=\mathbb E u(Y).
$$
设 $\widetilde Y$ 是按全图镜面边缘律取的独立副本，置
$$
 J_1=k^{\mathsf T}H k,\quad
 J_2=\mathbb E u(Y)^{\mathsf T}H u(Y)
    =\mathbb E|u(Y)^{\mathsf T}\widetilde Y|^2.
$$
则对任意割有
$$
 \boxed{\quad
       F^2\le 2K g_b J_1,\qquad
       \|A_-\|_2^2\le4K J_2,\qquad
       g_a\le J_1\le J_2 .
       \quad}                                                     \tag{1}
$$
特别，实际晚段的一访只需 $J_1$，比较整个左向量范数则可用 $J_2$。这里 $J_2$ 将读数 $u$ 与角度分开，$g_a$ 用同一份角度。下文给出两者差的单路径和双路径表达式，及不用这些代价的另一上界。

## 单份首达权

记 $C(P)=\mathbb E z^P$，$C^\gamma$ 在左侧改用首段 $\gamma$ 留下的半径 $p_i$，边强乘 $p_i p_j$，外腿的半径单独写出。$p_i$ 在镜面和右边均为一。$a$ 的负标签先走至镜面，没有和 $x$ 内配，恰要求 $x\to a$ 触面。因此
$$
   F=\sum_s\int_{\gamma\to s}\rho_\gamma p_x^2
                  C^\gamma(2x-s-b)\,d\omega_a(\gamma)
     \le C(2x-\cdot-b)^{\mathsf T} k .
$$
末步由 Ginibre 单调。对 $z_x^2$ 与 $z_b\sum_s k_s z_s$ 作反射 Cauchy–Schwarz。后者的反射范数平方由[指定端头的配对](../../large-charge/feedback.md#一个指定端头的配对)至多为
$$
         g_b J_1 + \left(\sum_s k_s G_{bs}\right)^2
                      \le 2 g_b J_1 ,
$$
其中最后一步再次对 $z_b$ 与镜面线性式作反射 Cauchy–Schwarz。这证明 (1) 第一式。

记 $c_s=G_{as}$，则
$$
 \begin{aligned}
   E_1:=J_1-k^{\mathsf T}c
       &=\sum_s\int_{\gamma\to s}\rho_\gamma
                     [(H-G^\gamma_{SS})k]_s\,d\omega_a(\gamma)\ge0 ,\\
   k^{\mathsf T}c &\le\sqrt{g_a J_1}.
 \end{aligned}                                                     \tag{2}
$$
第一式在 $G_{at}$ 中先读 $a$，第二式是反射 Cauchy–Schwarz。$c\le H k$ 本身尚未给出 $g_a\le J_1$，后者可在 $G_{aa'}$ 中同样先读 $a$，再用右侧 $a'$ 未动，得到 $g_a\le k^{\mathsf T}c$。$J_1\le J_2$ 为 Jensen。这也说明
$$
       \sqrt{J_1}\le\sqrt{g_a}+\sqrt{E_1}.
$$
若 $J_1>0$，用 $A=G^{S\cup R}_{SS}$ 作更粗的读数，得到
$$
         \sqrt{J_1}\le \sqrt{g_a}\,\frac{J_1}{k^{\mathsf T}A k}.   \tag{3}
$$
确实 $A k\le c$。这里核只删了 $L$，右半可以保留。(2) 的余项更小，因为每次只削弱一条真实前缀经过的点。

## 固定镜面线性式的荷二估计

对任意固定 $h\ge0$，写 $Y_h=h^{\mathsf T}Y$，$d=h^{\mathsf T}Hh$，$Z_x=\mathbb E[z_x^2\mid S]$。有
$$
                  \mathbb E|Z_x Y_h|^2\le 4K d.                    \tag{4}
$$
若 $g_x=0$，由 $K\le g_x^2$ 结论显然。设 $g_x>0$，对[六点交换 (7)](../../large-charge/pointmirror.md#两个方向的六点交换)取 $U=x-x'$，$A=t-s$，以 $h_s h_t$ 求和。反射对称性给
$$
  g_x \mathbb E|Z_x Y_h|^2
     \le K\,\mathbb E|m_x Y_h|^2
             +|\mathbb E[Z_x\bar m_x\bar Y_h]|^2 .
$$
第二项用 Cauchy–Schwarz 至多 $K\,\mathbb E|m_x Y_h|^2$。与单份首达权的计算相同，$\mathbb E|m_x Y_h|^2\le2g_x d$，证得 (4)。这一步未用任意角度下 $Z_x$ 的逐点估计。

## 双份首达权

两条独立自由首段 $\gamma,\eta$ 读自 $a,a'$。记 $\rho_{\gamma\eta}=\mathbb E[r_\gamma(Y)r_\eta(Y)]$，用 $\gamma\eta$ 标出同时削弱左右两边的图。仍有
$$
 \mathbb E[Y^P r_\gamma r_\eta]=\rho_{\gamma\eta} C^{\gamma\eta}(P)
$$
对镜面上的字成立。先从两个单腿起读，则
$$
 \|A_-\|_2^2
   =\sum_{s,t}\int_{\gamma\to s,\eta\to t}
     \rho_{\gamma\eta} p_x^2 p_{x'}^2
        C^{\gamma\eta}(2x-2x'+t-s)\,d\omega_a(\gamma)d\omega_{a'}(\eta).
                                                                    \tag{5}
$$
这里的两个 $p$ 分别来自两边。首达已确保余下的 $x$ 正腿没有在左内区配到 $a$，$x'$ 同理。舍去两个半径并将字期望恢复到全图，(5) 右端至多为
$$
        \sum_{s,t}\mathbb E[u_s(Y)u_t(Y)]\,C(2x-2x'+t-s).
$$
先固定 $Y$ 取 $h=u(Y)$，在独立图上用 (4)，再作平均。得到 (1) 第二式。关键是把剩下的二次系数写为非负向量外积的平均，保留了全部 $\rho_{\gamma\eta}$。不能把它直接换成 $\rho_\gamma\rho_\eta$。

在 $G_{aa'}$ 中也从两端分别读到首达，
$$
   J_2-g_a
   =\sum_{s,t}\int_{\gamma\to s,\eta\to t}\rho_{\gamma\eta}
        (H-G^{\gamma\eta}_{SS})_{st}\,
          d\omega_a(\gamma)d\omega_{a'}(\eta)\ge0 .                 \tag{6}
$$
若只需 $F$，则 (2) 免于控制 (6) 中的双份削弱。

## 用两条触面开迹替代双份误差

设 $P_{xa}$ 为全图普通 $x\to a$ 开迹的触面质量，按真空归一。另有
$$
   \boxed{\qquad
       \|A_-\|_2^2\le K g_a+2g_x P_{xa}^2,\qquad
       F\le G_{xb} P_{xa}.
   \qquad}                                                         \tag{7}
$$
对 (5) 中的余字先指定 $s$ 上的负标签配对。若配到 $t$，用配对界得到 $K G^{\gamma\eta}_{st}$，两份积分后至多 $K g_a$。若配到 $x$，有两个选择。余字用[同号核逐项界 (2)](../../switch/background.md#同时对所有端点的矩阵不等式) $C(2x'-x-t)\le G_{x'x}G_{x't}$。故只需将
$$
    2 g_x\,\rho_{\gamma\eta}\,
           p_x G^\gamma_{xs}\,p_{x'} G^{\gamma\eta}_{x't}
$$
作双份积分，这里已经用边强单调性恢复部分因子。

固定 $\gamma$ 后，$\rho_{\gamma\eta}/\rho_\gamma$ 是在仅左边削弱的图上读右前缀的配分比，右半自由图未动。因此内层积分得到该图上 $x'\to a'$ 的触面质量。它至多是 $P_{xa}$。事实上该图上这两个点的全二点不增，避开镜面的质量反而不减。对后一项逐条披露全在右内区的开迹，路径权固定，余配分除以当前真空配分的比在左边削弱时不减。对左边各下降耦合积分对数导数，路径进一步削弱右边，故由 Ginibre 单调性得此方向。再对 $\rho_\gamma p_x G^\gamma_{xs}$ 积分恰为 $P_{xa}$，证得第一式。第二式直接对单份公式中的 $C^\gamma(2x-s-b)$ 用同号核逐项界。

特别当 $a=x$ 时，[普通根触面界](../../embedding/association/probe-root.md#反射图)给 $P_{xx}^2\le K$，于是
$$
                  \|A_-\|_2^2\le3K g_x .
$$
对不同的 $x,a$，可代入[普通混合触面界](../../embedding/association/probe-mirror.md#混合界)
$P_{xa}\le\min(G_{x a'},C(x+a-x'-a')^{1/2})$。一般尚未将这里的混合二荷范数换成同址 $K^{1/2}$，也未证明 (2) 或 (6) 在大割上由 $g_a$ 一致支付。
