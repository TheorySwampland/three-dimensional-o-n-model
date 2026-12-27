# 固定旁轴后的两块增边与振幅给出同一正核

**研究推导，待复核。** 取[磁极点](../arrival/polemode.md)的有限图列。只须一根以上的旁轴，因而包括三分量。给定旁轴，两份条件独立活轴上的磁平方差、真实振幅差都能用[相对定向](relative.md)表示。秩一增边全部同时展开，无须另取读数的导数。以下矩阵的维数可随图及所给数据变化。

## 有限图的三份正核

有限球面铁磁零场，$N=p+q+l$，$1\le p,q\le2$，$l\ge1$。令 $X,Y$ 为前两块，剩余 $l$ 轴称为旁轴 $V$。取非负窗 $F,H$，记
$$
   M=\sum_i F_i s_i,\qquad
   P=|M_X|^2,\quad Q=|M_Y|^2,\quad W=|M_V|^2,\qquad
   D=\sum_i H_i |X_i|^2 .
$$
在已有作用上另有因子 $e^{|M|^2/\epsilon}$，$\epsilon>0$。以下期望指包含这一因子的归一律。先取旁轴的全部坐标，再按同一份旁轴重抽两份独立活轴。加撇指第二份，$\Delta L=L-L'$。两份活轴各点有相同半径，秩一因子中只需展开活轴的部分。

