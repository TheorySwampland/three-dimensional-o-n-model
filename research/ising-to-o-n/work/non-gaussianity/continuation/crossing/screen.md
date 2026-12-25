# 初始四点矩阵同线性预测的收缩

**研究推导，待复核。** 本页不用 W。给出一个任意精度的确定估计，供[跨行公式](evolution.md)使用。关键是同时有 Hilbert–Schmidt 界与有界测试的双线性界，两者对亏损的幂次不同。

## 两个范数

用[临界态和单位](../README.md#阈值态与单位)，$n=R^3$，$g=g_R$，实轴 $X,Y$ 均带 $\sqrt2$，$G_{ij}=\nu(X_i X_j)$。取非负光滑紧支大窗 $u_i=f_{\rm mac}(i/R)/(n\sqrt g)$，读数盒 $D$ 为一座固定立方体放大 $R$ 倍，$f_{\rm mac}$ 在其上有正底。取 $M=X_u$，
$$
 \delta=(\nu M^2)^2-\nu M^4/3,\qquad
 H_{ij}=\operatorname{Cov}(M^2,Y_i Y_j),\qquad
 B=H/(ng),\quad \Gamma=G_D/(ng).
$$
假定 $a_i=G_{iu}\lesssim\sqrt g$，$\sum_{j\in D}G_{ij}\lesssim ng$ 于 $i\in D$。这些条件和下节的两条空间界在[可积二荷纪录](../beyond/README.md#从有限图到三维的判据)成立。矩阵内积按元素求和。

有
$$
 \boxed{\quad
   \|B\|_{\rm HS}\le C\sqrt\delta,\qquad
   |\langle B,K\rangle|\le C n\delta\,
          \max_i\|\xi_i\|\max_j\|\zeta_j\|
     \quad(K_{ij}=\langle\xi_i,\zeta_j\rangle).
 \quad}                                                            \tag{1}
$$
向量可取任意实 Hilbert 空间的元。第二式允许任意秩。

沿用[双重支配](../../../dimer-hit/rigidity.md#有限图上的双重支配)，把那里的 $D$ 写作 $\mathfrak D$，各腿均用这里的单位。令
$$
  P^0_{ij}=\mathfrak D(uu;ij)/2,\qquad
  L_{ij}=\mathfrak D(ui;uj),\qquad S_i(j,k)=\mathfrak D(ui;jk).
$$
则 $H=P^0-L$。$P^0$ 逐元非负且半正定，$P^0_{ii}\le a_i^2$，故
$$
 \sum_{ij\in D}(P^0_{ij})^2
    \le Cg\sum_{ij\in D}P^0_{ij}\le C(ng)^2\delta .
$$
末步用 $u_i\gtrsim1/(n\sqrt g)$ 及 $\mathfrak D(uu;uu)=2\delta$。对 $L$ 不要求逐元同号。$S_i$ 在全支撑上半正定，故
$$
 |L_{ij}|^2\le S_i(u,u) S_i(j,j),\qquad
 S_i(j,j)=2U(uj|ij)\le2a_j G_{ij}.
$$
末式只舍掉一个非负的异轴矩。于是 $\sum_{j\in D} S_i(j,j)\lesssim n g^{3/2}$，而 $\sum_{i\in D}S_i(u,u)\lesssim n\sqrt g\,\delta$。相乘得到 (1) 首式。

向量范数至多一时，先证 $\xi_i,\zeta_j$ 为实标量的情形。由 $D$ 上的正底，两条有号测试均由 $Cn\sqrt g\,u$ 控制，双重支配 (2) 给出所称结论。一般向量先给两侧分别补互相垂直的坐标使范数为一，内积不变。以同一个标准高斯方向取内积的符号，符号乘积的均值为
$J_{ij}=2\arcsin(K_{ij})/\pi$，由二维圆上角度直接可知。独立重复 $m$ 次并在各行、各列分别取乘积，说明逐元幂 $J_{ij}^m$ 同样被标量版本控制。将 $\sin(\pi J_{ij}/2)$ 的级数逐项代入，至多多付 $\sinh(\pi/2)$。缩放即证 (1)。

## 任意精度，不要求二荷比的正底

再设 $1<\kappa<3/2$，对宏观网格宽 $\epsilon\in[R^{-1},1]$，令 $P$ 为将 $D$ 分块后各块内取平均的正交投影，边长在 $\epsilon R$ 的固定倍数内。设
$$
     \max_i(P\Gamma P)_{ii}\le C\epsilon^{-\kappa}/n,\qquad
     \|(1-P)\Gamma\|_{\rm HS}\le C\epsilon^{(3-2\kappa)/2}.          \tag{2}
$$
首式用 $G_{ij}\lesssim g(R/(1+|i-j|))^\kappa$ 求和，次式用[近区平方核、远区镜面差分](../further/clock.md#先取尺度极限后线性预测要付多少)。在格距取单点分块。

置 $R_s=(1+s\Gamma)^{-1}$，单位阵在矩阵公式中记为 $1$。则
$$
 \boxed{\quad
  \sum_{i\in D}|(B-R_s B R_s)_{ii}|
        \le C s\,\delta^{\,1-\kappa/3}\qquad(s\ge0).
 \quad}                                                            \tag{3}
$$
此处及以下 $\delta\le1$，$\delta=0$ 可直接用 (1)。对每个实对角收缩 $\Lambda$，置 $Q=1-R_s$，$Q_0=PQP$。矩阵 $\Lambda-R_s\Lambda R_s$ 等于
$Q\Lambda+\Lambda Q-Q\Lambda Q$。将右边全换成 $Q_0$ 误差的 Hilbert–Schmidt 范数至多
$$
 4\|Q-Q_0\|_{\rm HS}\le 8s\|(1-P)\Gamma\|_{\rm HS}
$$
因为 $Q=s\Gamma R_s$。而 $0\preceq Q_0\preceq sP\Gamma P$ 且 $Q_0$ 是收缩。在 $Q_0\Lambda,\Lambda Q_0,Q_0\Lambda Q_0$ 上分别用 $Q_0^{1/2}$ 的行列向量（在相应一侧带上收缩），(1) 第二式的范数乘积都至多 $Cs\epsilon^{-\kappa}/n$。故与 $B$ 配对的总费用至多
$$
     Cs\big(\delta\epsilon^{-\kappa}
                  +\sqrt\delta\,\epsilon^{(3-2\kappa)/2}\big).
$$
取 $\epsilon=\delta^{1/3}$（可作二进取整），若小于格距就用单点分块且误差为零。对 $\Lambda$ 取上确界即证 (3)。同一论证允许左右乘不同的对角收缩。

另外，置 $\Gamma_s=\Gamma R_s$，有
$$
        \|\Gamma_s\|_{\rm HS}\le C(1+s)^{-(3-2\kappa)/(2(3-\kappa))}.
                                                                    \tag{4}
$$
事实上 $\|\Gamma\|_{\rm HS}\le C$ 由 (2) 在固定粗网格上即得。$s\ge1$ 时用
$\|P\Gamma_s\|_{\rm HS}\le C\epsilon^{-3/2}/s$ 及
$\|(1-P)\Gamma_s\|_{\rm HS}\le\|(1-P)\Gamma\|_{\rm HS}$，取 $\epsilon=s^{-1/(3-\kappa)}$，小于格距时仍用单点分块。
要得 (4)，也只要特征值按大小排列有 $\lambda_j(\Gamma)\lesssim j^{-1+\kappa/3}$，这个界也可在 (2) 中用秩 $O(\epsilon^{-3})$ 逼近后对下一组平方和取平均得到。

这些估计直接适用于全格态。推导只用了有限个自旋的联合矩及空间估计。不能在 (3) 令 $s\to\infty$ 后丢掉 $s$。当 $\delta\to0$，可以允许 $s=o(\delta^{-(1/2-\kappa/3)})$，此范围内 (3) 是 $o(\sqrt\delta)$。
