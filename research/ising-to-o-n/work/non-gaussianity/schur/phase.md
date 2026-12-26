# 留一色到最后，真首达只需带重复色的三阶响应

**研究推导，待复核。** 先读一根空轴以外的分量，后读该轴。预定的报告就足以把全色三阶检验换成指定重复色的三阶检验。再按[剩余剂量筛选](../overlap/reserve.md)，可在保留大部分真首达点的同一张终时图上作一项选择。若响应在前段出现，它只用未接场普通桥核的导数。后段只需单色的三阶累积量。

## 两段常速报告

令 $q_i=\sqrt2s_i$，选定一色 $a$，写 $Z_i=q_i^a,\ X_i=(q_i^b)_{b\ne a}$。对任一给定位置集 $S$，先读 $X=(X_i)_{i\in S}$ 到精度 $t$，再读 $Z=(Z_i)_{i\in S}$ 到同一精度。两段各用一份独立标准布朗噪声，以 $s\in[0,t]$ 分别计时。两段末尾合起来就是全色报告。

初始联合律只要求有界，且在 $Z$ 和输出 $U$ 同时反号、$X$ 不动下不变。第一段 $g_i=\operatorname{Cov}_s(U,Z_i)$ 是鞅，因 $\mathbb E_s U=\mathbb E_s Z_i=0$。定义
$$
  H^\perp_{ji}=\operatorname{cum}_s(U,Z_j,X_i)\quad\text{在第一段},
   \qquad H^\parallel_{ji}=\operatorname{cum}_s(U,Z_j,Z_i)
                                    \quad\text{在第二段}.
$$
第二段仍取 $g_i=\operatorname{Cov}_s(U,Z_i)$。令 $m$ 为最终的 $U$ 预测，则
$$
 \boxed{\quad
 \mathbb E m^2\le t|g(0)|^2+
     t\int_0^t\mathbb E|H^\perp|^2 ds+
                 \int_0^t(t-s)\mathbb E |H^\parallel|^2 ds .
        \quad}                                                       \tag{1}
$$
$g(0)$ 是任何报告以前的值。确实第一段 $|g|^2$ 的漂移率是 $|H^\perp|^2$，第二段是 $|H^\parallel|^2-2g^\top\operatorname{Cov}_s(Z,Z)g$，而预测平方的漂移率在第二段为 $|g|^2$。故两段分别取剩余量 $t|g|^2$ 和 $(t-s)|g|^2$ 即得。两段公式还可在任意共同试验停时使用，左边改成停止时的预测平方，右边两份积分也只累计到停止时。

