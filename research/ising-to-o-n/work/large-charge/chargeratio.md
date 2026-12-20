# 无需纪录假设的平滑荷比

在[远标有序访问](gaussmark.md)的三维最近邻临界 XY 全空间自由态下，仍以 $a_l=X_l/l^3$、$b_l=\sqrt{k(l)}$ 记普通二点平均和荷二轴值的平方根。固定 $3/2<\alpha<2$，置
$$
 \mathcal A_R=\max_{l\le R}(l/R)^\alpha a_l,\qquad
 \mathcal B_R=\max_{l\le R}(l/R)^\alpha b_l .
$$
最大值中只取正整数。有只依赖 $\alpha$ 与模型的 $C$，使对任意整数 $1\le r\le R$ 成立
$$
 \boxed{\qquad
 \frac{\mathcal B_R}{\mathcal A_R}
     \le C\frac{\mathcal B_r}{\mathcal A_r} .\qquad}                 \tag{1}
$$
因此平滑荷比或者全列趋零，或者全列一致离零。若另有 $\mathcal A_R\le C_0 a_R$ 在所研究的半径成立，也可在左端用 $b_R/a_R$。下面不假设磁场高斯或任何二点的幂律。

## 单个外纪录无需普通二点的增长条件

先只取二进半径和二进最大值，令 $\eta=\alpha-3/2$。暂设 $R$ 满足
$\mathcal B_R=b_R$，且 $r$ 满足 $\mathcal A_r=a_r$。证明
$$
                   b_R/a_R\le C\mathcal B_r/a_r .                   \tag{2}
$$
内半径有 $X_l/X_r\le C(l/r)^{3-\alpha}$ 对全部 $l\le r$ 成立，故可在[远标有序访问](gaussmark.md)中取 $\rho=3-\alpha>1$。若 $R<64r$，由 $b_R\le b_r$ 和 $X_R\ge X_r$ 已得 (2)。否则，简写
$$
 A=g(R),\quad B=b_R,\quad a=a_r,\quad b=\mathcal B_r,\qquad
 Z=\max(1,a_R/A),\quad q=A b/(a B).
$$
由 $A\le C a_R$，只需证 $Z q\ge c$，故设 $Z q\le1$。保持 $u,v,D_r$ 不变，远点改为 $x=(R/2)e_1$。所有远近点间距在 $[R/4,3R/4]$ 内，故对应的 $G\asymp A$、$K\asymp B^2$。确实位置下界用一范数不超过 $R$，上界除外纪录外再用[荷比 (9)](pointmirror.md)，
$$
 \frac{B^2}{A}\le C\,\frac{k(\lfloor R/32\rfloor)}{g(R/4)}
              \le C_\alpha\,\frac{B^2}{g(R/4)} .
$$
这避免了假设 $A$ 与 $a_R$ 可比。

以下说明[该文](gaussmark.md)各步骤所需改动，公式号均沿用该文。固定所有位置后先取自由盒极限。三点 $H$ 的两根普通腿都在远处时，该文的 $C AB$ 上界仍由[逐腿反射 (1)](pointmirror.md)得到。只有一根在远处时，[近腿估计](nearleg.md)给 $C Z A b[l]$，这里 $b[l]=b(r/l)^\alpha$。这是唯一需要付 $Z$ 的基本估计。因而 (6) 变成
$$
                        C(P)\le C Z A d^{(n-1)/2}b[l]^m .
$$
证明中将远腿权改为 $Z A/\sqrt d$，该腿在交换输出中仅出现一次。背景分母仍为 $C(Q)\ge c A d$，因为这一步只用普通二点。表中左因子均多付 $Z$，右因子只在首行的 $AB b[l]$ 项付 $Z$。故 (5) 所需的三标记上界变为
$$
 \begin{aligned}
 C(P)&\le C\left(Z B^2 a[l] b[l]^2 + Z^2 AB b[l]^3\right)\\
     &\le C AB\,Z q^2(a B/A)^3 (r/l)^{3\alpha}.
 \end{aligned}
$$
末式用 $Zq\le1$。对有界 $l$ 仍可先抽 $2x$，因为 $b[l]\gtrsim1$。其余分格只需将 $U$ 换成 $ZU$，底层界保持，得到 (7) 的右端乘 $Z^{1/3}$。

普通二点的 Ginibre 比较 (3) 原样成立。反向六点交换的误差则为 $C Z A B b$。与 (4) 合用，给出
$$
             c\le C\big(Zq+(Zq^2)^{1/3}\big)
                 \le C\big(Zq+(Zq)^{2/3}\big),
$$
证明 (2)。临界性在此用于近腿估计、内尺度的普通二点比较和辅助偶极隔离，与所引证明相同。

## 分别选两个内半径

对任意二进 $r\le R$，令 $t\le R$ 达到 $\mathcal B_R$ 的最大值。若 $t\le r$，则
$\mathcal B_R=(r/R)^\alpha\mathcal B_r$，而 $\mathcal A_R\ge(r/R)^\alpha\mathcal A_r$，直接得 (1)。否则取 $s\le r$ 达到 $\mathcal A_r$ 的最大值。有 $\mathcal A_s=a_s$、$\mathcal B_t=b_t$，故由 (2)
$$
 \frac{\mathcal B_R}{\mathcal A_R}
 \le\frac{b_t}{a_t}
 \le C\frac{\mathcal B_s}{a_s}
 \le C\frac{\mathcal B_r}{\mathcal A_r} .
$$
最后一步用 $\mathcal A_r=(s/r)^\alpha a_s$、$\mathcal B_r\ge(s/r)^\alpha\mathcal B_s$。最后将最大值和半径都改回一般整数。对 $l$ 向下取最近二进数，$b_l$ 不减，$a_l$ 在固定倍率可比，权 $(l/R)^\alpha$ 也只变常数倍。这证明 (1)。

在 $g(n)\asymp n^{-3/2}$、$k(n)\asymp n^{-3}$ 的情形，(1) 中两个平滑量之比可始终保持在正常数区间内。这一比较还没有排除临界端点或证明非高斯性。