在每块每份中将 $e^{P/\epsilon}$ 或 $e^{Q/\epsilon}$ 按次数展开，内部的平方按
$\sum_{ij} F_iF_j X_i\cdot X_j$ 或另一块的对应式展开，允许自环，称为虚边。记 $n_X,n_Y$ 为各块两份虚边的合并次数。虚边与真键都按[定向试验](relative.md#有限的定向试验)处理，不再额外添外边。两根实轴的块用欧拉定向，一根实轴的块用该页末尾的偶度二元边号。各点先给出两份 $X$ 平方振幅的无序对，再给出半边激活集及各激活半边间的相对方向记录。记这些数据、旁轴及两块合并边表为 $\mathcal C$。半径不足一时，在两块的半径半和、半差中都用实际长度即可。

给定 $\mathcal C$，在同一份方向记录下等概取一套方向 $u$，再独立取 $v$。对没有激活半边的位置 $i$，各另取独立的公平号 $u_i,v_i$。有激活半边时，$u_i,v_i$ 用其中任一根所属边的 $u_e,v_e$。则
$$
   \sigma_e=u_ev_e,\qquad \eta_i=u_i v_i,\qquad
   \Delta |X_i|^2=t_i\eta_i,\qquad t_i=\big||X_i|^2-|X'_i|^2\big|.
$$
这里 $\sigma_e$ 在 $X$ 的第一份和 $Y$ 的第二份为正，在另两处为负。所有点的 $t_i$ 已给定。视 $u_e,u_i$ 为单套方向空间的实单位向量，内积为该空间上的期望，$a\otimes a$ 为秩一核，另记
$$
 \begin{aligned}
    A&=\epsilon\sum_{e\text{ 为 }X\text{ 虚边}}u_e\otimes u_e,\qquad
    B=\epsilon\sum_{e\text{ 为 }Y\text{ 虚边}}u_e\otimes u_e,\\
    C&=\sum_i H_i t_i\,u_i\otimes u_i .
 \end{aligned}
$$
三者半正定，不受各边参考定向的选择影响。则对任意实数 $a,b,c$，
$$
   \boxed{\begin{aligned}
   \mathbb E\|aA+bB+cC\|_{\rm HS}^2
        &=\mathbb E\big(a\Delta P-b\Delta Q+c\Delta D\big)^2\\
        &\quad+2\epsilon\,(a^2\mathbb E P+b^2\mathbb E Q).
   \end{aligned}}                                                    \tag{1}
$$
确实左边是将核在独立的 $(u,v)$ 上取值后作二次矩。$A(u,v)$ 为 $\epsilon$ 乘第一块两份虚边次数之差，$B(u,v)$ 为第二块次数之反差，$C(u,v)=\Delta D$。不需将物理角与定向同时取样。只读两份次数及两份振幅的联合律时，可以先抽两份物理样本，再按各自的 $P/\epsilon,Q/\epsilon$ 作为均值独立抽 Poisson 次数。这由只展开指数、暂不拆开平方可见。给定两份样本取二次矩，得 (1)。

## 从一根旁轴恢复总量

在三维最近邻偶周期磁化率端点取原温度热力学极限，假设 W 和可积二荷纪录，按[正秩一增边](../arrival/polemode.md#逼近磁极点)取有限图及窗。该页的 $\tau=1-\delta$，$F$ 已乘 $\sqrt\delta$，故
$$
             \epsilon=2\delta/(1-\delta)\longrightarrow0 .
$$
于是
$$
        \boxed{\qquad
                 \mathbb E\|A-C\|_{\rm HS}^2+
                 \mathbb E\|B-C\|_{\rm HS}^2\longrightarrow0 .
              \qquad}                                               \tag{2}
$$
各量的任意固定阶均方根以上的范数也趋零。可同时给出任意有限组产生同一磁极点的 $H$，只换 $C$，不换图或方向。

为证取旁轴 $b$，记全部自旋绝对值为 $\mathcal R$。由[条件符号 (3)](../arrival/polemode.md#条件符号的后果)，
$M_b^2-\mathbb E[M_b^2\mid\mathcal R]\to0$ 于二阶均方。给定 $\mathcal R$ 时本轴的条件符号图只使用 $|s_i^b|$，故该条件均值只由这根旁轴决定。再由该页 (1)，
$$
           \sum_i H_i\big((s_i^b)^2-1/N\big)
                    = M_b^2-|M|^2/N+o_{L^2}(1).
$$
左侧也只读旁轴。因此 $|M|^2$ 距一份旁轴可测量的二阶误差趋零。给定旁轴后 $W$ 已知，故 $\Delta(P+Q)\to0$。对第一块的投影去迹用同一关系，得 $\Delta D-\Delta P\to0$。代入 (1) 即得 (2)。不需要假定单份活轴的磁平方在给定旁轴后也有高斯律。高阶结论用
$\|A\|_{\rm HS}\le\epsilon n_X,\ \|B\|_{\rm HS}\le\epsilon n_Y$，
$\mathbb E\|C\|_{\rm HS}^r\le\mathbb E|\Delta D|^r$（$r\ge2$）以及 Poisson 表示、磁极点固定高矩再插值。

## 所有逐项非负分部的行检验

将三份核之一分为 $L=\sum_\alpha L_\alpha$，每一项是定义中的一份带权秩一核。对另两份 $J,K$，有
$$
      \boxed{\qquad
             \mathbb E\sum_\alpha
                 |\operatorname{tr}(L_\alpha(J-K))|\to0 .
                 \qquad}                                           \tag{3}
$$
事实上按迹的符号把 $L_\alpha$ 相加成 $L'$。因 $\operatorname{tr}(L_\alpha L_\beta)\ge0$，$\|L'\|_{\rm HS}\le\|L\|_{\rm HS}$，故用 (2) 和 Cauchy 即得。这里允许在取绝对值以前任意细分非负权，也允许 $L$ 取 $J,K$ 本身。例如以 $C$ 标记位置后，两个块各自的全部虚边对该点的定向预测平方和，乘 $\epsilon$ 后之差按 $H_i t_i$ 加权在一次均值趋零。

## 与无旁轴的区别

在恰无旁轴且两块覆盖全体颜色时，(1) 仍成立。此时直接从去迹关系得到
$$
     \mathbb E\|C-\tfrac qN A-\tfrac pN B\|_{\rm HS}^2\to0,\qquad
                          \mathbb E\operatorname{tr}(AB)\to0 .
$$
次式由 (1) 极化，是 $-2\operatorname{Cov}(P,Q)$ 趋零。此时没有 (2) 中的三份重合。反之有旁轴时，$P+Q$ 的极限是 $\chi^2_{p+q}$，给定旁轴后方向在活轴球面上仍均匀。因而此时
$$
       \mathbb E\operatorname{tr}(AB)
           =-2\mathbb E\operatorname{Cov}(P,Q\mid V)
                                    \longrightarrow \frac{4pq}{p+q}.
$$
这是用 $\operatorname{Var}(P\mid P+Q,V)=
2pq(P+Q)^2/((p+q)^2(p+q+2))$，再用 $P+Q$ 的旁轴预测误差趋零。二者是不同的重抽律，不能在同一份条件谱上直接相减。
