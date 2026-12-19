# 由分离轴值定位电荷谱的扰动窗口

本页补充[多荷窗口](../large-charge/proof.md#假想近线性谱所强迫的相遇上界)。当 $X_R$ 的主要质量集中在远小于 $R$ 的尺度时，用分离轴值替代完整的平方泡图可以放大窗口。代价是只能先取任意固定荷数，再沿合适的对角列缓慢增加荷数。无须假设温度方向存在临界指数。

## 估计

令 $g(r)=G_{\beta_\chi}(r e_1)$ 为临界全空间自由态的点积，$X_R=\sum_{Q_R}G_{\beta_\chi}$。取自由截面 $B_R=[-4R,4R]^2$。一层内边和朝下一层的时间边各记一次组成 $\mathscr E_R$，令耦合沿时间重复，$0<J_e\le\beta_\chi$。固定整数 $P$ 和常数 $D>0$，在均匀临界耦合 $J^0$ 假设
$$
 R d_P(J^0)\le D,\qquad
 d_p=E_p-E_{p-1},\quad 1\le p\le P.
$$
存在只依赖 $P,D,\beta_\chi$ 的正数 $a,c,C$，使对充分大的 $R$，若
$$
 \mathfrak d_R(J)=
 R\,g(\lfloor aR\rfloor)
        \sum_{e\in\mathscr E_R}|J_e-J_e^0|\le c ,                          \tag{1}
$$
则整个直线插值期间都有
$$
 \max_{p\le P} R|d_p(J)-d_p(J^0)|\le C\,\mathfrak d_R(J),\qquad
 R d_P(J)\le D+1.                                                        \tag{2}
$$
因此整温度的允许幅度为小常数乘 $(R^3g(\lfloor aR\rfloor))^{-1}$，单条横向缝的允许幅度为小常数乘 $(R^2g(\lfloor aR\rfloor))^{-1}$，两个变化也可以同时进行，只需保留 (1) 和正耦合。

**证明。** 在插值中先限 $R d_P\le D+1$。按[交替单边源](../large-charge/seam.md#交替的单边源)，令 $m=\lceil200P\log(2P)\rceil$，取 $a=(4m(D+1))^{-1}$，$L=\lfloor aR\rfloor$，则 $2m L d_P\le1$。其估计只用时间平移不变、各荷传递正性和 Lee–Yang 交错，时间边可以有不同的横向位置强度，只须每层重复。对每个横向点 $x$ 单独取指示测试，得
$$
 a_p(x)^2=|\langle\psi_p,z_x\psi_{p-1}\rangle|^2
 \le 8e \sum_{j=1}^{2m}
 G_{\mathrm{柱},J}((0,x),(jL,x))\le16 e m\,g(L).
$$
最后用增边到全空间和轴向单调。对层内边 $e=xy$，由同页的[两种配对的差](../large-charge/seam.md#两种配对的差)，有 $|\partial_{J_e}d_p|\le a_p(x)a_p(y)$。对时间边 $e$ 位于 $x$，最高特征值微分给
$$
 \partial_{J_e}\log\lambda_p
 =\tfrac12(C_p^+(1;x,x)+C_p^-(1;x,x)).
$$
这是在传递的该边上插入相邻时间的角差余弦，两项分别是乘 $z_x$ 前进一层后乘 $\bar z_x$ 及其相反顺序，正是所引跨层估计的量。因而 $|\partial_{J_e} d_p|\le\cosh(d_p)a_p(x)^2$。逐项相加再积分，得到第一式，常数固定。取 $Cc<1/2$，连续性排除首次越过 $D+1$。证毕。

## 在纯接触列上

若 $X_{\lfloor bR\rfloor}/X_R\to1$ 对每个固定 $b>0$ 成立，则 $g(\lfloor aR\rfloor)=o(X_R/R^3)$ 对每个固定 $a>0$ 成立，理由见[接触平台的真壳比较](plateau.md#正边界与周期二点函数)。若这列上每个固定 $P$ 都最终有 $R d_P(J^0)\le D$，其中 $D$ 与 $P$ 无关，则存在整数 $P_R\to\infty$ 和实数 $A_R\to\infty$，使
$$
 \sup_J \max_{p\le P_R}
 R|d_p(J)-d_p(J^0)|\longrightarrow0                                    \tag{3}
$$
在下列窗口成立，
$$
 \sum_{e\in\mathscr E_R}|J_e-J_e^0|\le A_R R^2/X_R,\qquad
 0<J_e\le J_e^0 .
$$
事实上先对任一固定 $P,A$ 取极限，(1) 的左侧乘上 (2) 的常数仍趋零，再作对角选择即可。整温度变化可到 $c A_R/X_R$，单缝可到 $c A_R R/X_R$。后者超过 $O(1/R)$，因为 $X_R\lesssim R^2$。整温度的幅度也超过 $(R^3\mathcal B_3(R))^{-1/2}$ 的常数倍，由 Cauchy–Schwarz 有 $X_R\lesssim(R^3\mathcal B_3(R))^{1/2}$。

若该列还是假想的无界刚度纪录尺度，则 [边际能隙上界](../large-charge/proof.md#临界尺度与压强)给上述初始 $D$，$P_R$ 可选成至多初始电荷窗口的一半。故同页 (10)、(11) 关于相遇及折返损失的必要有界性也对 (3) 的整个窗口成立，只须把荷数上端改成 $P_R$。对没有大荷输入的序列，若单独知道 $R E_1(J^0)\le D$，则按 $P=1$ 仍得 (3) 的一荷版本。特别地这适用于标准曲率一致有界时的纯接触候选，见[一荷估计](series.md#化学势压强与横向质量)。

## 温度距离的条件结论

若临界标准曲率一致有界，则存在固定 $a,c>0$，使
$$
 m_{\rm ax}\left(\beta_\chi-\frac{c}{R^3g(\lfloor aR\rfloor)}\right)
 \lesssim R^{-1}                                                        \tag{4}
$$
对所有充分大的 $R$ 成立。由 (2) 的一荷版向全空间增边即得。括号内变化趋零，因为临界自由态满足 $g(r)\gtrsim r^{-2}$，见[首次越界估计](../infrared/scale.md)。例如若另有 $m_{\rm ax}(\beta_\chi-s)\gtrsim s^\nu$，则 $g(r)\gtrsim r^{-3+1/\nu}$。这是条件估计，未在此处提供那个温度质量下界，也未单靠 (3) 取得穿越迹的相遇下界。
