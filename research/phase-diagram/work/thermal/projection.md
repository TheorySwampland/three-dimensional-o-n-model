# 一般分量数下的定向圈和投影磁化

本页给[三分量分拆](directed.md)的条件版。三维最近邻零场偶周期图，体积 $V\to\infty$，$N\ge3$ 有限，$\beta_V\to\beta>0$，记 $m=m_*(\beta)$。以下为研究推导，待复核。

## 图的定义

将自旋写成 $s_i=(r_i\sigma_i,z_i)$，$z_i\in\mathbb R^{N-3}$，$r_i=\sqrt{1-|z_i|^2}$，$\sigma_i\in S^2$。先从实际 Gibbs 律抽取全部 $z$。给定它们，内三分量的作用为 $\sum_{ij}J_{ij}\sigma_i\cdot\sigma_j$，$J_{ij}=\beta_V r_i r_j$。用[定向展开](spinor.md#两种颜色和一枚箭的记号)抽边重数 $k_{ij}$、各点双射及独立圈色。这里给内三分量配分加的因子 $\exp\sum J_{ij}$ 随 $z$ 变动，**抽 $z$ 时不能加上它**。令 $T_i=r_i\sigma_i^1$，$Y_i=r_i\sigma_i^2$，$Z_i=r_i\sigma_i^3$，均是原自旋坐标。给定图和圈色后用原 Beta 后验抽 $\sigma_i^1$。

沿用入度 $n_i$、圈 $\gamma$ 的入箭数 $n_i(\gamma)$、总箭长 $\ell_\gamma$。改用
$$
    p_\gamma=\frac1V\sum_i r_i\frac{n_i(\gamma)}{n_i+2},\qquad
          R_V=\sqrt{(m^2-|\bar z|^2)_+},\qquad
          \bar z=V^{-1}\sum_i z_i .
$$
将 $(p_\gamma,\ell_\gamma/V)$ 按第一项递减排序，补零为无限表 $\mathcal P_V$。令 $\mathcal H_V$ 包含全部 $z_i$ 和全部 $k_{ij}$，不含双射及圈色。

## 条件分拆

当 $m>0$，对 $x\in[0,m]$ 且存在合适方向时，取单位向量 $e$ 使其前三分量为 $(x/m,0,0)$，定义
$$
       L(x)=2\beta\,\nu_e\left(T_0\sum_{j\sim0}r_j\right),          \tag{1}
$$
$\nu_e$ 为磁化向量为 $me$ 的纯态。余下方向任取，旋转对称保证定义良好。$N=3$ 只需 $x=m$，这时 $L(m)=12\beta m$。$m=0$ 时约定 $L(0)=0$。对 $N>3$ 函数连续，$L(0)=0$。

对任意逐坐标拓扑的有界连续测试 $F$，有
$$
 \boxed{\quad
   \mathbb E[F(\mathcal P_V)\mid\mathcal H_V]
      -\mathbb E_D F\big((R_V D_i,L(R_V) D_i)_{i\ge1}\big)
                                      \longrightarrow0\quad\text{于 }L^1 ,
             \qquad D\sim\mathrm{PD}(0,2).
       \quad}                                                       \tag{2}
$$
$D$ 的定义见[定向分拆 (1)](directed.md#结论)。特别，给定所有外分量和所有边重数后，对内三分量重新独立抽取点双射，两份读数的极限在给定投影磁化大小后条件独立。$R_V$ 的极限为 $m$ 乘以均匀方向在前三轴上的投影长度，$N>3$ 时后者平方为 $\operatorname{Beta}(3/2,(N-3)/2)$。还成立
$$
                         3x\le L(x)\le12\beta x .                   \tag{3}
$$

## 圈色与双射

只看第一列。给 $\mathcal H_V$ 中任选的实随机变量 $W_V$，$|W_V|\le1$，考察 $(W_V,\bar z,(p_i)_{i\ge1})$ 的联合极限。设 $S=\sum\varepsilon_\gamma p_\gamma$。由后验 $S-\bar T$ 在二阶范数中为 $O(V^{-1/2})$，故在任一极限中
$$
    (\bar z,S)\overset{\rm law}=m(e_{4:N},e_1),
              \qquad e\text{ 在 }S^{N-1}\text{ 上均匀}.            \tag{4}
$$
这是[全盒磁化方向](../../../ising-to-o-n/work/phase-diagram/loop.md#局部与整盒的磁化方向)的直接应用。$m=0$ 时已经得到 $\mathbb E\sum p_\gamma^2\to0$。下设 $m>0$。令 $a=\nu_{\mathbf e_1}(T_0^2-Y_0^2)\ge m^4>0$，正性见[球谐下界](../../../ising-to-o-n/work/phase-diagram/loop.md#两个读数的大小)。相应的经验二阶式为
$$
     V^{-1}\sum_i T_i^2-\frac{1-a}{N}-\frac a{m^2}\bar T^2\to0
                                                   \quad\text{于 }L^2 .
$$
在[两圈的相遇](directed.md#由经验球谐读两条圈的相遇)及[单圈的两个弧](directed.md#一条圈内的两个弧)的证明中作如下替换。

* 各点 $T_i^2$ 的后验均值是该处公式 (2) 右边乘 $r_i^2$。
* 到达 $i$ 的每箭弧长为 $w_e=r_i/[V(n_i+2)]$。翻转圈色用 $Y_i+\mathrm iZ_i$，单点恰多 $r_i$，所以双标记权仍为 $2w_e w_f$。
* 相遇型 $D(A,B)$、圆平方上的测度 $\omega_\gamma$ 和同点有序两箭的换接权均在 $i$ 的项多乘 $r_i^2$。测度边缘仍受离散弧长控制，因为 $0\le r_i\le1$。

于是该页 (5)、(6)、(8) 均照旧成立。换接操作保持 $z,k$ 不变，所以在详细平衡的测试中可加入 $W_V,\bar z$ 的任意有界连续因子。由该页 (9)、(10) 及其后的论证，在任一极限中，给定 $W,\bar z$ 和 $u=\sum p_i$ 后，表的条件律为 $uD$。$u=0$ 时自动成立。

由 (4)，条件于 $\bar z$ 的 $S$ 极限均匀于 $[-R,R]$，$R=\sqrt{m^2-|\bar z|^2}$。独立圈色表示照旧传至极限，故 $u\le R$ 几乎必然。又
$$
       \mathbb E R^2/3=\mathbb E S^2
              =\mathbb E\sum p_i^2=\mathbb E u^2/3 .
$$
所以 $u=R$ 几乎必然。特别在任一联合极限中给定 $W,\bar z$ 的第一列律恰为 $RD$。

## 真箭长

记 $U=2\beta_V V^{-1}\sum_i T_i\sum_{j\sim i}r_j$。在[随机选箭 (1)](spinor.md#只读一份副本的一根随机箭)中条件于 $z$ 取全一权，先对选箭平均而保留圈色和后验，得到
$$
         \mathbb E\left(\sum_\gamma\varepsilon_\gamma
                          \ell_\gamma/V-U\right)^2\le C/V .        \tag{5}
$$
由[全盒经验态](../../../ising-to-o-n/work/phase-diagram/loop.md#局部与整盒的磁化方向)，$(\bar z,\bar T,U)$ 的极限为
$$
          \left(me_{4:N},me_1,\,
             2\beta\nu_e(T_0\textstyle\sum_{j\sim0}r_j)\right).
$$
对 $R>0$，第三项等于 $(me_1/R)L(R)$，因为内三分量的期望向量平行于 $e$ 在这三维的投影。$R=0$ 时第三项为零。$m=0$ 时同理为零，(5) 直接给出 $\mathbb E\sum(\ell_\gamma/V)^2\to0$。

说明 (3)。在有限图加沿 $e$ 的正场 $h$，条件于 $z$，内三分量的场沿第一轴，强度 $hr_i x/m\ge0$。故 $\mathbb E(T_0\mid z)\ge0$，例如展开所有耦合及场的幂次。先取体极限再沿该轴撤场，由 $r_j\le1$ 得 $0\le L(x)\le12\beta x$。从而 $g(x)=L(x)/x$ 在 $x>0$ 有界，零处可置零。若 $m>0$ 则 $R>0$ 几乎必然。于是由 (5) 及 $S-\bar T\to0$，
$$
       \mathbb E\sum_\gamma
            \left(\ell_\gamma/V-g(R_V)p_\gamma\right)^2\to0 .       \tag{6}
$$
确实先把 (5) 中的 $U$ 换成 $g(R_V)S$，再平均独立圈色。有限图逐圈 $\ell_\gamma/V\ge3p_\gamma$，故 $L(R)\ge3R$ 几乎必然。利用 $R$ 的支撑和连续性即得 (3)。

这就确定了任一联合子列极限中给定 $W,\bar z$ 的两列表。最后在 (2) 中选择 $W_V$ 为该式左边之差的符号，依次对各收敛子列使用联合极限即得 $L^1$ 结论。所需的紧性来自 $\sum p_\gamma\le1$ 和 $\sum\ell_\gamma=2\sum k_{ij}$，后者除以 $V$ 有一致二阶矩，由给定 $z$ 后将耦合放大 $e^{1/V}$ 的配分比即可见。
