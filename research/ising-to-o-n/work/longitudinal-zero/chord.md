# 由端点均值加强球面协方差支配

## 有限图

取[余维二协方差支配](../ising-ii/lorentz.md#任意分量数的协方差支配)的有限图模型，$N\ge3$，单位球面自旋写作 $s_i=(u_i,Z_i,U_i)$，$u_i\in E$，$\dim E=N-2$。权为
$$
 \exp\left(\sum_{i<j}\big[u_i^{\mathsf T} L_{ij} u_j+A_{ij}(Z_iZ_j+U_iU_j)\big]
                 +\sum_i H_i\cdot u_i\right)\prod_i f_i(u_i),
$$
其中 $A_{ij}\ge\|L_{ij}\|_{\rm op}$，场 $H_i$ 任意，$f_i$ 为单位球上连续有界非负对数凹权，配分非零。取任意两个点 $i,j$，允许相同。令 $C_{ij}=\operatorname{Cov}(u_i,u_j)$，$K_{ij}=\langle Z_iZ_j\rangle\ge0$，$M_i=\langle u_i\rangle$。则
$$
 \boxed{\quad
  C_{ij}C_{ij}^{\mathsf T}\preceq K_{ij}^2(I_E-M_iM_i^{\mathsf T}).
 \quad}                                                               \tag{1}
$$
也就是任意单位方向 $d,e\in E$，对 $D=d\cdot u_i$ 和 $B=e\cdot u_j$ 有
$$
          |\operatorname{Cov}(D,B)|\le K_{ij}\sqrt{1-\langle D\rangle^2}.
                                                                        \tag{2}
$$
交换两个点另给一个上界。特别地，对普通各向同性自旋的任意实同轴场，
$$
 |\operatorname{Cov}(X_i,X_j)|\le
    \min\{\sqrt{1-m_i^2},\sqrt{1-m_j^2}\}\langle Y_iY_j\rangle,
 \qquad m_i=\langle X_i\rangle .
                                                                        \tag{3}
$$
无需各点磁化同号。对三维最近邻零场有序平移遍历态，取磁化轴 $X$，由[正场周期逼近](../continuity/face.md)和[红外极限](../continuity/ergodic.md)有
$$
                  a_L/a_T\le\sqrt{1-m^2}.
$$
这比[严格纵横差](../embedding/association/gap.md)中的系数 $\theta_{N-1}(m)$ 小，因为把 $\sqrt u$ 代入该处的二次式得到 $(N-2)u(\sqrt u-1)<0$，这里 $u=1-m^2\in(0,1)$。

## 二态矩阵

先取[三分量易面定理](../ising-ii/lorentz.md#三分量易面定理)的全部假设，包括可有截断的单点对数凹权。用该文的量子逼近，把任意两位的部分迹写成
$$
 T=\begin{pmatrix}
 p&0&0&0\\
 0&q&v&0\\
 0&v&r&0\\
 0&0&0&s
 \end{pmatrix},\qquad L=p+q+r+s>0.
$$
由二次核的 Lorentzian 判据，$|\sqrt{ps}-\sqrt{qr}|\le v$。记两位上的 Pauli 第三坐标为 $T_1,T_2$，第一坐标为 $V_1,V_2$。保留均值，有
$$
 \begin{aligned}
 |\operatorname{Cov}(T_1,T_2)|
 &=4|ps-qr|/L^2
 \le\frac{2v}L\,\frac{2(\sqrt{ps}+\sqrt{qr})}L\\
 &\le \langle V_1V_2\rangle\,\frac{2\sqrt{(p+q)(r+s)}}L
 =\langle V_1V_2\rangle\sqrt{1-\langle T_1\rangle^2}.
 \end{aligned}
$$
中间一步仅用二元 Cauchy。由同一点内的置换对称性，选取哪一位都给出该点平均自旋的同一个均值。对两个点的全部位对平均即可，若遇同一位，用 $1-\langle T_1\rangle^2\le\sqrt{1-\langle T_1\rangle^2}$。再按该文[经典极限](../ising-ii/lorentz.md#有限矩阵和经典极限)令位数趋于无穷，得三分量的 (2)。

## 逐点弦定位

写 $g(x)=\sqrt{1-x^2}$。若 (2) 失败，必要时反转 $e$，使协方差严格超过右端。当前均值 $z=\langle D\rangle$ 在 $(-1,1)$ 内。选择有限数 $B_z$ 满足
$$
                    |g(t)-g(z)|\le B_z|t-z|\qquad(-1\le t\le1).
$$
例如可取 $B_z=2/g(z)$。在任一尚未处理的点上，对下列两个有严格正积分的函数用[弦定位](../ising-ii/lorentz.md#任意分量数的协方差支配)，先将它们乘上全部权并积分其它变量和本点的剩余圆周，
$$
 (D-z) B-g(z)Z_iZ_j\ \pm\ (1+B_z)(D-z).
$$
得到带非负仿射函数的 $N-3$ 次幂的弦测度，归一化后仍满足
$$
 \langle(D-z)B-g(z)Z_iZ_j\rangle'>(1+B_z)|\langle D\rangle'-z|.
$$
因 $|B|,|Z_i Z_j|\le1$，对新均值和新系数 $g(\langle D\rangle')$ 仍有严格反例。若新均值在端点，则 $D$ 为常量，而横向二点非负，故也不可能。这样可逐点继续定位，所用 $B_z$ 只需在当前步骤有限。

对各点的弦，写
$$
 u_i=P_i+R_i q_i t_i,\qquad (Z_i,U_i)=R_i(v_i,w_i),\qquad
 P_i\perp q_i,\quad |q_i|=1,\quad R_i^2=1-|P_i|^2 .
$$
三坐标 $(t_i,v_i,w_i)$ 在单位球面上。按[弦上三分量模型](../ising-ii/annulus/chord.md#弦上的三分量图)，这是允许的易面图。若某个被测端点 $R_i$ 或 $R_j$ 为零，严格反例立即不可能。令 $\alpha=d\cdot q_i$，$t=\langle t_i\rangle$。由三分量结论及 $|e\cdot q_j|\le1$，
$$
       |\operatorname{Cov}(D,B)|\le K_{ij}|\alpha|\sqrt{1-t^2}.
$$
最后一项还有如下几何界，
$$
 \begin{aligned}
 |\langle D\rangle|
 &\le\sqrt{1-\alpha^2}\sqrt{1-R_i^2}+|\alpha t|R_i\\
 &\le\sqrt{1-\alpha^2+\alpha^2 t^2}.
 \end{aligned}
$$
故 $|\alpha|\sqrt{1-t^2}\le g(\langle D\rangle)$，排除严格反例。对 $e$ 取上确界再对 $d$ 用齐次性即得 (1)。

## 两个横向源的导数

设普通各向同性有限图有非负同轴场 $h X$，$N\ge4$，保持[三点核](../embedding/association/response.md)的 $K,H,D=K-H,Q_i$ 记号。外加 $t Y_b$。把 (1) 用在 $X,Y$ 平面。对任意 $a\in\mathbb R$，取测试 $Y_i+ta X_i$，另一端取 $Y_h$。由三角不等式和未受场坐标 $Z$ 的 Ward 恒等式，
$$
 |\operatorname{Cov}_t(Y_i+ta X_i,Y_h)|
 \le m_i(t)\sqrt{1+t^2a^2-(\nu_t Y_i+ta m_i(t))^2},
 \qquad m_i(t)=\nu_t X_i .
$$
由[三点核的旋转公式 (3)](../embedding/association/response.md#按外场求和的横向列)，左侧去掉绝对值后的量为
$m_i(t)-t^2(Q_i(b)+aD_{ib})+o(t^2)$，且 $\nu_t Y_i=t K_{ib}+o(t)$。对 $t^2$ 的系数作比较并对 $a$ 优化得到
$$
 2m_i Q_i(b)\ge D_{ib}^2+
                 \frac{m_i^2}{1-m_i^2}H_{ib}^2.                       \tag{4}
$$
确实令 $z=m_i a$，优化的是 $-2zD_{ib}-z^2+m_i^2(K_{ib}+z)^2$。若 $m_i=0$，由 $h\ge0$、$m_i=K_{ih}$ 及图上正耦合路径的严格横向正性，$i$ 所在连通分量无场，故 $D_{ib}=0$，(4) 仍成立。

对固定 $b$ 的同向非负场图局部极限，(4) 保留。在有序遍历态，令 $d_R$ 如[固定窗与远窗交叉项](response.md#固定窗与远窗的交叉项)，则无须选取共同子列就有
$$
 \liminf_{R\to\infty}2m Q_i(d_R)
       \ge (a_T-a_L)^2+\frac{m^2}{1-m^2}a_L^2.
$$
这些结论给予正纵向振幅更强的必要条件，尚不能说明其必为零。
