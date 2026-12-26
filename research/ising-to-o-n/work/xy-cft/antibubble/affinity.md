# 交点的四条分支与两种删圈记录的亲和度

**有限图推导，待复核。** 取有限连通铁磁 XY 图，纵场 $h\ge0$ 非零。记 $m_i=\langle z_i\rangle_h,\ U_i=\langle z_i^2\rangle_h$。沿用[交点的两次配对](../conductance/contact.md#交点上的两次配对)的双份图，实际配对在差方向 $D$，不在场端配对。$A$ 是另一方向。点 $x$ 固定，按
$$
      S_x=\sum_{\gamma\ne\eta} R_{\gamma,x}R_{\eta,x}
$$
选一处标记，期望 $U_x^2>0$。这里 $\gamma,\eta$ 是有序的不同开迹，在每条上各按接合的单纯形份额取一段。所标的两段拆开后，有四条至场端的分支。令 $T_i$ 为这四条分支在 $i\ne x$ 的总份额，$\mathbb E_x$ 表上述标记律除以 $U_x^2$。

## 从有场开迹到自由幽灵点

把全部场边接到共同的自由点 $g$，在增广零场图置 $P=2x-2g$。先对第二份物理流共轭，从而开迹方向 $D$ 成为两份的和方向，$A$ 为差方向。取物理荷 $P,P$，在 $x$ 加四枚正外腿，在 $g$ 加四枚负外腿。对 $D$ 在每点均匀配对，包含 $g$，得到四条 $x\to g$ 开迹。按[绝对时间](../separated/erasure.md#双副本的时间衰减与背景电荷的随机构造)抽接合份额。记 $\widetilde T_i$ 为它们在 $i$ 的总份额。这个试验下可将 $\mathbb E_x$ 的分支实现为四条开迹**各自第一次到达 $g$ 以前**的部分。特别有
$$
 \boxed{\quad
   0\le T_i\le\widetilde T_i,\qquad
     \mathbb E_x(\widetilde T_i-T_i)
       \le \frac{\langle z_x^2 z_i\rangle_h^2}{U_x^2}
       \le m_i^2\qquad (i\ne x,g).
 \quad}                                                            \tag{1}
$$

事实上在 $x$ 的两枚标记处作[不同开迹的换向](../../large-charge/ghost.md#边界定向和跨副本标记)，使四条分支在 $D$ 中都从 $x$ 出发而不动 $A$。两处各自占用的接合在 $x$ 被拆开，$A$ 的外荷仍为零。若 $x$ 原有 $d$ 个接合，原单纯形中两段份额的乘积均值为 $1/[(d+1)(d+2)]$，刚好抵消加入四腿的配对分母。标号和方向的计数见[四腿拆法](../conductance/contact.md#二次谐波的场强导数)。也可直接按该处的 $\cos 4\delta_x$ 插入，取正、负号中的正号并在共轭后的两份积分读 $z_x^2$。所有其它位置的配对和份额原样保留。只读四条分支的总时间时，四枚根腿的置换不改变结果。

有场图改成自由 $g$ 时，$D$ 在 $g$ 的净入量必为四，$A$ 在 $g$ 平衡，因而加上所列负腿后可独立均匀补配。每条根迹首次到达 $g$ 以后，只可继续若干条原来未选的场端间开迹，直到一枚负外腿。全部续段互不重用，因此时间差至多是其它开迹的总份额。按三条不同开迹的换向在 $x,x,i$ 分别标记，所得未归一一阶矩是 $\langle z_x^2 z_i\rangle_h^2$。最后用[同汇点次乘 (2)](../../switch/visit/bridge.md#软二矩)。这一步控制的是 $g$ 处**补配以后的续段**，无须假定总场腿很少。

## 两种记录

取 $v_i\ge0$，$v_x=v_g=0$。按[双份删圈钟 (1)](../separated/erasure.md#删圈与改变初始荷)取速率 $v$。初始振幅全一，初始背景取 $0,P,-P$，得到截至时刻一的三种记录律 $\mathbb P_0,\mathbb P_+,\mathbb P_-$。记录含每次的根、时间、步列、辅助方向 $A$ 和实际份额。写
$$
         \mathcal H(v)=\int\sqrt{d\mathbb P_+\,d\mathbb P_-}.
$$
同一份记录给出同一终振幅 $p$，但剩余背景可不同。则
$$
 \begin{aligned}
   \mathbb E_x e^{-\sum_i v_i\widetilde T_i}
         &=\int p_x^4p_g^4\sqrt{d\mathbb P_+\,d\mathbb P_-},\\
   \boxed{\quad
       \mathbb E_x e^{-\sum_i v_i T_i}
             \le \mathcal H(v)+\sum_i v_i m_i^2 .
   \quad}                                                          \tag{2}
 \end{aligned}
$$
以 $Z_p(B)$ 记未归一带荷积分，在零初始背景的记录上置
$R_B=Z_p(Q+B)/Z_p(Q)$，其中 $Q$ 为终背景。由所引删圈钟 (2)，
$$
           d\mathbb P_\pm/d\mathbb P_0=R_{\pm P}^2/U_x^2 .
$$
在记录后另开四条所需的迹。因为加在 $D$ 上的是 $2P$，在 $A$ 上不加荷，剩余两份物理荷为 $Q+P,-Q+P$。因此全部质量相对余配分是 $p_x^4p_g^4 R_P R_{-P}$，振幅幂来自外腿。先读这四条再按新状态删圈，等待因子只差 $\exp(-\sum v_i\widetilde T_i)$，这就是所引多迹版交换。除以 $U_x^2$ 得第一式。用 $p_x,p_g\le1$、指数在非负半轴的 Lipschitz 界和 (1) 即得第二式。

## 原格小窗

在三维临界图假设[非零全格距磁极限](../normalization.md)。全格齐次正场 $m=M(h)\asymp a_s$，$\mathcal X_r=r^3a_r^2$。在有限图用 $l\le s$，$v$ 支于 $Q_l(x)\setminus\{x\}$ 且至多 $C_0/\mathcal X_l$，仍取 $v_g=0$。只要 $m_i\le C m$，就有
$$
 \boxed{\quad
   \mathbb P_x\Big\{\sum_{i\in Q_l(x)\setminus\{x\}}T_i
                    \le t\mathcal X_l\Big\}
       \le e^{C_0t}\left[\mathcal H(v)
                 +C' C_0 a_s^2/a_l^2\right] .
 \quad}                                                            \tag{3}
$$
这里 $\mathbb P_x$ 对应 $\mathbb E_x$，$C'$ 不依赖 $C_0$。有限自由图可直接用增边比较磁化，等边环面可先对固定场取[正场热力学极限](../conductance/frequency.md#扣除场端的电阻)。对任意一列 $s\to\infty$，若能为每个 $\epsilon>0$ 选固定 $\rho,C_0>0$ 和满足上述条件的速率，$l=\lfloor\rho s\rfloor$，使右侧方括号在先送体积再送尺度时的上极限不超过 $\epsilon$，则四臂中最长者在 $s$ 盒内的时间除以 $\mathcal X_s$ 有一致紧的倒数。因为 $\mathcal X_l/\mathcal X_s$ 对固定 $\rho$ 有正下界，且四条中最长者至少是总量的四分之一。

这还须从所披露的记录区分两种相反背景，且只检验最长分支。[两条粗盒开迹](../conductance/block.md#回到真正的相遇点)中的第二长者还需要进一步估计。
