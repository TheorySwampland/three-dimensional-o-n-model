# 宽度任意的格点模板

**条件定理，研究推导待复核。** 取[固定格步基准](ratio.md)的假设与记号。每个立方类型分别有一枚 $U$ 及其反足系数 $w(n)$，约定在有限个小整数上也赋正值。取 $U_R$ 为该文所用固定坐标宽度 $R$ 的六对格点，**支撑可随格距改变**。则
$$
                       \lambda_{U_R} w(R)\longrightarrow 1 .
                                                                   \tag{1}
$$
格距 $a$，$n=\operatorname{round}(1/a)$。只要 $R\to\infty$ 且 $R/n\to0$，
$$
          \boxed{\qquad -a^{-3}\frac{w(R)}{w(n)} U_R
                                         \longrightarrow T(A).\qquad}
                                                                   \tag{2}
$$
有任意多槽分离核及位置差商，每槽可以有自己的宽度和类型。有单个应力与任意重叠磁窗的接触及 Ward 等式。若 $R$ 只要求大于固定门槛，允许停在有限整数，则用 $1/\lambda_{U_R}$ 代 $w(R)$ 有同一结论。无需指定 $R$ 相对于网格细化的发散速率。尚未消去 (2) 中两端的慢变比。

## 模板的一致比较

