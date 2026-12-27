# 以任意固定表的实际响应作单位的多步报告

**研究推导，待复核。** 沿用[单根报告](reach.md#记号与结论)的三维最近邻零场单位球面，固定有限整数 $N\ge3$，在[偶周期磁化率端点](../../continuity/endpoint.md)先取原温度的周期热力学极限 $\pi$。设 W，$r\to\infty$ 为 $3/2<\rho<2$ 的宽二荷纪录。在固定倍数盒 $I$ 内取 $n=r^3,\ S_i=z_i/\sqrt{g_r},\ K_{ij}=\pi[S_i\bar S_j]$。窗按格点直接求和。这里把[多步报告](../duplicate/persist.md#结论)与[单步调权](unbalanced.md#只调内端)合用，从而无需在未加权的内盒上控制按实际响应归一后的整张高荷表。

## 两种窗列

固定 $p\ge1$，取 $p$ 枚正荷标签 $V_l=S(W_l)$，$W_l\ge0$，非零且支撑有限，允许重合及支在 $I$ 外。写
$$
 A(f)=\pi\left[\prod_{l=1}^p V_l\ \bar S(f)^p\right],\qquad
   a_i(h)=\frac{\pi[\prod_l V_l\ \bar S(h)^{p-1}\bar S_i]}{A(h)} .
$$
$A$ 也表示对称极化。给定一份非零非负的基准窗 $h$，支在 $I$ 内。取两份非负测试 $f_1,f_2$，都满足 $f_l\le C h,\ n\|f_l\|_2^2\le C$。在 $I$ 内取有界非负权 $c_i^+,c_i^-$，以相同符号表示对角阵。令
$$
  \Gamma=I_{\rm mat}+(c^+ K c^-+c^- K c^+)/(2n),\qquad
  T=I_{\rm mat}-c^+\Gamma^{-1} c^- K/(2n).
$$
若对某个固定 $c>0$ 有
$$
      \Gamma\succeq c I_{\rm mat},\qquad
           \frac1n\sum_i (c_i^+ a_i(h))^2\le C ,
$$
则
$$
    \boxed{\qquad
         \liminf \frac{A((T f_1)^j,(T f_2)^{p-j})}{A(h)}
                         \ge0\qquad(0\le j\le p).
             \qquad}                                                \tag{1}
$$
第二个假设只看最高表的一枚边缘。$A(h)$ 可任意小。

证明时给 $I$ 中的格点列换成
$$
         (-\mathrm i c_i^-\! S_i,-\mathrm i c_i^+\!\bar S_i)/\sqrt n .
$$
另取每份测试 $-\mathrm i\bar S(f_l)$ 除以 $\sqrt n$ 后各列出 $n$ 份相同坐标。可把这批坐标安放在扩大的固定盒内，用零坐标补齐。得到新列 $U$。测试读数只须在其复制坐标上用系数 $1/\sqrt n$ 求和。整个变换的算子范数有统一上界，所有新坐标都是原稳定标号的非负组合，故保留[实锥](boost.md#实锥)。新列的固定正阶 Wick 期望张量在 Hilbert–Schmidt 范数趋零，由[原磁列](../fock/cumulant.md#结论)经有界线性变换得到。初始协方差满足[含平方和误差的界](../forecast/weight.md#结论)，因为只有有界倍的原磁阵和涉及复制坐标的有限秩块，后者算子范数有界。

对 $F=(-\mathrm i)^p\prod_l V_l/A(h)$，插入后至 $p$ 阶的 Wick 期望仅 $p$ 阶可以非零，且只用负荷坐标。对任意 $u\ge0$，
$$
                 A(u)/A(h)\le C_p\left(\sum_i a_i(h) u_i\right)^p .
$$
这是[共同正表的边缘积上界 (5)](../duplicate/layer.md#两种同时有界的边缘)，只用[单枚标签交换](../../xy-cft/endpoint/groups.md#只指定一枚时)，故所有分量适用。可给 $h$ 添加小正背景后取限。对 $U$ 的非负单位列同向收缩，原位置部分用假设及 Cauchy，复制部分用 $\sum_i a_i(h) f_l(i)\le C$。这就给出[共同位移](../duplicate/translate.md#结论)所需的有限方向界。

以原位置两坐标之差除以 $\sqrt2$ 作报告信号，复制坐标均不测。逐记录的稳定性仍由原格点上的[不对称双荷报告](unbalanced.md#允许两根轴的复报告)保证，权中允许零值。参考协方差是上式的 $\Gamma$。现在完全按[多步报告的记录选取](../duplicate/persist.md#选择记录)对 $U$ 作有限次短步，末端测试取复制坐标。其拉回列在负荷上给出的实际窗仍是 $Tf_l$，因为测试与信号的互配用 $c^-K f_l/\sqrt{2n}$，补回负荷那一侧用 $c^+/\sqrt{2n}$。故得 (1)。若所取一份测试为零，含它的项直接为零，另一份可重复。

## 在有限个壳上选同一组辅助权

取 $F_0=\sum_{a=1}^k f_a$，其中各 $f_a$ 为任意给定的非负测试，$n\|f_a\|_2^2\lesssim1$。选互离的格点盒或球 $B_l\subset I$，个数固定，$N_l=|B_l|\asymp n$。设这些位置上
$$
                    K(i,F_0)\asymp 1,\qquad e_i\asymp1 .
$$
$e_i$ 是任意给定正权。这里及下文的比较常数均可依赖本次有限配置。则有各支在 $B_l$ 上的正窗 $P_l$，写 $P=\sum_l P_l,\ h=F_0+P$，满足
$$
 \boxed{\begin{gathered}
      \sum_{i\in B_l} e_i P_i=1,\qquad e_i P_i\le 2/N_l,\qquad
                    nP_i a_i(h)\lesssim1,\\
                         A(h)\lesssim A(F_0).
       \end{gathered}}                                             \tag{2}
$$
特别，(1) 可对任意 $c^+\le C n\operatorname{diag}(P)$ 及有界 $c^-$ 应用，只须检验报告正底，误差可改用 $A(F_0)$ 作单位。

对每份权加所列归一化约束，极小化
$$
         \log A(F_0+P)-2p\sum_l\frac1{N_l}
                                      \sum_{i\in B_l}\log P_i .
$$
因 $A(F_0)>0$，可取内部极小点。第 $l$ 块的乘子方程是
$pP_i a_i(h)+\lambda_l e_iP_i=2p/N_l$。各块第一项之和非负且总和至多 $p$，故 $\lambda_l\ge p$，得到前三项。

最后一项先另用一份小剂量报告。取 $c_i^+=\sqrt\gamma n P_i,\ c_i^-=\sqrt\gamma$ 于辅助球并集，区外均零。由 $K/n$ 在 $I$ 上的行和有界，固定充分小的 $\gamma>0$ 使 $\Gamma\succeq I_{\rm mat}/2$。如[单步估计 (3)](unbalanced.md#只调内端)，
$$
                  B=(I_{\rm mat}-T)F_0\asymp\gamma P,\qquad
                  J=T^{-1}B\asymp\gamma P .
$$
具体地，$\Gamma^{-1}-I_{\rm mat}$ 的最大行绝对和是 $O(\gamma)$，为第一式所需。$I_{\rm mat}-T$ 在以 $P$ 为单位的加权最大模范数中也是 $O(\gamma)$，给出第二式。将 (1) 用于 $F_0,J$，因 $F_0=TF_0+TJ,\ F_0+B=TF_0+2TJ$，
$$
             2^p A(F_0)\ge A(F_0+B)-o(A(h))
                         \ge (c_*^p-o(1)) A(h)
$$
其中 $c_*>0$ 只看固定配置及剂量。最后一步用原表各位置系数非负。证毕。
