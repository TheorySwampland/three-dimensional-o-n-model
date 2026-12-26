# 用两档分离的联合纪录压低内部迟返

**研究推导，待复核。** 延续[二荷相遇费用](cost.md)的三维临界自由 XY，采用其附近端窗限制、普通桥 $\mu_{ff}$ 和标记测度 $\mathscr M$。记号仍为
$$
       g_s=s^{-3}\sum_{Q_s}G,\qquad b_s=\sqrt{K(s e_1)},\qquad
       \Gamma_s=s^3 b_s,\qquad W_s=s^3 b_s^2 .
$$
这里 $g_s$ 即[内部标记](../axis/inner.md)的 $a_s$。随 $R$ 变化的标记区域只需支在某个宏观有界的格胞内，与所有端窗有固定的相对间隙。给足够小的固定 $h>0$，用 $T^{\rm out}_{v,h}$ 表从标记时刻 $v$ 起在前后两个方向分别首达距 $x_v$ 为 $\lceil hR\rceil$ 以后合计的时间表。

## 只在指定半径用二荷历史

取 $\tau$ 如[普通历史双边界 (2)](../axis/marked.md#纪录上普通二点的双边比较)，固定
$$
                  3/2<a<b<2,\qquad b(1/2-\tau)<3/4.
$$
设 $R>s>t\ge\sqrt R$ 三个半径的二进指标都在 $\mathcal D$，且
$$
       a\le \frac{\log(R/t)}{\log(R/s)}\le b,
                  \qquad W_s,W_t\le C W_R.                         \tag{1}
$$
存在固定 $\eta>0$，对任一固定倍数 $C'>0$，
$$
 \boxed{\quad
      \mathscr M\left[
       \frac{T^{\rm out}_{v,h}(x_v+Q_{\lceil C's\rceil})}{\Gamma_s}
                    \right]
              \lesssim_{h,C'} (s/R)^\eta
                        \left[1+(W_R/W_s)^{1/4}\right].
 \quad}                                                             \tag{2}
$$
还可在标记区域及其保持端窗间隙的固定加厚区域 $V$ 使用
$$
    \int\left(\sup_{y\in V,\ 1\le l\le cR}
          \frac{T(y+Q_l)}
                   {\Gamma_R(l/R)^\xi}\right)^p d\mu_{ff}\lesssim_{p,\xi}1,
                         \qquad 0<\xi<3-\rho,\quad p<\infty,         \tag{3}
$$
其中 $3-\alpha<\rho<3$，$\alpha>0$ 取自[联合纪录](../virial/slope.md)，$c>0$ 固定充分小。同一上界可换成标记测度，按全程时间的高矩用 Cauchy 即可。

置 $\delta=s/R$，$B(l)=\max_{1\le i\le l}(i/l)^\rho b_i$。现在用
$$
    B(l)\lesssim b_R(R/l)^\rho \quad(l\le C'R),\qquad
    B(l)\lesssim b_s(s/l)^\rho \quad(l\le C's).
                                                                    \tag{4}
$$
两项分别来自 $R$ 和 $s$ 的[合格半径比较](../axis/cell.md)。可放大其中固定的 $C'$。第一项代入[小盒最高占据 (4)](../axis/cell.md#小盒的最高占据)及[体窗求和](../axis/marked.md#体窗的停后小集)，即得 (3)。特别，$\delta$ 有固定正下界的 (2) 用 (3) 及 $b_s\ge b_R$ 即得。若大盒覆盖原端，分格抽样时附加每枚标记须远离两个原端的条件，见[内部标记的全盒估计](../axis/inner.md#远处只用更短半径)。以下设 $\delta$ 充分小。

## 距已读位置近的部分

只须处理一个方向，从 $x_v$ 读到首次走远 $hR$，已读位置含停点记为 $\mathcal P$，余程时间为 $T^+$。在 $x_v+Q_{\lceil C's\rceil}$ 中取距 $\mathcal P$ 不超过 $C_2t$ 的部分，$C_2$ 是固定大数。按[内部标记的近处估计](../axis/inner.md#距已读位置较近)，在此改用同一个 $\rho$ 兼作该文的 $\rho_0$ 与 $\rho$，用 $\Gamma_s$ 替代该文的 $M_s$。详述指数的变化。

* [带标记的全程与停后矩 (3)–(4)](../axis/inner.md#以真实标记积分代替定长时钟)只用该文 (2) 的两个包络上界，在这里恰为 (4)。全程分格中的 $n(3-\rho-\xi)>3+\rho$ 仍可达到。停后换端中，选取交换所需的辅助偶极只用母尺度的普通历史。恢复到标记后，$n-4$ 个只在小集上求和的坐标，所给小集比例 $\nu$ 的幂次仍为 $(n-4)(1-\rho/3)$。于是该文 (4) 允许任一 $0<\theta<1-\rho/3$，损失 $d^{-C_*}$ 中的 $C_*$ 不随 $n$ 变化。
* 按距已读位置约 $dR$ 二进分层得 $E_d$，末层用固定格宽。此处 $d\lesssim t/R\le\delta^a$。取 $\gamma<1$ 充分近一使 $a\gamma>3/2$，以[小盒命中](../../non-gaussianity/transport/box.md)及上述全程矩得到
  $$
      \mathscr M(|E_d|/s^3)
         \lesssim \frac{R^3\Gamma_s}{s^3\Gamma_R} d^\gamma
         \lesssim \nu_d,\qquad \nu_d=d^\gamma\delta^{-3/2}.
  $$
  最后一步用 $W_s\lesssim W_R$。故在 $|E_d|/s^3\le\nu_d^{1/2}$ 时可用小集估计，因 $d/\delta\le\nu_d^{1/2}$。其余情形用 Markov 和全程矩。合计
  $$
       \mathscr M\big(T^+(E_d)/\Gamma_s\big)
          \lesssim_n d^{-C_*/n}\nu_d^{\theta/2}
                  +\delta^{-\rho/n}\nu_d^{1/4}.
  $$
  $\nu_d\lesssim d^{\gamma-3/(2a)}$，故取固定的奇数 $n$ 充分大，得到可求和的 $d$ 的正幂。此处只需 $\rho<3$。

这给出近处的 $O_{h,C'}(\delta^{\eta_1})$，$\eta_1>0$。

## 距已读位置远的部分

直接取 (1) 中的 $t$ 作[远处换端 (6)](../axis/marked.md#远处换端的半径可以进一步向内)的格宽。每座相应小格的充分大固定倍邻域未动，$t$ 本身合格，故该式成立，不再向内选择新纪录。记 $q_t=b_t/g_t$。此步的实际荷比费用为
$$
     \frac{q_t g_R}{b_R}
        =\sqrt{\frac{W_t}{W_R}}
               (R/t)^{3/2}\frac{g_R}{g_t}
        \lesssim (R/t)^{1/2-\tau}
        \le\delta^{-b(1/2-\tau)}.
$$
将换端积分回已读前缀并反读。距新起点为 $l\le C''s$ 的旧标记，由[近臂迟返 (6)](../axis/palm.md#一条臂的迟返)的镜像求和至多付 $C_h g_R\sqrt{b_R B(1\vee l)}$。按 (4) 求和至多 $C_{h,C'} g_R s^3\sqrt{b_R b_s}$，因为 $\rho/2<3$。如[反读的体窗换算](../axis/inner.md#远处只用更短半径)，在 $\mathscr M$ 下除以 $\Gamma_s$，上界为
$$
      C_{h,C'}\frac{q_t g_R}{b_R}\sqrt{\frac{b_R}{b_s}}
           \ \lesssim_{h,C'}\
             (W_R/W_s)^{1/4}
                    \delta^{3/4-b(1/2-\tau)} .
$$
这给 (2)，中间任何半径都无需三半附近的二荷历史。