以下先允许任意实有界模板 $X$，支在 $Q_r$，$r$ 大于基准 $U$ 的初始半径。仍要求内部单态，且为相同的无迹二立方类型与极化。用同一个 $r$ 起算[预测量 $N_n$](gap.md#有限格点上的统一形式)。有 $K_0,C,\eta>0$，当 $n\ge t\ge K_0 r$ 时
$$
 \begin{aligned}
        |\lambda_X w(t)-\ell_t(X)|
                             &\le C\omega(t/r) N_t(X),\\
        N_n(X-\lambda_X U)&\le C(t/n)^\eta N_t(X).
 \end{aligned}                                                      \tag{3}
$$
确实按[消去基准的迭代 (5)](ratio.md#消去一份模板后的幂降)，
$$
     D_t=X-\ell_t(X)U/w(t),\qquad N_t(D_t)\le C N_t(X).
$$
从 $t$ 起沿二幂迭代，倍间仍用该文 (5)。每倍收缩因子为 $q<1$ 且小于 $w(2t)/w(t)$ 的统一下界，故可取 $\eta=-\log_2 q$。在 $t$ 与 $n$ 各用一次该文的尾和界就得 (3)。常数对 $r,t,n,X$ 全部一致。$\lambda_X$ 总是对这份有限支撑的 $X$ 先定义的线性泛函。

特别地，若一族 $X_R$ 可用 $r=c R$ 起算，$c$ 固定正整数，满足
$$
     \limsup_{R\to\infty}N_{Kr}(X_R)\le C_1,\qquad
     \lim_{K\to\infty}\limsup_{R\to\infty}|\ell_{Kr}(X_R)-b_R|=0,      \tag{4}
$$
其中第一式对任一固定大整数 $K$ 成立，$C_1$ 不依赖 $K$，$b_R$ 有界，则
$$
  \begin{split}
       \lambda_{X_R} w(R)-b_R&\longrightarrow0,\\
       N_n(X_R-\lambda_{X_R}U)&\le C (R/n)^\eta
                                \qquad(n\ge C_2R,\ R\text{ 充分大}).
  \end{split}                                                       \tag{5}
$$
第一式用 (3) 后按 $R$ 再 $K$ 的顺序取极限，固定 $K$ 时 $w(Kr)/w(R)\to1$。第二式只用一个足够大的固定 $K$，令 $t=Kr$。由[基准的起点 (3)](ratio.md#一枚基准)及其证明，$X_R=U_R$ 满足 (4)，$c=16,b_R=1$，故有 (1)。

取任一固定 $u>0$，在 $k=\lfloor un\rfloor$ 处由 (5) 第二式有
$$
    \frac{n^3 w(R)}{w(n)}m_k(X_R-\lambda_{X_R} U)
       \le C_u \frac{w(R)}{w(n)}(R/n)^\eta\longrightarrow0 .
$$
慢变比只须取小于 $\eta$ 的 Potter 幂。故含 $-a^{-3}w(R) X_R/w(n)$ 的分离核中可直接换成 $b_R T(A)$，误差趋零。多槽和差商用[混合分离核与取商](tower.md#分离核与取商)。此即 (2) 的分离结论，也给 (4) 的一般版本。

## 移动的磁点对

设 $|x_R|_\infty,|y_R|_\infty\le R$，$|x_R-y_R|\ge c_0 R$。令 $g$ 遍历全立方群 $\mathcal G$，$d_\tau=2,3$ 分别为对角差、面元剪切的维数。对这两类的任一非零极化 $A$，用实正交矩阵元投影
$$
          P_A F=\frac{d_\tau}{|\mathcal G|(A:A)}
                    \sum_{g\in\mathcal G}(A:g A g^t)\, gF .
$$
内部单态的 $P_A F$ 是上述类型的 $A$ 分量。取
$$
     X_R= R^{-3} z(1/R)^2 P_A(s_{x_R}\cdot s_{y_R}),\qquad
                     d_R=(x_R-y_R)/R .
$$
则有 (4)，其中
$$
               b_R=\frac{16\pi B}{3\Delta}
                     |d_R|^{3-2\Delta}
                      \frac{A:\widehat d_R\widehat d_R^t}{A:A}.
                                                                   \tag{6}
$$
$\ell$ 可先对[原有两枚极化](fixed.md#两个测试)使用，任意极化按立方像的线性组合解释。[三点公式](meter.md#单枚投影)也允许为给定 $A$ 取一个不落在二次锥上的整向量 $v$。

证明只须沿任一位置比例收敛列。格距 $1/R$ 下，在半径四的球内取这一对磁点的投影。径向范数有统一界，因两点有正间隔，反演遇到球心时可先挪开再取极限，或直接用平面反射换图。其能量低于三的投影为零，见[立方型的低能排除](energy.md#一圈的立方型)。其三次投影为 $-b T(A)$，$b$ 取 (6) 的极限。确实按[任意两点的矩阵元 (4)](diagonal.md#不用紧谱的分离极限)，点积给因子二，$P_A$ 在自旋二上恰取到 $\mathbb R A$ 的正交投影。再用 $W=-8\pi B\,T/(3\Delta)$ 即得 (6)。不要求两点关于中心反足。

于是按[基准起点](ratio.md#一枚基准)的同一证明，取 $r=16R$，由正边界的一臂界得 $r^3m_r(X_R)\le C$，连续径向界给 $2r\le h\le Kr$ 的 $h^3t_h(X_R)\le C$，常数不随固定 $K$ 改变，只须先送 $R$。取[单镜传递 (11)](../screen/crossbox.md#任意幂的传递)即可得 (4) 的第一式。第二式是刚求出的三次投影和反足三点定标。故 (5) 对全部这些磁点对一致。有限个这样的点对作一致有界权重的线性组合亦然。

## 最内壳和重叠磁窗

证明 (2) 的接触结论，同时涵盖 (6) 的各模板。固定
$$
       \Delta<\Delta'<\sigma<1,\qquad
                  0<\zeta<\min(\eta,\sigma-\Delta').
$$
由 (5) 与基准预测，对 $s\ge C_2 R$ 有
$$
        s^3m_s(X_R)\le C\big[w(s)/w(R)+(R/s)^\eta\big]
                     \le C' w(s)/w(R).
$$
故在 $u\ge C_3 a R$ 的壳，$s=\lfloor cu/a\rfloor$，其中 $c$ 是[逐层恢复](trim.md#近磁腿的小团)的固定小常数，有
$$
       a^{-3}\frac{w(R)}{w(n)}m_s(X_R)\le C u^{-3-\zeta}.
$$
这些壳直接用[固定格步的接触证明](ratio.md#全分离核与单应力磁窗)。把其下所有壳合并为一个半径 $u\asymp a R$ 的底球，$u\ge C_3aR$。球的截断仍取径向。

先看底球有两条近腿，或一条近腿的测试减去中心值。将外腿其余部分也视作普通磁窗，逐颜色作 Wick。两枚固定格点各带 $z(1/R)$，彼此配对有界。它们各与一个半径 $l\gtrsim aR$ 的有界磁窗配对至多 $C l^{3-\Delta'}$。确实对该窗位置求和用二点盒和以及
$$
        z(1/R)/z(1/\lfloor l/a\rfloor)\le C,\qquad
        z(a)/z(1/\lfloor l/a\rfloor)\le C l^{-\Delta'} .
$$
盒的固定倍扩大只改常数。外窗可取固定 $l$，近窗取 $l\asymp u$。窗窗配对用[小磁窗界 (1)](average.md#一个小磁窗)。乘回应力前因子 $O(u^{-3-\zeta})$，两项费用分别为 $O(u^{3-2\Delta'-\zeta})$ 与 $O(u^{1-\Delta'-\zeta})$。

只余底球一枚冻结近腿。取 $s_0=\lceil C_4u/a\rceil$，$C_4$ 足够大，$g_u$ 为底球径向有界窗，则
$$
       m_{s_0}\left(u^{\Delta'+\zeta}a^{-3}
          \frac{w(R)}{w(n)} X_R\Phi_a^b(g_u)\right)\le C .          \tag{7}
$$
说明在这一步如何保留一阶预测的绝对值。记 $z_j=z(1/j)$。固定 $x_R,y_R$ 两枚点，第三枚在窗内格点 $p$，置
$$
      q=1+\min(R,|p-x_R|_\infty,|p-y_R|_\infty).
$$
给 $\partial Q_{s_0}$ 上任意角，三枚原格分量的**条件矩的绝对值**至多 $C z_R^{-1} z_q^{-2}$。在与 $p$ 较远的一点取半径 $c_1R$ 的小盒，另两点各取半径 $c_1q$ 的小盒，常数 $c_1$ 依赖 $c_0$，保证有正间隔。对小盒同时条件化，再用[正边界磁化界](fixed.md#用一阶预测控制全分离核)。若 $q$ 太小，只在远点用小盒，余下两枚直接用一。因
$$
           \sum_{p\ \mathrm{在底球}} z_q^{-2}
                    \le C R^3 z_R^{-2}
$$
由正则变化和 $2\Delta'<3$，乘两点的 $z_R^2$ 和测试的 $a^3 z(a)$ 至多为 $C u^{3-\Delta'}$。再乘 $u^{\Delta'+\zeta}O(u^{-3-\zeta})$ 即为 (7)。

(7) 保持两张镜奇性，故[逐层恢复的最后一节](trim.md#只保留原先两个固定模板检验)给冻结主项 $O(u^{\sigma-\Delta'-\zeta})$。这里对 $A_D,A_F$ 分别使用，再按立方像作线性组合。所有费用均有正幂，故底球消失，其余壳按二幂可和。固定球删后的重合磁窗仍由外图 Wick 控制，分离核已经确定。这就给 (2) 的 Ward 等式及 (6) 各槽的随动系数结论。
