# 有序 XY 小正场下的条件预测与屏蔽长度

取三维最近邻 XY 的固定有序温度 $0<\beta<\infty$，零场最大磁化 $m>0$，沿单位向量 $e$ 加齐次场 $h e$，$0<h\le1$。取平移遍历正场态 $\nu_h$，要求可以从同一正场的有限自由盒局部逼近，且磁化 $M(h)e$ 满足 $M(h)\ge m$。这是[有序弱场](../../lee/resolvent.md)使用的正场态。若直接假设这些性质，下文并不需要取 $h\downarrow0$ 时局部律的极限。

令 $Y_i=e^\perp\cdot s_i$，$K_h(i)=\nu_h(Y_0Y_i)$，$|i|=|i|_\infty$。记
$$
        V(r)=\mathbb E\big[\mathbb E(Y_0\mid s_i,\ |i|\ge r)^2\big].
$$
整数 $r\ge1$ 时，这个条件均值只依赖一层立方壳。对任意点集 $A$，$\mathcal F_A$ 指完整自旋的观察，以下只用补集有限且不含原点的观察集。

**定理。** 对任意 $P>0$，有只依赖于 $\beta,m,P$ 的正数 $c_P,C_P$，使对全部整数 $R\ge2$ 及 $0<h\le1$，
$$
 \boxed{\quad
    V(R)\le C_P R^{-P}
               +C_P\exp\left(-\frac{c_P R\sqrt h}{\log^{12}(2R)}\right).
       \quad}                                                       \tag{1}
$$
因 $\mathbb E Y_i=0$，有 $|K_h(i)|^2\le V(|i|)$，故 $K_h(i)$ 本身也满足同形上界。尤其若 $R\ge A_P h^{-1/2}\log^{13}(2/h)$，则 $V(R)$ 及 $|K_h(i)|$（$|i|\ge R$）各至多 $C_P R^{-P}$。

此处的第一项可以取任意负幂，常数随幂次改变。没有由此得出质量下界 $c\sqrt h$ 或去掉对数的二阶矩一致可积性。

## 一、固定截面与双向改动

取两个正交轴使 $e=(1,1)/\sqrt 2$。采用[小正场的象限角](field.md) $t$，固定 $t$ 后两套符号的联合律记为 $\lambda_t$。下文常数可随固定 $\beta,m$ 改变。在零至一范围内对 $h>0$ 一致有
$$
 \mathbb E C^\sigma_{ij}+\mathbb E C^\tau_{ij}
                   \le C e^{-c|i-j|^{1/4}},                         \tag{2}
$$
其中 $C^\sigma,C^\tau$ 是给定 $t$ 后两套符号的截断二点。

给定观察集 $S$，写
$$
 H_S=\mathbb E[Y_0\mid\mathcal F_S],\qquad
 W(S)=\mathbb E H_S^2,\qquad U_S(t)=\lambda_t H_S .
$$
$W$ 随 $S$ 增大而不减，且 $\mathbb E H_S H_T=W(T)$ 若 $T\subset S$。用有限区域的 Gibbs 更新给 $H_S$ 取光滑版本，它只依赖于 $\Gamma(S)=\{x\in S:\exists y\notin S,\ y\sim x\}$，且 $|H_S|\le1$。记 $B_l(i)=\{x:|x-i|\le l\}$。

对 $l\ge4$，且 $0\notin B_l(i)$，有
$$
 \mathbb E|\partial_i U_S|^2\le
       C\big[W(S\cup B_l(i))-W(S\setminus B_l(i))\big]
         + C e^{-c l^{1/4}}.                                         \tag{3}
$$
若 $d=\operatorname{dist}_\infty(i,\Gamma(S))\ge l$，另有
$$
                    \mathbb E|\partial_i U_S|^2
                            \le C e^{-c d^{1/4}},                    \tag{4}
$$
此式允许 $i$ 在原点附近。边界为空时 $U_S$ 为常数。

