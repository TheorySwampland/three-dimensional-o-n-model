# 任意多中心的外层负幂及平衡壳的真二荷费用

**研究推导，待复核。** 三维最近邻零场自由 XY，$\beta_\chi$。沿用[任意荷表](unrestricted.md)的全部记号，包括正重数 $d_j^+$，负二荷 $u_i$ 与普通端 $z_l$，最近旧中心距离 $l_j$，按标签计算的 $m(y),e(y)$。以下不限制位置、半径、重合型或阶数。取[单段延拓](chain.md)的 $U_s,k(s),\lambda=3/4$，以及[有效荷比](effective.md)的 $\Lambda,H,\widetilde\Theta$，改记
$$
      \zeta=1/16,\qquad
      V_s=\widetilde\Theta_s^\lambda\Lambda_s^\zeta,\qquad
      D_s^+=U_s^\lambda\Lambda_s^\zeta,\qquad k_i=k(s(u_i)).
$$
$D_s^+$ 与背景的两点传递函数 $D(s)$ 不同。下标为点时取其半径。对每枚负标签令 $Z_y=m(y)e(y)H_y$。则
$$
 \boxed{\begin{aligned}
  & C\left(\sum_j d_j^+ x_j-2\sum_{i=1}^k u_i-\sum_{l=1}^n z_l\right)\\
  &\quad\le C_*^{1+k+n}V_R
     \prod_{y\in\mathcal N}Z_y^{C_*}
     \prod_l\frac{A_{z_l}}{V_{z_l}}\,
     \prod_i\frac{A_{u_i}^2}{\Theta_{k_i}V_{u_i}^2}\\
  &\qquad \cdot\prod_{j\ge2}D_{x_j}^+
               \min(1,\Lambda_{l_j}/\Lambda_{x_j})^{1-\lambda}
      \prod_j\left(\frac{D_{x_j}^+}{\widetilde\Theta_{x_j}}\right)^{d_j^+-1}.
 \end{aligned}}                                                       \tag{1}
$$
这里 $C_*$ 只依赖模型。相较[原有任意阶估计](unrestricted.md)，本式恢复了足以支付一个外层自由根位置的强增益。代价是正中心的 $U$ 与负标记的 $\Theta_{k_i}$，下文计算平衡壳上的合计。

## 强倾斜的共同源

