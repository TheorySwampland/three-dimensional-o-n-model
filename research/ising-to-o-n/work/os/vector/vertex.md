# 两条横向自由场腿与同点无迹二次场

取三维最近邻铁磁单位球面自旋的平移遍历零场态 $\nu$，$N\ge5$，$\beta>0$，磁化 $me_X$，$m>0$。取相互正交的横轴 $Y,Z$。记 $G(x)=1/(4\pi|x|)$，$a_T>0$ 是[单横轴自由场系数](../../continuity/ergodic.md)。以下用
$$
 Y_R(f)=R^{-5/2}\sum_i f(i/R)Y_i,\qquad
 W_R(g)=R^{-2}\sum_v g(v/R)Y_v Z_v,\qquad
 Z_R(h)=R^{-5/2}\sum_k h(k/R)Z_k .
$$
测试先取光滑紧支。写 $b=\langle[Y],[XY]\rangle$ 为[单点联合长波](../../embedding/polynomial.md)的交叉系数，$a_2=\nu(X_0^2-Y_0^2)$，$\rho$ 为[无穷路径分解](splice.md)中的常数。

## 结论

每一列 $R\to\infty$ 可取一条共同子列，使得
$$
 \boxed{\quad
 \lim_R\nu(Y_R(f) W_R(g) Z_R(h))
      =\gamma\int g(v)(G*f)(v)(G*h)(v)\,dv ,
 \quad}                                                               \tag{1}
$$
且
$$
 \boxed{\qquad
   a_T^2\ \ge\ \gamma\ \ge\ \frac{\rho a_T}{m} b
                  \ \ge\ \frac{\rho^2 a_T^2}{m^2}a_2>0 .
 \qquad}                                                              \tag{2}
$$
特别地，这里的两横轴同点插入有一个无需取子列的**严格正振幅下界**。$\rho\ge m^2/(c a_T)$，$c=\beta\nu(X_0X_{e_1}+Z_0Z_{e_1})$，因而下界只用原态局部与二点信息即可。没有假定纵向自由场系数为零。

在任意这样的子列上，对所有实 $g$，
$$
  \frac{\gamma^2}{a_T^2}\langle g,G^2*g\rangle
      \le \liminf_R\nu(W_R(g)^2),\qquad
  \limsup_R\nu(W_R(g)^2)
      \le a_T^2\langle |g|,G^2*|g|\rangle .                           \tag{3}
$$
$G^2$ 是逐点平方。$W_R$ 与两条横向自旋的乘积读数具有 (1) 的固定形状，并没有在此断言 $W_R$ 除了 Wick 乘积外不再有其它分量，或 $\gamma$ 已与子列无关。

## 六点界