证明如下。用[条件导数](field.md#对数密度的异点偏导)，
$$
       \partial_i U_S=\lambda_t(\partial_i H_S)
                    +\operatorname{Cov}_{\lambda_t}(H_S,D_i).
$$
这里 $D_i$ 是相互作用指数对 $t_i$ 的导数，只读 $i$ 和邻点的符号，且一致有界。第一项只在 $i\in\Gamma(S)$ 非零。对固定符号，$t_i$ 导数与普通角导数仅相差符号。对 $H_S$ 的截面导数，条件积分给
$$
       |\partial_i H_S|^2
         \le C\sum_{\substack{y\sim i\\ y\notin S}}
            \mathbb E\big[(H_{S\cup\{y\}}-H_S)^2\mid\mathcal F_S\big].
$$
这是因为每条边的导数项为 $Y_0$ 与该边导数的条件协方差，而给定 $\mathcal F_S$ 后该边导数只多读 $s_y$。积分及单调性将右侧控制在 $C[W(S\cup B_l(i))-W(S)]$ 内。该计算也见[真自旋预测的截面导数](../predict-ward.md#二真自旋截面上的旋转)。

第二项先从 $H_S$ 减去 $H_{S\setminus B_l(i)}$。差的贡献取平方积分，至多 $C[W(S)-W(S\setminus B_l(i))]$。所减项只读 $B_l(i)$ 以外的符号。给定 $t$，按[符号正关联的局部函数估计](field.md#正钉扎的代价)，它与 $D_i$ 的协方差模至多
$$
              C\sum_{x\in B_1(i),\,y\notin B_l(i)}
                               (C^\sigma_{xy}+C^\tau_{xy}).
$$
前面的常数与所减项的支撑大小无关，因为其一致范数至多一。该协方差本身另有一致上界，故平方后积分可用 (2)，得到 (3)。若 $d\ge l$，直接对 $H_S$ 用这一估计即得 (4)。

## 二、随机起伏截面

固定足够大的整数 $R$，取
$$
 l=\lceil A_P\log^4(2R)\rceil,\qquad
 D=\lceil A'_P l\log(2R)\rceil .
$$
两系数充分大，在本页中允许把 $P$ 换成任意固定较大数以吸收多项式因子。对整数 $r,w$ 满足
$$
    R/4\le r,\qquad r+w\le R,\qquad w\ge C_P D ,
$$
构造一个 $H_S$ 的确定性凸组合 $\bar H$，所有参与的 $S$ 满足
$$
 \{|x|\ge r+w\}\subset S\subset\{|x|\ge r\}.
$$
记 $\bar U=\lambda_t\bar H$。将证明
$$
   \boxed{\qquad
      \sum_i\mathbb E|\partial_i\bar U|^2
         \le \frac{C_P l^2D^3}{w^2}\,V(r)+C_P R^{-P}.
      \qquad}                                                       \tag{5}
$$

在 $D\mathbb Z^3$ 的格点 $a$ 取分片函数
$$
       p_a(x)=\prod_{j=1}^3(1-|x_j-a_j|/D)_+ .
$$
它们非负、和为一，每点至多八项非零，Lipschitz 常数至多 $3/D$。只用支撑触及 $Q_{2R}=\{|x|\le2R\}$ 的有限个 $a$。取独立实数 $\xi_a$，密度 $(2l)^{-1}e^{-|s|/l}$。记
$$
      \psi_\xi(x)=|x|+\sum_a p_a(x)\xi_a,\qquad
      S_{z,\xi}=\{x:\psi_\xi(x)\ge z\}.
$$
只在 $R/8\le |x|\le 2R$ 使用此规则。更内的点恒不选，更外的点恒选。这样即使 $\xi$ 无界，所有观察集都合格，且随各 $\xi_a$ 不减，随 $z$ 不增。

取 $I=[r+w/3,r+2w/3]$，$z$ 在 $I$ 上均匀。取好事件 $E=\{\max_a|\xi_a|\le D\}$。由并集界，通过选取 $A'_P$ 使 $\Pr(E^c)\le R^{-P-10}$。将 $\xi$ 条件于 $E$ 后，与 $z$ 独立平均 $H_{S_{z,\xi}}$，即定义 $\bar H$。在 $E$ 上，所需的两层包含关系成立，且 $\psi_\xi$ 在使用规则的区域有绝对常数的 Lipschitz 上界。实际边界离两个人工端面均大于 $4l$。对固定 $i,\xi$，若 $\operatorname{dist}(i,\Gamma(S_{z,\xi}))<l$，则 $|z-\psi_\xi(i)|\le C l$，故这类 $z$ 的总长度至多 $C l$。下文只对 $i$ 与实际边界相距小于 $l$ 的情形使用 (3)。

定义 $\mathcal V(z,\xi)=W(S_{z,\xi})$。取 $a=a(i)$ 满足 $p_a(i)\ge1/8$，则对整个 $B_l(i)$ 有 $p_a\ge1/16$。令 $e_a$ 为第 $a$ 个参数方向，取绝对常数 $K$ 充分大。在 $E$ 上且 $i$ 距边界小于 $l$ 时，
$$
 W(S_{z,\xi}\cup B_l(i))-W(S_{z,\xi}\setminus B_l(i))
        \le\mathcal V(z,\xi+Kl e_a)-\mathcal V(z,\xi-Kl e_a).
                                                                    \tag{6}
$$
这是因为两次移动分别把整个小盒选入和删去，盒外也按正确方向变化。右端总非负，故作上界时可以去掉 $E$ 和距离条件。

对 $\xi$ 的原乘积密度记作 $p(\xi)$。单坐标位移不超过 $Kl$ 后，密度比至多 $e^K$。因此
$$
 \mathbb E_\xi[\mathcal V(z,\xi+Kl e_a)-\mathcal V(z,\xi-Kl e_a)]
     \le 2Kl e^K \int p(\xi)\,d_{\xi_a}\mathcal V(z,\xi).
$$
这里的导数按非负分布导数解释，右端包括对其余坐标的 Lebesgue 积分。为严格核对，可先对 $\mathcal V$ 在 $(z,\xi)$ 联合空间上用支撑小于一的非负光滑核卷积，再对光滑式计算后取极限。恒等式
$$
         \sum_a\partial_{\xi_a}\mathcal V=-\partial_z\mathcal V
$$
来自给所有 $\xi_a$ 加同一个数等价于将 $z$ 减去它。两个恒定区域不受影响。故对 $a$ 求和、在 $I$ 上积分，上界至多
$$
                  C l\big(V(r)+ R^{-P-10}\big).
$$
确实在 $I$ 左端、$\xi\in E$ 时 $S_{z,\xi}\subset\{|x|\ge r\}$，在例外事件用 $0\le W\le1$。端点和位移后的期望均可用有界收敛传递，因为阈值取等只在有限个超平面上发生。每个 $a$ 至多有 $C D^3$ 个对应 $i$，故 (6) 右端对 $i$ 求和只多这个因子。

最后把 $\partial_i U_{S_{z,\xi}}$ 按 $i$ 距边界是否小于 $l$ 拆开。近的部分对 $z$ 平均时用 Cauchy，其平方至多为 $C l/w^2$ 乘在 $I$ 上的平方积分，再对 $\xi$ 用 Jensen 并代入 (3)、(6)。远的部分直接用 (4)，在 $|i|\le 3R$ 内至多 $C R^3$ 项，外部按距 $Q_{2R}$ 的距离求和。取 $A_P$ 足够大使这些尾项合计至多 $C_P R^{-P}$。结合 $\Pr(E)\ge1/2$，得到 (5)。

## 三、相隔的两个截面

对以上有限个真实截面函数的凸组合，有
$$
            \operatorname{Var}(\bar U)
               \le \frac{\sqrt2}{h}\sum_i\mathbb E|\partial_i\bar U|^2.
                                                                    \tag{7}
$$
对光滑柱函数，这是[象限角谱隙](gap.md)在自由盒局部极限下的结论。对 $\bar U$，先用半径 $n$ 的正边界符号核代替 $\lambda_t$。所得函数只依赖有限个 $t_i$，包括边界外邻的实际振幅。各固定位置的导数由有限窗积分公式传到极限。说明其尾可一致控制。对固定 $t$，有限正边界符号律是无限正边界符号律钉住该盒的外邻层，故其协方差由[正钉扎比较](field.md#正钉扎的代价)逐项控制在无限正边界协方差以内。对 $i$ 远离 $\bar H$ 支撑的情况，只有与 $D_i$ 的条件协方差项，按 (4) 的证明即可得到尾界。若 $i$ 恰在钉扎层，$D_i$ 只读它的内邻，仍有相同估计。故对固定 $R$，导数平方的和可传递，得到 (7)。

把 $[r,r+w]$ 中第一段和最后一段各取长度约 $w/3$，中间保留约 $w/3$ 间隔。用每段构造 (5) 中的平均，分别记作 $\bar H_1,\bar H_2$，振幅投影为 $\bar U_1,\bar U_2$。因每个外截面的观察集都包含于每个内截面的观察集，
$$
      V(r+w)\le\mathbb E[\bar H_1\bar H_2].
$$
两个函数各自绝对值至多一，只读各自带内点。按 (2) 和符号正关联，
$$
   |\mathbb E[\bar H_1\bar H_2]-\mathbb E[\bar U_1\bar U_2]|
                     \le C R^6 e^{-c w^{1/4}} .
$$
实际使用 $w\ge C_P D$，故该误差可由 $C_P R^{-P}$ 控制。两项均值为零，Cauchy 及 (5)、(7) 遂给
$$
  \boxed{\quad
     V(r+w)\le
       \frac{C_P\log^{23}(2R)}{h w^2} V(r)
                    + \frac{C_P}{h}R^{-P}.
        \quad}                                                      \tag{8}
$$
其中 $l^2D^3$ 至多为常数乘 $\log^{23}(2R)$。同时使用两个截面使我们无需估计每个截面函数在已知所有振幅后的方差。

## 四、在同一大盒中迭代

在 (8) 先用 $P+4$ 代替 $P$，令
$$
                  w=\left\lceil C'_P\, h^{-1/2}
                                         \log^{12}(2R)\right\rceil .
$$
选 $C'_P$ 充分大，使乘 $V(r)$ 的系数至多 $1/2$，且满足截面宽度要求。若 $w>R/8$，(1) 右边的指数项有正下界，放大常数即可。否则 $h^{-1}\le C R^2$，从 $r=\lceil R/4\rceil$ 起用同一个 $R,w$ 连续迭代至少 $cR/w$ 步，误差和为 $O_P(R^{-P})$。由 $V$ 不增得 (1)。固定有限个小 $R$ 用 $V\le1$ 补齐。最后 $R/\log^{13}(2R)$ 随充分大的 $R$ 不减，在 $A_P h^{-1/2}\log^{13}(2/h)$ 处足以将指数项控制到所需的负幂。

## 五、场积分可压到一个对数窗口

沿用[二阶矩亏损](../../lee/defect.md)中的 $\rho,m,\varepsilon_h(k e_1),b(k)$，$s=4\sin^2(k/2)$，令
$$
                  h_*(k)=k^2\log^{28}(2/k).
$$
那么
$$
       \frac{\rho}{m}-b(k)
          =\frac1s\int_{k^2}^{h_*(k)}\varepsilon_h(k e_1)\,dh+o(1)
                         \qquad (k\downarrow0).                    \tag{9}
$$
说明如何改动原有的场区间。由 (1) 取充分大的幂次，结合
$h^2\sum_x x_1^2 K_h(x)=2\rho(h)\le2\beta$，有
$$
            \sum_x x_1^4 K_h(x)
                \le C h^{-3}\log^{26}(2/h).
$$
确实在半径 $A h^{-1/2}\log^{13}(2/h)$ 内将 $x_1^4$ 用 $x_1^2$ 乘半径平方控制，外部取高次幂尾。令 $P_h(k)=h\widehat K_h(k e_1)/M(h)$，$\sum_x K_h(x)=M(h)/h$。在 $h=h_*(k)$ 时，
$$
 \left|\frac{h}{k^2}(1-P_h(k))-\frac{\rho(h)}{M(h)}\right|
     \le C k^2 h^2\sum_x x_1^4 K_h(x)=o(1).
$$
因此 $P_h(k)\to1$，且 $q_h(k)=(h/s)(P_h(k)^{-1}-1)$ 在新上端趋于 $\rho/m$。现在[频率微分方程](../../lee/logistic.md#频率微分方程)从 $k^2$ 积到此上端，原[积分证明](../../lee/defect.md#识别积分)的其余各步保持不变，得到 (9)。

这里使用的仍是原温度的 $\rho(h)\to\rho$ 与 $M(h)\to m$，没有假设其中任一收敛速度。式 (9) 把可能承载全部二阶矩损失的场区间从接近 $k$ 的尺度压到 $k^2$ 乘一个对数幂。已有的 $\sup_k\varepsilon_h(k)\to0$ 本身仍不足以消去这一段。