依[较短的辅助端](strong.md)设偶极并取活动表 $I$，$\eta=1/32$。按该文[消去活动标记](strong.md#消去活动标记)的比较，普通负腿、活动二荷端、辅助端的 $\alpha$ 分别取 $1,\Theta_{k_i},W_i$。仍令非活动二荷分为两枚普通标签，因 $\Theta_{k_i}\lesssim Z_{u_i}^C$，可在最后补回。按[任意荷表的源权](unrestricted.md#最终求和)，取
$$
      \omega_a=\frac{\alpha_a V_a}{A_a\,m(a) Z_a^{D_2}},
$$
$D_2$ 取固定充分大。增设[额外的探针](general.md#额外的一枚外端) $y$，半径 $R_*$ 是首个不小于 $8R$ 的 $\mathcal E_*$ 半径。这枚探针改取权 $V_R/A_{R_*}$，不使用 $V_{R_*}$。令 $D(R_*)=1$。

对正中心 $p$，以 $D(p)$ 略记 $D(s(p))$，同样定义各标签的 $D$。若 $a$ 为探针，置 $V'_a=V_R,\ m(a)=1$。其它取 $V'_a=V_a$。由[原来的源权比较 (2)](source.md#倾斜后的两次求和)，结合局部费用的吸收，每条腿在加权上界中至多付
$$
                       C\,D(p) V'_a/(m(a)D(a)).
$$
此式只用 $A$ 与传递比。按 $\Lambda$ 倍增区求和，$V'_a\lesssim V_R(\Lambda_a/\Lambda_R)^\zeta$，$1/D(a)\lesssim(\Lambda_R/\Lambda_a)^\eta$，且 $\eta<\zeta$，所以总和至多 $C D(p)V_R$。只取探针给出下界，
$$
                         C_I(p-\omega)\asymp D(p)V_R.               \tag{2}
$$

若 $s(p)\le s(q)$，负端按 $s(a)\le s(b)$ 求和，先对 $b$ 使用刚才的全和上界。由[两腿估计中的间隙 (3)–(4)](strong.md#径向间隙的较强形式)，除回 (2) 后，需控制
$$
           \sum_a \frac{D(q)}{D(a)}
                \frac{V'_a}{m(a)}\ \mathcal J_I(E) .
$$
这里求和中对所有 $b$ 取准许位置上的间隙上界。$s(a)\le s(q)$ 时直接用 $\mathcal J_I\lesssim1$，如上按 $\zeta-\eta>0$ 求和，得 $C V_q\lesssim D_q^+$。
当 $s(a)>s(q)$ 时，$\mathcal J_I$ 至多
$$
             C\left(U_q/\widetilde\Theta_a\right)^\lambda
                    (\Lambda_q/\Lambda_a)^{1-\lambda-\eta}.
$$
因 $V'_a\lesssim\widetilde\Theta_a^\lambda\Lambda_a^\zeta$ 对探针亦成立，每项不超过
$$
             \frac{C D_q^+}{m(a)}
                    (\Lambda_q/\Lambda_a)^{1-\lambda-2\eta-\zeta}.
$$
指数为 $1/8$。故
$$
         \frac{C_I(p+q-\omega^2)}{C_I(p-\omega)}
                              \lesssim D_q^+ S(\{p,q\}) .          \tag{3}
$$
用[同号微分](source.md#同号微分)，每次新添一处取最近旧位置，重复时取同点，得 (1)。首中心的 $D$ 及最后回乘、源权提取如[任意荷表](unrestricted.md)，不引入其它常数。

## 外层自由根

在[单侧删除的原图](gap.md#费用消去)中，考虑 $n=4$，四端半径在 $R$ 的固定倍数上，$x_1$ 为半径一的中央根，重数有界。$R$ 取[非高斯纪录](slope.md)，故 $a_R\asymp A_R$。乘入中央根的 $O(R^3)$ 个位置、四端窗总权 $O(a_R^{-2})$，将局部费用 $Z$ 另计。(1) 中仅外端及首中心的净费用至多
$$
           C R^3 A_R^2/V_R^3
              \lesssim H_R^C w_R^2\,
                           \Theta_R^{-1/4}\Lambda_R^{-3/16},
               \qquad w_R=R^{3/2} B_R .                            \tag{4}
$$
若 $Y_R=R^{o(1)}$，则 $w_R^2\lesssim Y_R$，$H_R\lesssim 1+\log R$，$\Theta_R$ 与 $\Lambda_R$ 各至少一个固定正幂。故 (4) 有严格负幂。四端在 $[R^{1-\varepsilon},R^{1+\varepsilon}]$ 上且同时将全部位置上限改为 $R^{1+\varepsilon}$ 时，至多再损失 $C R^{C\varepsilon}$，由各包络的幂次比较。

## 一座平衡壳

下式只计算已有切口与长度报价的部分，未假设每次真实相遇都能选到这些切口。考虑一个半径在 $[s,Cs]$ 的局部组，含两个非中央三荷正中心，三个负二荷切口。若所删除的弦长与 $s$ 可比，付 $C A_s$。两个正中心位置至多 $C s^6$ 种。每枚负标位置至多 $C s^3$ 种，若各有 $c s^3 B_s$ 种真实选法，则求和各付 $C/B_s$。令 $k_0=k(s)$ 并把 $Z$ 另计。忽略 (1) 中不超过一的最近旧点因子，所得局部上界至多常数乘
$$
 \begin{aligned}
  &s^6 A_s B_s^{-3}
       \left(\frac{A_s^2}{\Theta_{k_0}V_s^2}\right)^3
       \left(\frac{(D_s^+)^3}{\widetilde\Theta_s^2}\right)^2\\
  &\qquad\lesssim H_s^C w_s^4
             \left(\frac{U_s}{\Theta_s}\right)^{9/2}
             \left(\frac{\Theta_s}{\Theta_{k_0}}\right)^3
\\
  &\qquad\lesssim H_s^C w_{k_0}^4 (k_0/s)^{4\rho-21/2}.
 \end{aligned}                                                       \tag{5}
$$
首行用 $\Theta_{k_i}\ge\Theta_{k_0}$。末行因 $\Theta_s\ge\Theta_{k_0}$，两个括号的乘积按[真二荷之间 (2)](chain.md#真二荷之间)至多 $(s/k_0)^{9/2}$，且
$w_s\asymp w_{k_0}(k_0/s)^{\rho-3/2}$。$4\rho-21/2>0$。所以即使真二荷纪录之间相距很远，延拓的比值也已由 $w_s$ 的下降支付。

(4) 与 (5) 是不同的两项。尚须控制每个平衡壳的 $w_{k_0}^4$ 或以更适应的方式对相遇点归一。还须处理实际切口选择、非平衡的次序与近距费用。因此这里没有得到 $Y_R$ 的正上幂。
