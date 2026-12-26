# 从一个平均收缩恢复两份正平移

**条件定理，研究推导待复核。** 三维自由 XY 于 $\beta_\chi$ 假设 [W](../normalization.md) 与[二进压强前缀均值有界](../entropy/mean.md)。沿用[固定输入的锥模割线](focus.md)的 $H=P_u,\ p=P_v,\ Q=P_{y^2},\ G_t,\ V$。只要该文 (1) 或更一般的 (2) 在一份固定的 $\sqrt H$ 图核心 $\mathcal C\subset V$成立，便有**全阶磁矩共形**。

更精确地，给定这两份原假设，以下条件等价。

* 有某一个 $0<\theta<1$ 使[割线检验 (1)](focus.md#一个有限比值的检验)在固定的 $\sqrt H$ 图核心 $\mathcal C\subset V$成立。
* 有某个 $T>0$ 及一份 $[0,T]$ 上密度有严格正下界的概率，使[平均检验 (2)](focus.md#一个有限比值的检验)在同类空间成立。
* 在正紧 $p$ 段及有界 $Q$ 段的 $\operatorname{Dom}H^2$ 输入上有
$$
                    Q[Hv]-\Re\langle H^2v,Qv\rangle\le H[v].       \tag{1}
$$

前两条只测试每个固定向量的下极限，无须预置共同序列。第一条推出第二条以及第三条推出第一条，见[为什么是割线](focus.md#为什么是割线)。第三条给共形，见[恢复满射后的结论](onto.md)。下面由第二条证明第三条。这里没有证明二进压强条件或三个等价条件中的任何一个。

## 从固定元得到光面位移

由[正时极限](focus.md)已得强连续等距半群 $W_t$，它与真空、模推进、$p,k$、$G_r$ 及全部光面位移相容，在右楔 $\mathcal M$ 和反楔 $\mathcal M'$ 分别实现正规端同态 $\alpha_t,\alpha'_t$，并满足
$$
                   \int H[W_t v]\,d\mu(t)\le H[v] .
$$
采用[平均收缩引理](average.md)的归纳极限 $i_s,D_s$ 和确定算子 $\widetilde H$。记
$$
         \mathcal B=\{X\in\mathcal M:\alpha_t(X)=X\ (\forall t\ge0)\},
          \qquad
         \mathcal A=\bigvee_{r\in\mathbb R} e^{irp}\mathcal B e^{-irp}.
$$
由共同固定向量对 $H$ 的约化性及真空分离性，
$$
             e^{iaH}\mathcal A e^{-iaH}\subset\mathcal A
                                          \qquad(a\ge0).             \tag{2}
$$
证明同[正向平移保持固定代数](onto.md#正向平移保持固定代数)。每个 $\mathcal A$ 中的算子与全部 $W_t,W_t^*$ 交换。

以下验证
$$
                U_f=e^{-iP_f}\in\mathcal A
                    \qquad(f\text{ 连续，至多二次增长}).             \tag{3}
$$
对原来的 $X\in\mathcal M,\ Y\in\mathcal M'$，用
$$
       X^{(s)}i_l=i_l\alpha_{l-s}(X),\qquad
       Y^{(s)}i_l=i_l\alpha'_{l-s}(Y)\qquad(l\ge s)
$$
定义归纳极限算子。按[归纳极限中的固定元](onto.md#归纳极限中的固定元)，两族生成的代数对易，极限真空对二者都循环分离，第一份代数的 $D$ 共同固定元都是 $X_0^{(0)}$，$X_0\in\mathcal B$。该处的证明只将整数层换为实数层，利用 $D_t X^{(s)}D_{-t}=X^{(s+t)}$，第二族同理。$p,U_f$ 的逐层延拓记为 $\widetilde p,\widetilde U_f$。

对非负连续紧支 $f$ 和 $a,b>0,\ b\ge8\|f\|_\infty$，取[两整楔的交织收缩](../copy/implement.md#除掉平均及已有的位移) $X\in\mathcal M,\ Y\in\mathcal M'$。令 $C_s=i_s e^{i(bp-aH)}i_s^*$，则
$$
       C_s X^{(s)} C_s^*=\widetilde U_f Y^{(s)}i_s i_s^*,\qquad
       1-\Re\langle\Omega,Y\Omega\rangle\le C_f/(b\sqrt{ab}).
                                                                    \tag{4}
$$
因为等式在第 $s$ 层是原交织关系，在层外正交补上均为零。

取 $s=S_n+t$，其中 $S_n$ 为[独立步长之和](average.md#结论)，再将 $t$ 按 $[0,l]$ 均匀平均。固定 $l$，令 $n\to\infty$，由该文 (2)，在任意两槽的平均配对中可把 $C_s$ 换成 $C_\infty=e^{i(b\widetilde p-a\widetilde H)}$，同时将 $i_s i_s^*$ 换为恒等，误差趋零。这里两侧算子均有一致范数界，均方收敛足够。取 $X^{(s)},Y^{(s)}$ 平均的共同弱聚点，再令 $l\to\infty$ 取一次共同弱聚点。后一次得到的两算子由 $D$ 固定，因为任一固定正时间平移 $t\mapsto t+u$ 改变平均至多 $2u/l$。于是得到
$$
             C_\infty X_0^{(0)} C_\infty^*=\widetilde U_f Y_0^{(0)}
                        \quad(X_0\in\mathcal B,\ Y_0\in\mathcal M')
$$
以及 (4) 中 $Y_0$ 的同一真空界。对 $a\downarrow0,\ b=1/a$，以 $e^{ia\widetilde H}$ 共轭两侧，右端强趋 $\widetilde U_f$，因为 $Y_0^{(0)}$ 可在对侧循环向量上由真空界取得强极限。左端压到第零层在 $\mathcal A$ 内，故得 (3)。正负部分及紧支截断给一般剖面。这一步只使用压强条件下的交织算子，不假定能量单调。

## 从有限割线本身读出满射

对 $0<a=be^{-s}<b$，直接看
$$
        U_b(s)^*e^{-i(b-a)H}
                =e^{iQ/b}\,
                     e^{i(b-a)H}e^{-iQ/a}e^{-i(b-a)H}\in\mathcal A,
$$
因为 (2)、(3) 同时成立。取伴随，令 $b\downarrow0$，由 $U_b(s)\to U_s=G_{-s}W_s$ 强收敛得 $U_s\in\mathcal A$。故它与 $W_s W_s^*$ 交换。$G_{-s}$ 也与该投影交换，于是等距 $W_s$ 与其像投影交换，只能为满射。两半群都延为酉群。

归纳极限空间现在就是原空间，$i_0=1$，$D_s=W_s^*$，记 $H_\infty=\widetilde H$。于是 $e^{iaH_\infty}$ 是 $W_{S_n}^* e^{iaH}W_{S_n}$ 的确定均方强极限。特别
$$
       G_{-s}H_\infty G_s=e^{-2s}H_\infty,\qquad
       W_s^* H_\infty W_s=H_\infty .
$$
首式由逐步的相同等式及均方强收敛得到。$H_\infty\le H$，因为[平均预解式的变分式 (3)](average.md#预解式的变分余项)对全部卷积幂给 $(1+H_\infty)^{-1}\ge(1+H)^{-1}$。后者的逆序可直接用预解式对应的平方范数对偶变分式得到。

## 恢复两份平移

对 $a\ge0$，$e^{iaH_\infty}$ 将 $\mathcal M$ 共轭进自身。事实上每个 $W_s$ 此时都给楔自同构，可用两端向量上的均方强收敛取矩阵元平均。$H_\infty$ 与 $H$ 在 $W_s$ 的共同固定向量上相同，由[极限平移的固定部分](average.md#群不变性和零核)。故两份共轭在 $\mathcal B$ 的元素上真空作用相同，都在 $\mathcal M$ 中。由分离性和 $p$ 的交换，
$$
        e^{iaH_\infty} X e^{-iaH_\infty}
             = e^{iaH} X e^{-iaH}\quad(a\ge0,\ X\in\mathcal A).
                                                                    \tag{5}
$$

由于 $U_s=G_{-s}W_s\in\mathcal A$ 且 $U_s^* H_\infty U_s=e^{2s}H_\infty$，有
$$
        U_s^* e^{iaH_\infty}U_s e^{-iaH_\infty}
                          =e^{ia(e^{2s}-1)H_\infty}\in\mathcal A .
$$
这里用 (2)、(5)。取固定 $s>0$，再取伴随，知 $H_\infty$ 的整条酉群都在 $\mathcal A$。将该群用于 (5)，得 $H,H_\infty$ 强交换。于是在共同谱上 $H_{\rm r}=H-H_\infty\ge0$，(5) 又给 $e^{iaH_{\rm r}}\in\mathcal A'$。所以 $H_{\rm r}$ 与 $U_s$ 强交换，并且按 $G_{-s}(\cdot)G_s$ 与 $H,H_\infty$ 一同乘 $e^{-2s}$。于是
$$
               W_s^* H W_s=H_\infty+e^{-2s}H_{\rm r}
                       \ \le\ H\qquad(s\ge0).
                                                                    \tag{6}
$$

## 回到单侧曲率

(6) 给 $H[U_s v]\le e^{2s}H[v]$。又 $U_s=G_{-s}W_s$，$W_s$ 与 $Q$ 强交换，故 $Q[U_s v]=e^{-2s}Q[v]$。结合强连续性，$U_s v$ 在零点右侧按 $V$ 图范数趋于 $v$，因为图弱连续且范数上极限不增。[弱导数 (4)](focus.md#一个有限比值的检验)于是给所有 $v,Hv\in V$，
$$
          2s\Im L(Hv,v)+o(s)
           =2\Re\langle Hv,(U_s-1)v\rangle
                   \le H[U_s v]-H[v]\le(e^{2s}-1)H[v].
$$
在 (1) 的测试上，$Hv$ 仍有同一有界 $Q$ 支撑，由[余弦有限传播](../copy/window.md#热传播)作差商即得。此时 $\Im L(Hv,v)$ 正是 (1) 左端。取右导数即得 (1)，完成证明。
