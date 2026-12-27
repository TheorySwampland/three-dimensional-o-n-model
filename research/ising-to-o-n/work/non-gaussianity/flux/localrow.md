# 一个活动段内的远处变化在局部平方范数上收缩

**研究推导，待复核。** 取[同段选时](maximal.md)和[局部平方和](../forecast/scatter.md)的设定，$N=3,4$，$p=9/8$，不要求 W。固定 $0<\sigma<1/16$，在 $Q=Q_{R^B}$ 中用
$$
    \mathcal N_\sigma(v)=
       \sup_{z,\ l\ge1} l^{-\sigma}
             \Big(\sum_{x\in Q_l(z)\cap Q}|v_x|^2\Big)^{1/2}.
$$
这里 $z$ 可取任意格点。按任一方向读活动段，以下称起头为 $a$、末端为 $b$，时间先后按所选方向。以 $q_s$ 表预读至多 $m$ 个共同背景段、再扣活动段至 $s$ 的真实表。令
$$
    g_x=\sup_{s:I_s=x} k_{q_s}(x),\qquad
    k_q(x)=G_q(x,f)/q_x ,
$$
在活动段的迹 $V$ 上使用，其余点 $g_x=0$。对 $x\in V$ 取活动段内首次见到它的时刻 $s_x$。给定固定 $\eta>0$，令 $r=R^\eta$，
$$
    v_x=\int_{s_x<s<b,\ |I_s-x|_\infty\ge r}
                        |d_s k_{q_s}(x)|,\qquad
    n_x=\int_{s_x<s<b,\ |I_s-x|_\infty<r}
                        |d_s k_{q_s}(x)| .
$$
两项在迹外都取零。

## 同一个输入

给定 $M>0$，有 $c>0$ 不依赖 $m$，每个固定 $m$ 在整桥留于 $Q$ 时，除去概率 $O_m(R^{-M})$，所有这些选择同时满足
$$
   \boxed{\quad
         \mathcal N_\sigma(v)
             \le R^{-c/(m+1)}\mathcal N_\sigma(g)+R^{-M}.
            \quad}                                                 \tag{1}
$$
右侧只用同一活动段自身的逐处最大值。事实上按[导数界 (2)](maximal.md#一个活动区间)及实际时间总额逐处至多一，
$$
          v\le C \mathcal D g +C |Q| R^{-C_0}\mathbf1_V .
$$
这里 $\mathcal D$ 用本段及给定背景，门槛取 $R^{-C_0}$，$C_0$ 充分大。$x$ 在积分时已经见过。以下取一个测试胞 $E=Q_l(z)$。距离不超过 $l$ 的部分，输入只需 $Q_{2l}(z)$，由非负性和[整张矩阵的算子界](maximal.md#一个活动区间)，输出在 $E$ 中的二范数至多
$$
          C R^{-c_0/(m+1)} l^\sigma \mathcal N_\sigma(g).
$$
更大的距离每一档 $D$，输出和输入各只需有界个直径不超过 $D/10$ 的胞。在 $E$ 内取二范数至多一的任意测试，其局部范数也至多一。由[逐项最大核的两端界](../forecast/scatter.md#结论)得该档输出二范数至多 $C R^{-c_1/(m+1)}\mathcal N_\sigma(g)$，无需再乘 $l^\sigma$。合并各档，适当减小 $c$ 即得 (1)。

## 大值的局部责任

逐处有
$$
         g_x\le \mathbf1_{x\in V} k_{q_b}(x)+n_x+v_x .              \tag{2}
$$
若 $E$ 是实现 $\mathcal N_\sigma(g)$ 至少一半的胞，且
$\|\mathbf1_{E\cap V}k_{q_b}\|_2\le \frac18 l^\sigma\mathcal N_\sigma(g)$，
则除非 $\mathcal N_\sigma(g)\le 16 R^{-M}$，
$$
      \sum_{x\in E,\ n_x\ge g_x/4}g_x^2
                  \ge c' l^{2\sigma}\mathcal N_\sigma(g)^2 .       \tag{3}
$$
确实在 $n_x<g_x/4$ 的部分用 (2) 吸收，再用 (1) 控制 $v$。对大 $R$，该部分的二范数至多 $l^\sigma\mathcal N_\sigma(g)/3$。末端条件可在适用时用[共同恢复一座胞](../forecast/parcel.md#同胞结论)检验。这里 $n_x$ 计恢复中涉及 $x$ 本身的变化。未给出它的吸收界，也未把共同末表的胞界自动扩到任意大的 $E$。

## 去除最靠近观测点的变化

还可把近处责任限在一个真环带上。给定上述 $\eta,m$，取 $0<\eta'<\eta$ 充分小，$d=R^{\eta'}$。从 $s_x$ 开始，令 $D_s(x)$ 为本活动段已经看过且距 $x$ 至多 $d$ 的全部位置连一步邻域，含 $x$。用[单位长度钉集](../rise/pin.md#一批钉住的位置)的磁化
$$
           M_s(x)=M_{D_s(x)}^{q_s}(f),\qquad
           N_x=\int_{s_x<s<b,\ d<|I_s-x|_\infty<r}
                                    |d_s M_s(x)| .
$$
只计开停留内的连续变化。则存在非负向量 $v'$ 使
$$
    g_x\le C\big(\mathbf1_{x\in V}M_b(x)+N_x+v'_x\big),\qquad
    \mathcal N_\sigma(v')\le
                   R^{-c'/(m+1)}\mathcal N_\sigma(g)+R^{-M}.        \tag{4}
$$
迹外分量仍置零。事实上在每次 $I_s=x$ 时，$k_{q_s}(x)\le C M_s(x)$，用首步比较及钉集上盖即可。$M_s(x)$ 因加点只会向上跳，在 $|I_s-x|_\infty\le d$ 时导数为零。远于 $r$ 的导数按[无截断一访 (2)](../../../../phase-diagram/work/turn/pin.md#钉住一批点)只需把 (1) 的输入前的矩阵行 $x$ 换为所有距 $x$ 至多 $d+2$ 的已见位置及其固定错位之和，门槛距离改用 $r/2$。这些行逐个允许固定错位，且只在对应位置已经访问后才用。故 $v'$ 的局部范数比 (1) 上界至多多付 $C d^3$，因为将 $Q$ 稍放大后，平移不增全空间局部范数。预增误差预算，再取 $\eta'<c/(10(m+1))$，得到 (4)。端项由钉集边界和可按 $d+2$ 邻域对末表普通磁列求和控制。这里邻域卷积损失留在端项，尚未同时跨过全部中间环带。
