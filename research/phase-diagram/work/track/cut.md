# 活动平面本身的切面与可和邻域

研究推导，待复核。固定三维及 $3\le N<\infty$。写 $P=(X,Y)$，$Q$ 为其余分量，$Z$ 为其中一根轴。在立方偶环面取
$$
     \sum_{ij}[\gamma P_i\cdot P_j+\kappa Q_i\cdot Q_j]
                         +\sum_i (u|P_i|^2+h Z_i),\qquad
         \gamma\ge \kappa\ge0,\quad\gamma>0,\quad u,h\ge0 .
$$
各参数取紧范围，$\gamma$ 有正下界。记
$$
    K_L(x)=E X_0 X_x,\qquad S_L=\sum_x K_L(x),\qquad
    S=\sup_{L\ge4,\ L\ {\rm even}} S_L,\qquad
    \mathcal D_P=\{(\gamma,\kappa,u,h):S=\infty\}.
$$
在各向同性零场参数，$S_L=\chi_L/N$。下文不对一般 $N$ 假定分量间的相关单调性。

## 同一张图切两种荷

有限图允许各点有任意实被动场及 $u_i\ge0$，普通键满足强弱次序。取 $a\in D,b\notin D$。在 $D$ 内只转动 $X,Y$，有
$$
       K_{ab}=\sum_{i\in D,j\notin D}\gamma_{ij}
        \left[E X_a X_iY_bY_j-E X_a X_jY_bY_i\right].
$$
条件于全部被动坐标，剩余为零场铁磁圆周，故括号内两读数均非负。由活动平面的整体转动，两者之和为 $\tfrac14 E z_i z_j\bar z_a\bar z_b$，$z=X+\mathrm iY$。[单侧荷源 (2)](../../../ising-to-o-n/work/phase-diagram/charge.md)允许 $e^{-u_i |Q_i|^2}$ 及任意被动实场。照[两种荷源的切面证明](../../../ising-to-o-n/work/continuity/cut.md#只用两种荷源的切面证明)取两正源、两负源，有
$$
     0\le K_{ab}\le e^2\sum_{i\in D,j\notin D}
                         \gamma_{ij}(K_{ai}+K_{aj})(K_{bi}+K_{bj}).
                                                                    \tag{1}
$$
只用真实图二点，不把一侧另换成自由小盒。

回到齐次偶环面，令
$$
       b_L(r)=2e^2\gamma\sum_{i\in Q_r,\ j\notin Q_r,\ i\sim j}
                                           (K_L(i)+K_L(j)).
$$
当 $2r+2<L$ 且 $b_L(r)\le1/2$ 时，(1) 对目标求和给
$$
   \sum_{|x|_\infty>n(r+1)}K_L(x)\le 2^{-n}S_L,\qquad
                   S_L\le 2|Q_{r+1}|,                              \tag{2}
$$
这里距离取最短周期代表。第一式逐次将中心移至相邻切口端点，第二式取 $n=1$。逐点也有 $K_L(x)\le C 2^{-|x|_\infty/(r+1)}$。

## 两种选择

若 $S_L\to\infty$ 沿某个子列，则在任意固定 $r$ 上最终有 $b_L(r)>1/2$。故这列中任意再取的局部极限都满足
$$
          \sum_{x\in Q_R}K(x)\ge cR,\qquad
                         K(r e_1)\ge c/(1+r)^2 .                   \tag{3}
$$
前式逐层相加，每个点只计有界次。后式由轴值不增及用远坐标为转移方向的 Cauchy，$|K(x)|\le K(|x|_\infty e_1)$，而切口只有 $O((1+r)^2)$ 项。实齐次被动场不动空间反射，所需无穷轴谱可从同温周期沿该列取极限。若另一份齐次模型有逐周期的活动二点下界 $K'_L\ge K_L$，(3) 也沿同一列传过去；若另一份在局部有唯一的周期极限则在这份极限成立。

若 $S<\infty$，写 $S_0=1+S$。在每个足够大的周期上，必有 $r\le C S_0$ 使 (2) 成立，否则对 $b_L(r)$ 求和矛盾。对 $L\le C' S_0$ 用直径界。由 (2)、逐段 Cauchy 和一次行和，有
$$
 \boxed{\quad K_L(x)\le C e^{-c |x|/S_0},\qquad
       \sum_x e^{c|x|/S_0}\sqrt{K_L(x)}\le C S_0^2 .\quad}           \tag{4}
$$
确实宽 $O(S_0)$ 的第 $n$ 段格点数至多 $C(n+1)^2 S_0^3$，质量至多 $C 2^{-n}S_0$。切口可依周期而变。

## 允许所有小的实改动和逐点复场

用[实锥稳定证明](../disorder/stable.md#实稳定多项式的两个局部界)，保留 $X$ 轴。把其余坐标写为 $V=(Y,Q)$，在普通图内换成
$$
       J_{ij} X_i X_j+V_i^{\mathsf T} L_{ij} V_j,\qquad
        b_i\cdot V_i-V_i^{\mathsf T} B_i V_i,\quad
                   J_{ij}\ge\|L_{ij}\|,\quad B_i\succeq0 .
$$
若各实参数距原值逐项至多 $c_1 S_0^{-2}$，另加的逐点任意方向复场模长也至多 $c_1 S_0^{-2}$，则配分无零，固定次数的两簇读数的截断在支撑间距上有一致指数衰减。指数可取 $c'/S_0$，前置常数可读 $S_0$。特别 $\mathcal D_P$ 相对闭。无需实参数改动保持空间齐次。

说明非零 $b_i$ 及半径的计数。对实改动的直线全程，$X$ 没有场，其二点 $K_{ij}>0$ 由条件符号给出，[实向量协方差](../../../ising-to-o-n/work/continuity/real-wick.md#被标记的一条路)由同一 $K_{ij}$ 控制。原[实锥坐标](../disorder/stable.md#改动实边和单点二次项)中的被动实场是实基点。故取 $P_{ij}=\sqrt{K_{ij}}$，对单点或边 $D$，$P_{iD}=\sum_{x\in D}P_{ix}$。四阶累积量及两种配对的上盖不变。分解 $\operatorname{Cov}(X_iX_j,V_x^a V_y^b)$ 时还可能出现一个均值乘三阶累积量。因 $E X=0$，这项至多 $C P_{ij}P_{iD}P_{jD}$，用原文 (4)。线性场微分本身也只有这项。所有只读 $V$ 的有界作用的粗界仍由条件符号二点非负给 $C K_{ij}$。对 $XX$ 插入用原文的同一符号估计，$J_{ij}$ 有正下界。因此原文 (7) 及带权矩阵微分不变。

由 (4) 带权初值至多 $C S_0^2$，故实改动范数至多 $c_1 S_0^{-2}$ 时可保留两倍上盖。[实场盒](../disorder/stable.md#全部实锥坐标的邻域)亦只用相同初值和同一微分，故有相同量级的半径，初始一阶导数至多常数。沿途 $B_{ab}$ 的行和即使只用平方粗界 $C S_0^4$，一阶导数至多增加 $C S_0^2$，对加入 $(1+wD_a)$ 的证明仍有 $c_2 S_0^{-2}$ 的实盒。按[实盒到复盒](../disorder/stable.md#实盒到复盒)固定比例缩小即可。齐次实参数下活动压强在零场可微，$\mathcal M=0$，故 $\mathcal M>0$ 蕴含属于 $\mathcal D_P$。
