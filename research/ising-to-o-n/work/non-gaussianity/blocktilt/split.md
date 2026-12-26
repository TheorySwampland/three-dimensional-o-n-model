# 余核的局部方差较小时分离两份非负选择

**研究推导，待复核。** 在[密度选择张量](tensor.md)的三维最近邻临界设定下，固定有限 $N\ge3$，偶周期磁化率端点、W、可积二荷纪录、任意正 Yukawa 混合。记
$$
         D_M=Q_M+E_M,\qquad Q_M=\frac\alpha2{:X^\top M X:},
             \qquad K_0=K-2\alpha^2G^2 .
$$

## 判据

取非负径向光滑紧支概率密度 $\eta$，支在半径 $1/2$ 的球内。设 $r_i\downarrow0$ 满足[内侧尺度界 (2)](read.md#两份局部读数)。设
$$
       S_r=(\eta_r,\eta_r)_G\asymp G(r),\qquad
       V_r=(\eta_r,\eta_r)_{K_0},\qquad
                      \frac{r_i V_{r_i}}{S_{r_i}}\longrightarrow0 .    \tag{1}
$$
用 $\eta*\eta$ 作[局部密度](read.md#两份局部读数)的母窗。对这列上的每一份弱聚点 $F$，有
$$
   \boxed{\quad
       F\in\{0,1\}\ \ \lambda_*\text{ 几乎处处},
       \qquad D_M^{\mathbf1_{\{1\}}}=Q_M,\qquad
              D_M^{\mathbf1_{\{0\}}}=E_M .
         \quad}                                                     \tag{2}
$$
这给的是同一个平面半径表上的两份非负选择。两者独立。特别是所有对角 $E_M$ 都只用对应基底上各点的平方振幅读出，按[选择上的双向估计](phase.md#给定全部逐轴选择后的双向界)可对这些对角场的全部资料同时作条件。

若 $K_0(r)=O(r^{-2})$，则自动有 (2)。确实总磁谱质量有限时已有[余项为零](finite.md)，这时 (1) 直接成立。总质量无穷时 $rG(r)\to\infty$，而 $r^2 V_r$ 有界。一般情况下 (1) 仍允许 $r^2 V_r$ 发散。

## 一次局部积的余项

固定三根正交实色 $a,b,c$。记 $B=aa^\top-bb^\top$，$U=aa^\top-cc^\top$，$T=T_{ab}$ 为在 $a,b$ 上均取一、补空间上为标量的无迹矩阵。取非负光滑紧支概率窗 $u,w$，支撑相隔固定正距。记 $f_{r,z}=\eta_r(\cdot-z)$，取实现 $F$ 的相同尾部凸组合 $d_{jr}$。令 $H^F_B=D_B^{(1)}-Q_B$，上标 $(1)$ 指权为 $F$，见[多项式权](tensor.md#多项式权)。则
$$
 \boxed{\quad
 \mathbb E[E_B(w)H^F_B(u)]
        =\lim_j\sum_r d_{jr}\,
           \frac1{\alpha S_r}\int u(z)
             \mathbb E[E_B(w)E_U(f_{r,z})^2]\,dz .
       \quad}                                                       \tag{3}
$$
由 [局部乘法 (4)](tensor.md#多项式权)，
$$
  \sum_r d_{jr}\frac{1}{2\alpha S_r}
         \int u(z)D_B(f_{r,z})D_T(f_{r,z})\,dz
                     \longrightarrow D_B^{(1)}(u)
                    \quad\text{于二阶范数}.
$$
只是把该式中的 $u$ 从第一输入点移到平滑中心。按[同圈和异圈的估计](read.md#一圈和两圈的估计)，同圈项的误差在二阶范数中为 $O(r)$，用 $\operatorname{tr}(BT)=0$ 后颜色中心化及 $F_{\gamma,r}$ 的一致二阶矩。异圈项的二阶范数本已趋零。

与 $E_B(w)$ 配对，右边可扣除 $Q_B$，左边的 $D_B,D_T$ 可换成 $E_B,E_T$，因为两族独立且中心。对任意三个对角无迹矩阵 $M,L,H$，三点余项
$\mathbb E[E_M(w)E_L(f)E_H(f)]$ 按颜色一定为 $\operatorname{tr}(MLH)$ 的倍数。只须同时置换基底，各矩阵对角指标相同与否决定系数。利用三个迹皆零，两个相同或三个全异的指标和也都化为同一迹。因 $\operatorname{tr}(B^2T)=2$，$\operatorname{tr}(BU^2)=1$，所以换成两个 $E_U$ 后系数乘二。这就证明 (3)。

据[加权的小盒预测 (1)](weighted.md#结论)，因 $Ub=0$，对 $E_U(f_{r,z})^2$ 的非负权直接有
$$
        \mathbb E[E_B(w)E_U(f_{r,z})^2]
                \le Cr\,\mathbb E E_U(f_{r,z})^2=Cr V_r/2 .
$$
故在 (1) 下，(3) 左端非正。这里使用一侧上界即可，未取三点矩的绝对值。

## 三个非负项

令 $A=\{F=1\}$，$J_\tau=D_B^\tau$。置
$$
        H_A=J_{\mathbf1_A}-Q_B,\qquad
        J=J_{\mathbf1_{A^c}},\qquad J'=J_{F\mathbf1_{A^c}} .
$$
按[分开相位 (1)](phase.md#局部函数的分解)，
$$
                   E_B=H_A+J,\qquad H^F_B=H_A+J'
$$
右侧各项均为原余项的局部函数，不含磁场。无界的 $F$ 权用非负截断及[多项式权的范数界](tensor.md#多项式权)取限。

现在取 $u,w$ 为分居一张坐标面两侧的一对镜像窗。由 (3) 及上界，
$$
     0\ \ge\
          \mathbb E H_A(w)H_A(u)
          +\mathbb E J(w)H_A(u)
          +\mathbb E E_B(w)J'(u).
$$
第一项非负，因为 $H_A$ 是可在窗支撑的任意开邻域中用 $D$ 及 $X$ 读出的实场，卷积核径向，选择与反射相容，故能用[联合反射正性](rotation.md#全部标签的联合律)。第二项等于 $\mathbb E J(w)J_{\mathbf1_A}(u)$，第三项等于 $\mathbb E D_B(w)J'(u)$，两者均由[无色圈表的公式 (2)](tensor.md#结论)非负。故三项均为零。

由反射 Cauchy，第一项的消失使 $H_A$ 的协方差在所有分离窗上消失，先取各坐标面以及各自的平移，再作空间分割即可。协方差是 $J_{\mathbf1_A}$ 与 $Q_B$ 两份协方差之差，均为绝对连续测度，第一份由无权圈二点控制。因此无对角项，$H_A=0$。第三项为零说明
$$
              \mathbb E\sum_\gamma
                 L_\gamma(w)L_\gamma(u F_\gamma\mathbf1_{A^c})=0 .
$$
取可数平面与两侧的非负镜像穷竭窗，覆盖所有不同位置，再用无权二点没有对角质量，得到 $F\mathbf1_{A^c}=0$ 于各 $\lambda_*$ 几乎处处。这证明 (2)，其它颜色由[张量的相容性](tensor.md#不同基底的相容性)即得。

同一半径列和母窗的两份弱聚点必相同。否则它们的平均也是尾部凸组合的弱极限，(3) 及其后的证明逐字适用，会给这份平均也只取零和一，矛盾。若有多列、多个母窗各满足 (1)，对各自的结论取差，用非负联合选择 $\mathbf1_{A_1\setminus A_2}$ 与 $\mathbf1_{A_2\setminus A_1}$。两份场之差为零，但仅由此还须排除不同单圈点权给出同一测度。由 (2) 得每枚圈的两份限制测度在全部有理窗上相同，因独立颜色中心和的二阶范数等于各编号平方和乘 $2/N$。故两份指标在每枚圈的占用下相同。

## 每枚圈只有一种密度

在 (1) 下，可同时对全部编号断言
$$
              L_\gamma|_A=0
                     \qquad\text{或}\qquad L_\gamma|_{A^c}=0 .
                                                                    \tag{5}
$$
事实上 $J_{\mathbf1_A}=Q_B$ 与 $J_{\mathbf1_{A^c}}=E_B$ 独立，二者配对为零。用同一紧盒的非负包络作窗后，配对恰为
$(2/N)\mathbb E\sum_\gamma L_\gamma(v\mathbf1_A)L_\gamma(v\mathbf1_{A^c})$。故各项为零。取可数穷竭给 (5)。以下把非零圈这两类分别记作 $1,0$。

定义正测度
$$
           M_i(dx\,dy)=\sum_{\gamma\ {\rm 属于}\ i}
                                      L_\gamma(dx)L_\gamma(dy).
$$
则有
$$
 \boxed{\begin{aligned}
      \mathbb E M_1(dx\,dy)&=\tfrac{N\alpha^2}2G(x-y)^2\,dx\,dy,\\
      \mathbb E M_0(dx\,dy)&=\tfrac N4 K_0(x-y)\,dx\,dy,\\
      \mathbb E[M_1\otimes M_0]&=\mathbb E M_1\otimes\mathbb E M_0 .
 \end{aligned}}                                                      \tag{6}
$$
前两式直接配对。取两枚 $Q_B$ 和两枚 $E_B$，给定全部无色资料后，按 (5) 使用的颜色编号不交，故其条件四点为 $(2/N)^2 M_1\otimes M_0$。再用这两个场的独立性即得第三式。这里未将两类圈表本身断言为独立。

## 一条下界

若存在某列满足 (1) 而余项非零，则
$$
                    \liminf_{r\downarrow0} r^2 V_r>0 .             \tag{7}
$$
这里下极限不再限于满足内侧条件的半径。确实由 (2) 得 $E_B$ 属于[双向条件估计](phase.md#给定全部逐轴选择后的双向界)的对角资料。对 $f_{r,z}$ 所在小盒，$w$ 与其相距固定正距，故
$$
        |\mathbb E E_B(w) E_B(f_{r,z})|
                 \le Cr\,\mathbb E |E_B(f_{r,z})|
                 \le Cr\sqrt{V_r/2}.
$$
选正距的 $u,w$ 使 $(u,w)_{K_0}>0$，这是因为 $K_0$ 非负且无对角项。对 $u(z)\,dz$ 积分，左边下极限至少是该配对的一半。这就给出 (7)。

在没有预先假定 (1) 时，仍得到非零余项必有
$$
             \liminf_{\substack{r\downarrow0\\ r\ \text{满足内侧尺度界}}}
                                     r^2 V_r>0 .
$$
否则沿违例列，由 $r S_r\gtrsim1$ 即满足 (1)，从而与 (7) 矛盾。特别 $K_0(r)=o(r^{-2})$ 时无论磁谱总质量是否有限都必有 $E=0$。若 $K_0(r)=O(r^{-2})$，则要么 $E=0$，要么 (2)、(5)–(7) 全部成立。目前 (6) 只对连续占用的乘积给出精确因子化，没有把两枚来自不同类的圈在同一格点相遇的权同它比较。
