# 只沿稀疏的活跃点积分四阶量

**研究推导，待复核。** 本页准备用于[共同测量点](common.md)的两项上界。采用[一份开关先验](switch.md)和该文 (2) 的 $p=8$。固定法向距离档 $v$，令 $P$ 为任一开关，$A_j,A_l$ 为[浅点平均](response.md#两枚未来点)。以下令 $Q=A_j,\ U=A_l$，字母 $Q$ 在本页不再表示另一个开关。记
$$
 \begin{gathered}
     m=b v^{-\rho-2\eta},\qquad M=n b v^{1-\eta},
            \qquad u=C_0\tau v^\gamma,\\
     C_s^+=\operatorname{Cov}_s(\overline Q,\overline U),
               \qquad C_* = C_0^+ .
 \end{gathered}
$$
$D=D(j,v)\cap D(l,v)$ 是同一活跃面可以在两浅点后方的 $v$ 档内出现的时段。只对非空的 $D$ 使用。以下 $\sum_k$ 取当前面 $J_s$。四阶量 $T$ 的定义见[交换式 (2)](exchange.md#交换量)。

## 两种限制

令 $x_k(s)$ 是可预测实系数，模至多一，在 $\lambda_k=0$ 时为零，写
$$
       J(x)=\mathbb E_\nu\int_D\sum_k
                     |x_k|\,|T(P,q_k;Q,U)|\,ds .
$$

* 若逐路径有
$$
          \int_D\sum_k\frac{|x_k|^2}{\lambda_k}\,ds
                         \le n^2 b^2 v^{2+1/8}/\tau ,
$$
  零除零取零，则
$$
       \boxed{\quad
            J(x)\lesssim_\eta M v^{-40\eta}
                   \big(\tau^{-1/16}v^{1/128}+u\big)(C_*+b^2).
          \quad}                                                    \tag{1}
$$
* 若 $x_k$ 只在某一停时 $h$ 之后启用，$h$ 在 $D$ 内或等于 $\infty$，记
$$
       E=\{h<\infty\},\qquad \pi=\Pr(E),\qquad
                         H=\mathbb E[\mathbf1_E C_h^+] .
$$
  假设在 $E$ 上有
$$
          \operatorname{Cov}_h(P,\overline Q),\
          \operatorname{Cov}_h(P,\overline U)\le b v^{-1/100}.
$$
  则
$$
       \boxed{\quad
        J(x)\lesssim_\eta M v^{-40\eta}
          \left[H+b\sqrt H+
             b^2\big(v^{-1/200}\pi^{1/4}+v^2\big)+u(C_*+b^2)\right].
             \quad}                                                 \tag{2}
$$
  这里只在停时要求上面两份协方差不大。

## 一份稀疏系数的中心矩

证明 (1)。仍取[四阶量的漂移](drift.md)中的逐时累加 $W_s$，但系数用 $|x_k|\operatorname{sgn}T(P,q_k;Q,U)$。对任何确定子段 $B$，把该段的累加记为 $W_B$。在 $B$ 末端各自中心化后，$W_B$ 及逐时按系数绝对值累加的 $\overline W_B$，任意固定阶范数均至多
$$
   C_p\min\left\{M r^{1-\eta},\
                    n b\,v^{1+1/16}/\sqrt\tau \right\},
                         \qquad r=|B|/(vR)\le1 .
$$
第一项为[有符号累加 (3)](response.md#一段内的平方积分)，取整张活跃面。第二项同时使用原始报告噪声和创新布朗运动。确实若 $a_k$ 是上面的任一种系数，
$$
    \int_B\sum_k a_k(q_k-\widehat q_k)\,ds
          =\int_B\sum_k\frac{a_k}{\sqrt{\lambda_k}}
                                 (dW^{\rm in}_k-dW^0_k).
$$
两个随机积分各自在相应过滤族中适应，由平方函数不等式及逐路径假设得第二项。再改减去段末后验均值，常数至多乘二。这一步使用的是可预测系数，没把给定报告后的高斯噪声看成独立。

令
$$
        g=\min(1,\tau^{-1/8}v^{1/64}) .
$$
在两界之间给第二项四分之一的插值权，得到上述所有固定阶范数至多 $C_p g M r^{2/3}$，因为 $3(1-\eta)/4>2/3$。这也控制在任一稍后时刻再中心化的读数。与[带权系数](weight.md)一样，以下可先将 $D$ 拆成有界个对齐块的子段，每段的系数重新起算，$r$ 始终用 $vR$ 作分母。

## 在各项保留小因子

用[四阶漂移 (3)](drift.md#一对浅点上的漂移)，深点为开关，按[深点替换](switch.md#深点换成一个开关)使用 $t=m_P=1,\ z=1$。在其余估计中以 $gM$ 替代 $M$，累加子段的比例幂 $1-\eta$ 换成 $2/3$。需要列清以下几处。

1. [平方积分 (2)](response.md#一段内的平方积分)与时间极大值界各自保留 $g$，因 $2/3>1/2$。按初值支付的[一段中的浅点 (3)](weight.md#一段中的浅点与有符号累加)只保留一次 $g$，即
$$
      \mathbb E\int_D\sum_k\lambda_k K_{W_s U k}^2\,ds
                      \lesssim g\, u M^2 m^2 v^{-4\eta}v .
$$
   该证明中左段已知读数的尺度换成 $g M r^{2/3}$，但同一级所有绝对权协方差的初值之和仍用原来的 $Y v^{1-2\eta}$。故首项留一次 $g$，余项两次。涉及开关与浅点的三阶量乘此项时，开根后保留 $\sqrt g$。
2. [另一次可预测累加](drift.md#附有一枚固定读数协方差的三项)只改动 $W_L$ 的尺度，仍是一次 $g$。用两段的比例 $r$ 求和时，最小的有关指数为 $2/3+\gamma-1>0$，包括终端两个累加量的乘积以及[第二个读数的漂移](weight.md#第二个读数进入漂移时)。
3. 唯一未按小因子计的是含 $c_{W_s k}$ 的一项。依旧用 $\lambda_k|c_{W_s k}|\le u$，按[整面估计 (8)](drift.md#带有已经累加的系数)付出 $C_\eta u M v^{-40\eta}(C_*+b^2)$。这里整面用的是**未限制系数**的上界，已在[开关版](switch.md#深点换成一个开关)中得到。

因此连同 $T(P,W;Q,U)$ 末值的 $g$ 因子，得到 (1)。

## 在停时以后

证明 (2)。对齐块切开 $D$ 后，令 $W_s$ 每次重新起算，仍只在 $h$ 之后累加。记 $C_{\overline L,\overline B}$ 为任意两份绝对权读数的后验协方差。从 $h$ 开始使用[按初值支付 (1)](weight.md#只按初值支付)时，可以把初值换成 $\mathbb E\mathbf1_E C_{\overline L,\overline B}(h)$。具体地，在 $h=\infty$ 时把读数置零，在 $D$ 内从 $h$ 起取积分；后续子段使用非负超鞅性。所引证明只用段首已知事件、条件上界和 Doob、Itô 等式，对有界随机起点同样适用。也可将起点向后取整到确定分割，最后用连续性和 Fatou。各读数在随机起点中心化后的固定高矩仍由未中心化高矩的常数倍控制。

设 $a=1/100$。对[四阶漂移 (3)](drift.md#一对浅点上的漂移)逐组说明。

* 末项 $T(P,W;Q,U)$、含 $C_{QU}c_P c_W$ 或 $C_{PW}c_Q c_U$ 的两项，全部改成从 $h$ 以后使用 $C^+$ 的非负超鞅性。末值用 $\mathbb E\mathbf1_{h\le s} C_s^+\le H$。积分用
$$
       \mathbb E\int_{D\cap[h,\infty)}
              \sum_k\lambda_k c_{\overline Q k}c_{\overline U k}\,ds
                            \le H .
$$
   在[四阶量的截断估计](drift.md#不含四阶量的五项)中，所有固定高阶尾部可先多取几阶，得到上界 $C_\eta M v^{-4\eta}(H+b^2 v^4)$。
* $K_{PW} K_{QU}$ 用 $H$ 版的一次费用，尚不作 Young。由 $u m\lesssim b v^{-6\eta}$ 得
$$
      C_\eta u M m v^{-2\eta}(\sqrt H+m v^5)
                         \lesssim_\eta M v^{-14\eta}
                                             ( b\sqrt H+b^2 v^2).
$$
   $K_{PQ}K_{WU}$ 和交换两浅点的那一项只在 $h$ 以后积分。第一因子按初值支付时，归一化的初值至多 $b v^{-a}\pi/m\le v^{1-a}\pi$，第二因子沿用整段的[有符号三阶界](weight.md#一段中的浅点与有符号累加)。两项均至多
$$
      C_\eta u M m^2 v^{-4\eta}
                  \sqrt{(v^{1-a}\pi+v^{10})v}
              \lesssim_\eta M b^2 v^{-13\eta}
                                       (v^{-a/2}\sqrt\pi+v^2).
$$
* 另用第二个可预测系数的三项，按[左右兄弟段的证明](drift.md#附有一枚固定读数协方差的三项)。只要左段累加 $W_L$ 非零，右段起点已经过 $h$。因此末值中以 $C_*$ 或协方差的下降积分支付之处都可以改用 $H$，高阶尾部一律可取 $b^2 v^4$。涉及[第二次漂移 (7)](weight.md#第二个读数进入漂移时)的绝对积分均值则多保留 $\pi^{1/4}$。确实左段的中心化读数在 $\{h>\mathrm{end}(L)\}$ 上为零，故在使用到的每个固定 $p$ 阶范数上，用更高的 $p'$ 阶只能省出 $\pi^{1/p-1/p'}$。要省出固定的四分之一次幂，在该漂移的最后一次 Hölder 中另放入指示即可。具体地，含第二个读数的因子已有 $2+\xi'$ 阶界；其余因子都有任意高的固定阶界，乘积可取到 $4/3$ 阶且保留原来的尺度。整项在 $\{h>\mathrm{end}(L)\}$ 上为零，再用 Hölder 即得。求和仍用 $2\gamma+1-\eta>1$ 和 $u^2 m^2\lesssim b^2 v^{-12\eta}$。
* 含 $c_{W_s k}$ 的一项沿用前节第 3 条，全额支付 $u$ 倍的整面费用。

合并即为 (2)。整个估计中，停时可以同时用当前三阶量、协方差和过去的累计速率，无须预选一个与报告独立的开关历史。