沿用[带外窗](../overlap/outside.md#结论)的三维最近邻单位球面、固定有限 $N\ge3$、偶周期磁化率端点的周期极限态、W、宽二荷纪录和多质量分支。取其 $r=1$ 的 $U$，用颜色 $a$。则 $t|g(0)|^2=o(1)$，末预测有二阶正底及四阶统一上界。于是有 $c>0$ 使充分大 $R$ 时以至少 $c$ 的概率，
$$
         t\int_0^t|H^\perp|^2 ds+
                      \int_0^t(t-s)|H^\parallel|^2 ds\ge c .
                                                                    \tag{2}
$$
只须把试验停在两份累计量之和首次到达 $c$ 时。停止时预测平方均值至多 $c+o(1)$，故由末预测的四阶界知早停概率有正底。这里没有扣除外腿，没有负幂时间权。前段的 $H^\perp$ 正是[留一轴时的标记核梯度](triangle.md#只报告空轴以外的分量)，若 $U$ 带号则作线性组合。

### 允许在两枚输入上取投影

对任意三个内部指标的张量 $T$，以 $P_{rs}$ 表第 $r,s$ 对的无迹对称投影，有
$$
       \sum_{\alpha,\beta}
          (|T_{\alpha\alpha\beta}|^2+|T_{\alpha\beta\alpha}|^2+
                       |T_{\beta\alpha\alpha}|^2)
              \le C_N\sum_{0\le r<s\le2}|P_{rs}T|^2.                \tag{3}
$$
事实上[共同核 (1)](killing.md#有限维的共同核)中去掉全反对称部分后只剩
$\delta_{ab}v_c+\delta_{ac}v_b-\delta_{bc}v_a$。再要求后两指标的无迹对称投影为零，取 $a=b\ne c$ 即得 $v_c=0$。在共同核正交补上取最小特征值即证。因而在上述 $H$ 以及以下同色线性外腿的 $H$ 上，都可在同一后验增列全部颜色再用 (3)。这里允许 $P_{12}$ 作用在两个输入之间，区别于[只取输出和第一输入](curl.md)。

## 在两段之间选择真实终时

再取[首达试验](../overlap/reserve.md#结论)的 $r=1$、固定充分大 $M$、带 $S$、厚度 $d$、每处精度 $t$、两窗及其平均 $U$。特别
$$
    |S|\le C R^2 d,\qquad A=td\to\infty,\qquad
            t\log R\to0,\qquad t |g(0)|^2=o(1).
$$
前段只读 $X$，每处累计精度 $u_i\le t$。后段只读 $Z$，且只允许读前段已经用足 $u_i=t$ 的位置，记累计精度 $w_i\le t/2$。以 $\mu$ 表两侧绝对值窗之间的初始普通桥，限在内盒端点及大盒内步列，$T_i^\gamma$ 为实际时间，$I_k^\gamma$ 为首次入高度 $k$ 的位置。沿用[真实桥](../overlap/current.md#有限图上的试验)的报告密度 $L_s,L_s^\gamma$，定义
$$
 d\mu_s=e^{-\sum_i w_i T_i^\gamma}\frac{L_s^\gamma}{L_s}\,d\mu,
 \qquad
 B_i(s)=\int \mathbf1_{\{I_{i_1}^\gamma=i\}}T_i^\gamma\,d\mu_s .
$$
前段恒取 $w_i=0$。两段都只在给定的已有资料上决策。

取充分小的固定 $\delta>0$ 和 $0<\epsilon\le1$。对充分大 $R$ 有上述报告方案，使以统一正概率在某终时 $\tau$ 得到
$$
 \begin{gathered}
    c\le\|\mu_\tau\|\le C,\quad \nu=\mu_\tau/\|\mu_\tau\|,\quad
                              \max_i |h_i|\le 1,\\
    \exists D\subset S,\qquad
    \int\sum_{k=-d}^d\mathbf1_{\{I_k^\gamma\notin D\}}\,d\nu
                    \le C d(\epsilon+A^{-1/2}),\\
           B_i\ge\frac1{R^2\sqrt A},\qquad
            |g_i|^2\le\frac{\delta}{\sqrt A} B_i\qquad(i\in D).
 \end{gathered}                                                      \tag{4}
$$
$h_i$ 为当前实场，$B_i=B_i(\tau)$。给定成功事件再抽 $\nu$，路径边缘受 $C\mu$ 支配。另有下述两种情形之一。

* **横向报告。** 终时仍在前段，$g_i=\operatorname{Cov}_\tau(U,Z_i)$，$t\sum_{i\in D}|g_i|^2\le C\delta$。有 $E\subset D$ 使
$$
    \boxed{\quad
     \int\sum_{k=-d}^d\mathbf1_{\{I_k^\gamma\in E\}}\,d\nu\ge c\epsilon d,
       \qquad
     t\sum_{j\in D}|H^\perp_{ji}|^2\ge\frac{\delta}{A} B_i
                                                        \quad(i\in E).
    \quad}                                                         \tag{5}
$$
* **末色报告。** 终时在后段。此时存在只用 $Z$ 的线性修正 $U_*=U+b^\top Z$，$g_i=\operatorname{Cov}_\tau(U_*,Z_i)$，满足
$$
 \boxed{\begin{gathered}
      |\mathbb E_\tau U|^2+\operatorname{Var}_\tau(b^\top Z)
                    +\sum_i |b_i|^2/w_i+t\sum_{i\in D}|g_i|^2\le C\delta,\\
       t\sum_{j\in D}|\operatorname{cum}_\tau(U_*,Z_j,Z_i)|^2
                                  \ge\delta B_i\qquad(i\in D).
 \end{gathered}}                                                     \tag{6}
$$
如前 $0/0=0$。在 (5) 的分支中只断言有正份额首达点，而且三阶门槛少一因子 $A$。原因是横向报告对普通桥没有衰减。

### 逐次试验

使用网格 $\Delta=t/(2l)$。初始 $D=S$，前段 $v_i=t$，后段 $v_i=t-w_i$，均只在 $D$ 上计。在每次决策时先检查实场，有任一位置越一就停止。否则从 $D$ 中删去
$$
 B_i<\frac1{R^2\sqrt A},\qquad
       |g_i|^2\ge\frac{\delta}{\sqrt A}B_i,\qquad w_i=t/2
$$
三种情形之一成立的所有位置。前段以 $U$ 计算，后段以 $U_*$ 计算，后段系数从零起，在只读 $i$ 时取 $b'_i=g_i$，其余不变。

前段在 $D$ 内寻找 $u_i<t$ 且
$$
                     t\sum_{j\in D}|H^\perp_{ji}|^2<\delta B_i/A
$$
的位置。若有，按预定次序取第一处读 $X_i$ 一格后重新决策。若没有，置 $E=\{i\in D:u_i<t\}$。若 $\sum_{i\in E}B_i\ge\epsilon d$，立即停止。其余情形将 $E$ 从 $D$ 删去，转入后段。

后段在 $D$ 内寻找
$$
      \sum_{j\in D}v_j|\operatorname{cum}_s(U_*,Z_j,Z_i)|^2<\delta B_i
$$
的位置。若有，同样读 $Z_i$ 一格再决策。没有即停止。实际读取至多 $3l|S|$ 格。

### 两段的费用

逐路 $L_s^\gamma/L_s$ 为非负鞅。故前段 $B_i$ 为鞅，两段合看为超鞅。后段每点最小累计精度正是 $w_i$，因为此处 $u_i=t$。沿[非全色报告 (1)](../overlap/axis.md#有全色部分的自适应报告)的密度计算，把终时精度写成
$$
        w_i I+(u_i-w_i)P_{a^\perp}
$$
即可。剩下的半正定惩罚作用在横向，路径上界中的转向权至多一。因此 $U^-,U^+$ 的后验协方差仍由 $\|\mu_\tau\|$ 加未保留步列的相应质量控制。这里抽取的是累计精度的最小值，无需两段中同时读过全部颜色。实际时间密度只增加了有界的逐点二次项，故在实场至多一时仍有
$$
          c\mu_s\{I_{i_1}^\gamma=i\}\le B_i(s)
                               \le \mu_s\{I_{i_1}^\gamma=i\}
$$
如[末次参数](../overlap/pass.md#自适应报告的分隔作用)。

若以 $\lambda_i$ 表当前实际在读的位置，前段占时费用满足
$$
 \mathbb E\int_{\rm 前}\sum_i\lambda_i B_i\,ds
        \le t\sum_i B_i(0)\le C A .
$$
确实可逐点先积分到终时，将前段的 $B_i(s)$ 以鞅性换成前段结束时的值。后段则由逐路指数权微分得到
$$
       \mathbb E\int_{\rm 后}\sum_i\lambda_i B_i\,ds\le \|\mu\| .
$$
取
$$
   P=\sum_{i\in D}v_i|g_i|^2,\qquad
   \mathcal E=|\mathbb E_s U|^2+
                       \operatorname{Var}_s(b^\top Z)+P ,
$$
前段 $b=0$。令 $J$ 为历次删点扣去的 $P$ 的合计。前段 $\mathcal E+J$ 的漂移率是 $t\sum_{j\in D}|H^\perp_{ji}|^2$，因为该段 $g_j$ 为鞅。后段由[线性反馈 (1)](../overlap/feedback.md#任意可预测速率)其漂移率恰为 $\sum_{j\in D}v_j|\operatorname{cum}_s(U_*,Z_j,Z_i)|^2$。进入后段时 $b=0,w=0$，两份定义相接。于是如[剩余剂量试验](../overlap/reserve.md#支付高二点处的删点)，在足够细网格上有
$$
  \mathbb E(\mathcal E_\tau+J_\tau)
                  +\mathbb E\sum_i |b_i(\tau)|^2/w_i(\tau)
                                       \le C\delta+o(1).
$$
最后一项用反馈的时间 Cauchy 及预测费用恒等式。固定图上各段后验矩的左端替换有总期望误差 $O_R(\sqrt\Delta)$，因信号有界、试验时长有确定上界、$b$ 解有界系数线性方程。实场越界概率趋零由每点累计精度至多 $t$ 得。

删除超强二点位置时 $v_i\ge t/2$，由 $J_\tau$ 控制，其被删除时的 $B_i$ 期望总和至多 $C d/\sqrt A$。低于 $1/(R^2\sqrt A)$ 的位置合计也至多为这个阶。进入后段时整批删去的 $E$ 至多付 $\epsilon d$。已读足 $w_i=t/2$ 而删去的，按后段占时费用及超鞅可选取样，终时 $B_i$ 的期望总和至多 $C/t$。因此所有删除位置的终时 $B_i$ 期望总和至多 $C d(\epsilon+A^{-1/2})$。

最后按[穿带质量的正底](../overlap/current.md#下界与概率)，预测平方小给两端后验协方差期望正底，四阶矩控制和出盒质量上界给 $\|\mu_\tau\|$ 有统一正概率不小。它的上界、删点损失及费用上界均由 Markov 得到，取足够大的统一常数仍可保留正概率。按停止规则和真首达占时比较便得 (4)–(6)。路径边缘界仍由 $\mathbb E\mu_\tau\le\mu$ 给出，热力学极限的取法与所引报告试验相同。

在 (6) 应用 (3) 时，可在同一后验用同一份冻结系数 $b$ 给其它输出颜色加同色的线性修正。没有对这些追加颜色另作新的报告或选择新的系数。