[横向剪切估计](shear.md#有限图的极值)已给出
$$
 0\le \nu(Y_iY_v Z_v Z_k)\le2K_{iv}K_{vk},\qquad
 0\le \nu(Y_v Z_v Y_w Z_w)\le K_{vw}^2,\qquad K_{ij}=\nu(Y_iY_j).
                                                                        \tag{4}
$$
第一项也见[切口估计](split.md#在一次访问处分裂)。由 $K_{ij}\le C/(1+|i-j|)$ 得到二次插入的有界二阶矩。本节还需要
$$
                       \nu(W_R(g)^2 Y_R(f)^2)\le C_{f,g}.              \tag{5}
$$

取第三条横轴 $T$，把 $W_R(g)$ 写成 $W_R^{YZ}(g)$。由横向正交对称性，
$$
 \begin{split}
 \nu((W_R^{YZ})^2 Y_R^2)&=A+2B,\\
 A&=\nu((W_R^{YZ})^2 T_R^2),\qquad
 B=\nu(W_R^{YZ}W_R^{TZ} Y_R T_R).
 \end{split}
$$
这里两个二次场共用 $g$，两个一次场共用 $f$。具体地，固定两个 $Z$ 因子，对四个 $Y$ 因子在 $Y,T$ 面内旋转四十五度，得到三种两两分配之和。按 $W_R^{YZ} T_R$ 与 $W_R^{TZ}Y_R$ 分组作 Cauchy 即得 $|B|\le A$。

用 $t^2\le2\cosh t$ 控制 $A$。按 $\exp T_R(f)$ 或 $\exp(-T_R(f))$ 倾斜后，$Y,Z$ 仍是两条未受场轴，背景仅用 $X,T$，故 $N\ge5$ 时 (4) 的第二项仍成立，核换成新的横核 $K^\pm$。设 $D_R$ 包含 $g$ 支撑的格点，直径 $O_g(R)$。由独立副本，
$$
 R^{-4}\sum_{v,w\in D_R}(K^+_{vw})^2
  =\frac{\nu^{\otimes 2}\left[
      (R^{-2}\sum_{v\in D_R}Y_vY_v')^2 e^{T_R(f)+T'_R(f)}
                                \right]}{(\nu e^{T_R(f)})^2}\le C_{f,g}.
$$
分母由 Jensen 至少一。指数二阶矩用[任意符号的高斯支配](../../continuity/ergodic.md)，副本重叠四阶矩可用[行列式界 (5)](../../embedding/association/rank.md#高频观测的消去)。具体地 $R^{-1}(Y_v)_{v\in D_R}$ 有次高斯上界核 $K_0=C R^{-2}(-\Delta_{\rm lat})^{-1}|_{D_R}$，Hilbert–Schmidt 范数一致有界。对足够小的固定 $s>0$，重叠的 $\pm s$ 指数矩至多 $\det(1-s^2 K_0^2)^{-1/2}$，故所需四阶矩有界。负号背景同理，得到 (5)。

## 三点函数的形状

由 (4)，任一三点子列极限是平移不变的分布，有非负密度 $U(x,v,z)$，满足
$$
                 U(x,v,z)\le C |x-v|^{-1}|z-v|^{-1}.                 \tag{6}
$$
确实格胞常值核 $R^2\nu(Y_iY_v Z_v Z_k)$ 有相应的局部可积支配。这里格点 $v$ 与连续 $v$ 按所属格胞区分。因而能抽取共同子列，碰撞处没有额外质量。

当 $x$ 可用一张坐标面单独与其余两点隔开时，
$\Delta_x U=0$。用反射 Cauchy 即可，因为单侧 $Y_R(\Delta f)$ 的反射平方范数趋零，而另一侧 $W_R(g)Z_R(h)$ 的普通二阶矩有 (5) 的上界。$z$ 槽同理。

下述三点论证可以免去对新插入的联合旋转定理。用平移不变性令 $v=0$，剩余核记为 $U(x,0,z)$。记 $[0,w]_{\rm box}$ 为各坐标从零到相应分量的闭区间之积。已知 $x\notin[0,z]_{\rm box}$ 时对 $x$ 调和，交换后亦然。固定 $x_0\ne0$，对任意支在其小邻域的测试 $f$，考虑
$$
                      \int U(x,0,z)\Delta f(x)\,dx .
$$
它在包含零点及测试支撑的最小闭坐标盒之外对 $z$ 调和。它在外部的一块开集上为零，只须选 $x_0$ 的一个非零坐标，让 $z$ 在该坐标取相反符号。盒外连通，故由调和唯一延拓在整个外部为零。缩小支撑得 $z\notin[0,x]_{\rm box}$ 时亦有 $\Delta_x U=0$。若 $x,z$ 相互在对方的盒中，就有 $x=z$。所以两槽在互异处都调和。

对几乎每个固定 $z\ne0$，在 $x=z$ 点附近 (6) 给出有界性，该奇点可去。$x=0$ 附近至多有一个单极点，在无穷远处趋零，故为 $G(x)$ 乘仅依赖 $z$ 的系数。交换两槽后即为 $\gamma G(x)G(z)$。这里只在两个互异点的可数测试邻域上用 Fubini，(6) 再保证整个分布相同。这证明 (1)。

剪切二次型的半正定性还给出
$$
        \sum_{i,k} f_i f_k\nu(Y_iY_v Z_v Z_k)
                         \le\left(\sum_i f_i K_{iv}\right)^2
$$
对任意实 $f_i$ 成立。乘非负 $g_v$ 求和并传极限，得 $\gamma\le a_T^2$。这里 $R K_{0,\lfloor Rx\rfloor}\to a_T G(x)$ 在离开零的紧集上一致成立。事实上[最大相关的差分界 (7)](../../continuity/maximal.md#从大盒方差到两块)给出该处的格点等度连续，分布极限唯一。由同一点态收敛和 (4) 也得到 (3) 的上界。

## 严格正下界

取非负、非零、立方对称的光滑紧支 $f,g$。置
$$
                      F_R=R^{-1/2} W_R(g) Y_R(f).
$$
该读数在 $Z$ 反号下奇，因而居中，(5) 给 $\nu F_R^2=O(1/R)$。先以固定 $R$ 读它的长波系数。由[占用下界 (2)](split.md#结论)，
$$
 \begin{split}
 L_Z(F_R)
  &=R^{-5}\sum_{i,v}f(i/R)g(v/R)L_Z(Y_i Y_v Z_v)\\
  &\ge b_0 R^{-5}\sum_{i,v}f(i/R)g(v/R)\nu(Y_iY_v X_v)
                \longrightarrow b_0 b\langle g,G*f\rangle
                       \quad\text{在右侧}.
 \end{split}                                                          \tag{7}
$$
同一占用下界给 $I b=L_Y(Y_0 X_0)\ge b_0 a_2$。

另一方面，按 (1)，$R\nu(F_R Z_{\lfloor Rz\rfloor})$ 的分布极限正是
$$
                  H(z)=\gamma\int G(z-v)g(v)(G*f)(v)\,dv .
$$
故[两种极限之间的传递](nested.md#再让该窗增大)给 $L_Z(F_R)\to I\gamma \langle g,G*f\rangle$。若 $R$ 为实数，以 $\lfloor R\rfloor$ 作该文的整数半径，尺度比趋一，(6) 仍给同一极限。结合 (7) 即得 (2)。

## 通过高斯二次乘积检验

把单横轴自由场记为 $\phi_Y,\phi_Z$，两者独立，协方差均为 $a_T G$。同一位置的乘积 $\mathcal W(g)$ 可先把两场分别光滑化再涂抹取极限。因 $G^2$ 在三维局部可积，该极限在 $L^2$ 存在，范数平方为 $a_T^2\langle g,G^2*g\rangle$。例如可用紧支光滑非负单位积分核的逼近恒等，利用 $G$ 局部 $L^2$ 收敛控制两个卷积的乘积。

按 (1) 对任何有限和 $P=\sum_j\phi_Y(f_j)\phi_Z(h_j)$，
$$
       \lim_R\nu(W_R(g)P_R)
               =\frac{\gamma}{a_T^2}\mathbb E(\mathcal W(g)P).
$$
这里 $P_R$ 是相同涂抹的格点表达式。按联合高斯矩收敛，$\nu P_R^2\to\mathbb E P^2$。这类 $P$ 可以逼近 $\mathcal W(g)$，因为固定光滑化时积分可用 Riemann 和逼近。因此由 Cauchy 得 (3) 的下界。该结论还识别了任一联合分布极限中 $W(g)$ 到这些双线性高斯读数闭张成空间的正交投影。混合矩的传递用 $W_R(g)$ 有界二阶矩和 $P_R$ 的高阶矩即可。
