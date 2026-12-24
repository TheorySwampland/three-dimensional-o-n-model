# 未来整面条件协方差的行和

**研究推导，待复核。** 采用[平滑窗面](array.md#平面与结论)的同一模型、纪录、报告及记号。设 $0<\eta<10^{-3}$，$\rho=1+\eta,\ \gamma=1-3\eta$，归一窗为 $A_i$，窗数至多 $C m$，$m=h^{-2}$。时间到中心所在面以前至少 $hR$ 为止，$hR=1$ 时允许读到同面为止。以下先用非负窗，$S=\sum_j A_j$。对每个固定 $p\ge2,\epsilon>0$ 有
$$
      \boxed{\qquad
         \left\|\max_i\sup_s\sum_j
                    |\operatorname{Cov}_s(A_i,A_j)|\right\|_p
                   \lesssim_{p,\epsilon} m^{3\eta/2+\epsilon}.
                 \qquad}                                           \tag{1}
$$
带号窗只需对绝对权使用该式。证明沿用[还留有空带时的后验估计](../discovery/tilt/delay.md#一份后验)，但在一段开始前已经把所有第二标签加在一起。

## 投到真实过去

考虑距未来中心面约 $vR$ 的一张已读面，$h\lesssim v\le1$，法向为第一轴。记 $\mathcal P$ 为截至该面的一切真实自旋。先验可在[开关切片](../cascade/switch.md#两个相反方向的开关)上取，由于所乘密度在过去，给定 $\mathcal P$ 的预测仍是零场的预测。若在某个时间段内尚无任何过去报告，可直接跳过该段。对有报告时的预测，磁窗始终在过去。写
$$
                       L_v=1+\sqrt m(h/v)^\rho .
$$
则对任意固定 $p\ge2,\epsilon>0$，
$$
 \begin{aligned}
       \|\mathbb E[A_i\mid\mathcal P]\|_p&\lesssim_p (h/v)^\rho,\\
       \|S\|_p &\lesssim_{p,\epsilon} \sqrt m\,m^\epsilon,\\
       \|\mathbb E[A_i S\mid\mathcal P]\|_p
                           &\lesssim_{p,\epsilon} L_v m^\epsilon .
 \end{aligned}                                                       \tag{2}
$$
前两式分别由[单点预测](../../large-charge/tensorhardy.md#结论)和[窗口总量](array.md#窗口总量)得到。若 $v\lesssim h$，末式用普通矩和 Hölder 即得。

现设 $v$ 比 $h$ 大一个充分大的固定倍数。按第二窗口中心到第一中心的距离，先对距离至多 $C vR$ 者逐个估计。两窗口相同可用单窗矩。其余由[两枚无迹张量的预测 (1)](../discovery/tilt/tensor.md#两枚无迹张量到真实过去的预测)分别付 $C(1+|x_i-x_j|/(hR))^{-2\rho}$，在切向的二维中心表上可和。只余 $S$ 中相隔至少 $C vR$ 的那部分 $S_*$。它仍有第二式，因 (2) 的窗口总量对任意子表成立。

令 $l=\lfloor c_1 vR m^{-\epsilon_1}\rfloor$，$\epsilon_1>0$ 充分小。当 $l\le C' hR$ 时直接用普通矩，额外至多花 $C m^{\rho\epsilon_1}$。否则把 $A_i$ 沿第一轴向远离过去的方向分别平移 $l,2l,\ldots,Kl$，$c_1$ 预先取得充分小，允许依赖固定 $K$。取固定系数线性组合 $\widetilde A_i$，对低于 $K$ 次的平移多项式精确还原零位移值。

把给出的真实过去扩大至原中心面以后 $\lfloor l/2\rfloor$ 的面。此时 $S_*$ 已可测，故单点预测及 Hölder 给
$$
    \|\mathbb E[\widetilde A_i S_*\mid\mathcal P]\|_p
             \lesssim_{K,p,\epsilon}
                  \sqrt m\,m^{\epsilon/2} (hR/l)^\rho .
$$
取 $\rho\epsilon_1<\epsilon/2$ 即可。对平移误差，先回到零场态。逐个 $j$，
$$
  \|\mathbb E_\mu[(A_i-\widetilde A_i)A_j\mid\mathcal P]\|_2
                         \lesssim_K(l/(vR))^K .
$$
确实由整面反射，范数平方在两侧各有一次 $K$ 阶消矩。真实四点的距离均至少为 $c vR$，由[分离差分 (1)](../symmetric/chart.md#点上的界)和离散 Taylor，四点平均至多为
$C_K[(h^{1+\delta}/v)^\rho]^4(l/(vR))^{2K}$。按至多 $C m$ 项相加，在任意更高固定阶范数中另用普通矩得到 $O_K(m)$。取 $K$ 足够大，插值到 $2p$ 阶使误差有界。再用先验在零场上的密度矩即证 (2)。

## 应用整段对偶

写 $R_i(s)=\operatorname{Cov}_s(A_i,S)$。因后验格条件，它是非负超鞅，且等于所需行和。初值有共同常数上界，可在磁窗与中心面之间隔一张正比例的整面，按 (2) 中逐对近项的证明及先验密度矩得到，零场也可直接用轴向上界。

把时间按距离 $v$ 的二进档分段，每档用有界多个长至多 $C vR$ 的对齐块或其子段，时钟上界为 $u_v=C\tau v^\gamma$。令 $Z$ 为段末两份副本中，差 $A_i-A'_i$ 与 $S-S'$ 的乘积的一半投到已启用信号的无序对上。它非负，且对任意固定 $p\ge2$，
$$
                          \|Z\|_p\lesssim_{p,\epsilon} L_v m^\epsilon .
$$
的确可把无序对资料放大到两份有序真实过去。单份中的乘积用 (2) 末式，不同份的乘积用前两式及 Hölder。各份边缘在对报告积分后都是原先验。对单枚预测分别用 (2) 第一、二式，亦足以把[整段对偶 (1)](../discovery/tilt/adjoint.md#条件上界)中的两个单枚矩单位的乘积上控为 $C L_v m^\epsilon$。

固定 $i$，记 $B=\|\sup_s R_i(s)\|_p$。在[整段高矩](../discovery/tilt/adjoint.md#整段高矩)中取门槛 $K=L_v m^{2\epsilon}$，用更高固定阶控制门槛以上的项至任意负幂。这与[逐段估计 (3)](../discovery/tilt/delay.md#证明)完全相同。每段的鞅最大增量的 $p$ 阶范数至多为
$$
          C_{p,\epsilon}\left[\sqrt{u_v K B}
                                  + m^{-2}+u_v L_v m^\epsilon\right].
$$

因为 $u_v L_v\lesssim 1+h^{\rho-1}v^{\gamma-\rho}\lesssim h^{\gamma-1}=m^{3\eta/2}$，累加 $O(1+\log m)$ 段、吸收 $B^{1/2}$，并在开头取更小的 $\epsilon$ 即得单行界。再提高固定阶、对 $i$ 求最大得到 (1)。

同样可只取一批预先给定的第二标签 $J$。例如 $J$ 在切向直径 $wR$ 的盒内，$h\le w\le1$，且离 $x_i$ 的切向距离至少 $c wR$。则
$$
     \left\|\sup_s\sum_{j\in J}C_{ij,s}\right\|_p
       \lesssim_{p,\epsilon} m^\epsilon
                \big[(h/w)^{2\rho-2}+w m^{3\eta/2}\big].             \tag{3}
$$
此时窗口总量的高矩单位可换为 $w\sqrt m\, m^\epsilon$，由[直径分档](array.md#窗口总量)把中心数上界和最后的最大直径分别换成 $C w^2m,Cw\sqrt m$ 即得。对距离至多 $C vR$ 的部分，只有在 $w\lesssim v$ 时才须计入，总价至多 $C(h/w)^{2\rho-2}$。这样 $L_v$ 可换成 $(h/w)^{2\rho-2}+w\sqrt m(h/v)^\rho$，初值至多 $C(h/w)^{2\rho-2}$，其余步骤照旧。
