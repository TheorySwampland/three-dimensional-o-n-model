# 二荷轴值在红外单位下消失

**研究推导，待复核。** 三维最近邻、零场、单位球面铁磁 $O(N)$，固定 $3\le N<\infty$。取[偶周期磁化率阈值](../../continuity/endpoint.md#定理) $\beta_*$ 的平移不变 Gibbs 态，先送热力学极限。写
$$
 z=s^1+\mathrm i s^2,\qquad
 g_R=\langle z_0\bar z_{R e_1}\rangle,\qquad
 b_R^2=\langle z_0^2\bar z_{R e_1}^2\rangle .
$$

## 结论

有
$$
          \boxed{\qquad\lim_{R\to\infty} R b_R=0 .\qquad}           \tag{1}
$$
因此无迹二次自旋在尺度 $R^{-2}$ 的体积和趋零于二阶平均。实际时钟的单位 $m_R=R^3 b_R=o(R^2)$。这里不预设磁极限是高斯的，也没有得出 $R g_R\to0$ 或任何固定幂的改进。

## 正上极限会给全部尺度正下界

同号源逐次比较给 $b_R^2\le2g_R^2$，而 $g_R\lesssim1/R$ 由[逐点尺度比较 (6)](../../continuity/prediction.md#逐点的尺度比较)得到。两者沿轴不增，由整面和半整面反射正性、转移压缩得到，实部和虚部各自适用。

若 (1) 不成立，可把半径下取二进，得到无穷多个二进 $R$ 使 $R b_R\ge c>0$。固定 $3/2<\rho<3$，
$$
         B(r)=\max_{1\le l\le r}(l/r)^\rho b_l\lesssim 1/r .
$$
这些 $R$ 都是 $B(R)\le C_0 b_R$ 的纪录，$C_0$ 不随 $R$ 改变。对每个 $r$ 取这样的 $R\ge r$。由 $R g_R\ge c/\sqrt2$ 及逐点尺度比较，$r g_r\gtrsim1$。由[普通增长 (1)](../twoplane/regular.md#结论)，$B(r)/g_r\gtrsim b_R/g_R\gtrsim1$，从而 $rB(r)\gtrsim1$。取在 $B(r)$ 中实现最大值的 $l$。由
$$
         rB(r)=(l/r)^{\rho-1} l b_l\lesssim(l/r)^{\rho-1}
$$
知 $l\ge c' r$，其中 $c'>0$ 与 $r$ 无关。对任意整数 $u$ 取 $r=\lceil u/c'\rceil$，便有 $b_u\ge b_l\ge B(r)\gtrsim1/u$。所以
$$
                        b_u\asymp g_u\asymp1/u
                                  \quad(u\ge1).                      \tag{2}
$$

## 从高斯磁极限读四荷

由 (2)，每个二进尺度都是固定常数的 $1<\rho'<3/2$ 二荷纪录。此处可重新选指数。由[普通盒和](../twoplane/regular.md#结论)，边长 $R$ 的正盒磁窗按 $R^{-5/2}$ 计有方差正下界，取一枚非负光滑窗覆盖较小盒也同样。由[端点选态](../../continuity/endpoint.md#定理)的遍历性和零磁化，[遍历态红外涨落 (1)](../../continuity/ergodic.md#结论)给非退化高斯极限，故 W 成立。任意二进子列可取进一步子列，使 $R g_R\to u>0$，$b_R/g_R\to\zeta>0$，并取得[磁链的分离核](../tensor/apply.md#结论)。由光滑窗极限，该普通核为牛顿核，按轴值规范后为 $G(x)=1/|x|$。

现在可用[二荷余核消失](../plateau/selector.md)及[单点系数的正性 (2)](../positive/mean.md#判据)。前者给 $\alpha=1/\sqrt2$，后者适用，因 $a_2=\alpha\zeta>0$ 且 $\limsup Rg_R>0$。特别在[单点同号荷 (1)](../symmetric/root.md#结论)的记号下 $c_4=4!a_4>0$。这里的正性需要先送反号腿到无穷，再平均同号腿，单用实根性不能排除 $c_4=0$。

固定非零光滑非负紧支 $\phi$，固定它严格正处的实心闭盒 $B_0$。在[四荷接触界](contact.md#结论)取 $f_i=R^{-5/2}\phi(i/R)$，$B=\{i:i/R\in B_0\}$。这些窗是普通磁单位的 $(R g_R)^{1/2}$ 倍。由前述单点公式，在所取进一步子列，
$$
         \frac{A}{R}
              \longrightarrow u^4 a_4
                  \int_{B_0} (G*\phi)(x)^4\,dx>0 .                 \tag{3}
$$
事实上每格的四腿质量有 $g_R^2$ 和 $(R g_R)^2$ 两个因子，乘格数再除以 $R$ 给 $(R g_R)^4$。因为出发的二进子列任意，$A/R$ 在全部充分大二进尺度有正下界，否则从趋零的子列出发便与 (3) 矛盾。这违反[四荷接触的加权可和 (2)](contact.md#结论)，故 (1) 成立。

最后，对免去同迹部分的任一固定二次自旋，旋转给二点为二荷核的固定倍数。沿最大坐标反射并用转移压缩，或直接用[分离多点 (1)](../twoplane/envelope.md#分离多点)，在 $|x|\to\infty$ 时二荷核为 $o(|x|^{-2})$。后一种证明取 $\rho>1$，由 (1) 分有限段与尾段即有 $rB(r)\to0$。在 $O(R)$ 盒上逐行求和得 $o(R)$，故前述 $R^{-2}$ 体积和结论也成立，允许乘一致有界的格点窗。
