# 一次离散收缩后余下的周期能量

**条件定理，研究推导待复核。** 取[平均谱紧性](mean.md)的 W、二进压强前缀均值有界和角向一次项的自伴核心。仍记 $H=P_u,\ H_t=Z_t H Z_{-t}$。若[一次能量平均](barycenter.md#三个输入的推导)采用的概率测度 $\sigma$ 的支撑只生成离散闭子群 $l\mathbb Z$，$l>0$，则下述结论保留。即假设
$$
                   \int H_t[v]\,d\sigma(t)\le H[v]
                         \quad(v\in\operatorname{Dom}\sqrt H).
                                                                    \tag{1}
$$
特别可仅要求某一个非零时刻上 $H_t\le H$，时刻的符号任意。

## 保留整个群对余项的作用

有强交换的非负生成元 $D,E$，满足
$$
 \boxed{\qquad
       H=D+E,\quad D_{t+l}=D_t,\quad
       H_t=D_t+e^{-2t}E,\qquad D_t=Z_t D Z_{-t}.
       \qquad}                                                       \tag{2}
$$
两项各给正时右楔内移。$E$ 与所有光面位移、$p,k$ 及 $L$ 强交换，$e^{itL}=G_t Z_t$ 用[两份正平移](remainder.md#在固定代数内产生伸缩)的记号。注意 $D$ 在这里只对一份离散群不变。

改用 $\mathcal F=\ker(Z_l-1)$，$\mathcal A=\bigvee_s e^{isp}\mathcal M^{Z_l}e^{-isp}$，用[一次平均的预解式证明](barycenter.md#三个输入的推导)得到 $\mathcal F$ 约化 $H$，及[平均谱紧性 (2)](mean.md#三个输入)。由卷积的 Cesàro 平均，非平凡的 $l\mathbb Z$ 特征都消失。因此该页证明中平均 $Z_t X_n Z_{-t}$ 的真空向量仍收敛至 $\mathcal F$ 投影。其余论证给 $U_f,e^{isL}\in\mathcal A$ 于全部实 $s$。$H_t$ 的正时作用与 $H$ 在 $\mathcal A$ 上相同，这里只取 $t\in l\mathbb Z$。

对某个非零整数 $m$，$\sigma(\{ml\})>0$，故 $H_{ml}\le C H$。于是[几何级数 (3)](mean.md#正时间差的几何级数)用于正步长 $|m|l$，得到 $e^{irH_{n|m|l}}$ 的正时间强极限。对任一固定 $j\in\{0,\ldots,|m|-1\}$，同一公式中用 $t=jl$ 给
$$
   \big\|(e^{irH_{n|m|l+jl}}-e^{irH_{n|m|l}})\xi\big\|
      =\big\|(W_{jl}(e^{-2n|m|l}r)-1)\xi\big\|\longrightarrow0 .
$$
故整个 $H_{nl}$ 有强预解极限 $D$。这里仅对离散时间使用该页 (3)。$D$ 与 $Z_l$ 强交换，仍有 $G_t D G_{-t}=e^{2t}D$。$D$ 的正向作用在 $\mathcal A$ 上与 $H$ 相同。取 $e^{ilL}\in\mathcal A$ 作共轭比较，因 $e^{ilL}D e^{-ilL}=e^{2l}D$，便得 $D$ 的酉群在 $\mathcal A$ 内，且与 $H$ 强交换。

共同谱中的 $E=H-D$ 有酉群在 $\mathcal A'$，因此与 $e^{itL}$ 在一切实时间交换。它在 $G_t$ 下有物理权，从而 $Z_t E Z_{-t}=e^{-2t}E$，给 (2)。依次取所有负整数倍 $t=-nl$，由 $D+e^{2nl}E\ge0$ 得 $E\ge0$。余项的正向包含再用[相减引理](../action/order.md#相减)。这里的 $D$ 是周期族的起点，不主张 $D_t$ 彼此交换。

## 回到质量空间

为得到[磁热轨道上的周期消去](periodic.md)，另要求 $b$ 在 $\mathcal D$ 上有算子表示，$Z_t$ 双向保持 $\operatorname{Dom}\sqrt H$，在紧时间段图范数一致有界。一个充分条件为[弱交换子的有限相对界](../weakform/operator.md#两个结论)及[物理能量估计](../weakform/energy.md)。由楔推进的齐性，图界的低阶项可缩掉，即在 $|t|\le l$ 有 $H_t\le C H$。将这个不等式用 $Z_{nl}$ 共轭得
$$
            D_t+e^{-2(nl+t)}E\le C(D+e^{-2nl}E).
$$
在共同的 $E$ 有界谱段上送 $n\to\infty$，再以 $E$ 截断穷竭。因 $E$ 与 $D,D_t$ 各自强交换，得 $D_t\le CD$。对 $-t$ 同样处理再共轭回去，得到
$$
                      C^{-1}D\le D_t\le CD
                                  \qquad(t\in\mathbb R),            \tag{3}
$$
最后用周期性。这一步没有给 $H_t$ 同样的全时间界。

按[分裂的质量表示](../weakform/active.md#质量空间的两份伸缩)，用 $pD=k^2/4+A_0,\ pE=B_0$ 定义质量重数空间上的非负生成元 $A_0,B_0$，只在本页和[续页](periodic.md)用此字母，$B_0$ 不指算子笔。得
$$
   \mathsf M^2/4=A_0+B_0,\qquad
    Z_t B_0 Z_{-t}=e^{-2t}B_0,\qquad
       C^{-1}A_0\le Z_t A_0 Z_{-t}\le C A_0 .
$$
最后一句让 (3) 中 $k$ 的波包收向零即可。$A_0,B_0$ 强交换，$B_0$ 与 $R$ 强交换。$A_0$ 的 $Z$ 轨道有周期 $l$。以下仍需上述紧时间段图条件，尚未仅凭单次收缩推出全部结论。
