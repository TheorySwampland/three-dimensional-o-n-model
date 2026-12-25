# 零磁化时，支撑上的逆元由矩阵本身决定

研究推导，待复核。三维最近邻球面，$N\ge3$，固定 $\beta>0$，假定 $m_*(\beta)=0$。下文使用[零场方阵](resonance.md)，用 $\mathbb H$ 时保留三轴，也可在 $N=4,6$ 分别用 $\mathbb C,\mathbb R$ 保留全部轴。普通边标签取两端指示和强度 $\beta r_i r_j$，$r_i$ 为保留的内轴半径。可另加单点标签，取任一非负有界连续的半径函数作其强度。每个允许的高斯元的模方均值为一。行和列的总数相同，但随机。

## 结果

令 $X$ 为偶周期盒零场矩阵，$C=X^{-*}$，取
$$
 \begin{aligned}
     R_t&=t(XX^*+t^2 I)^{-1},\qquad S_t=t(X^*X+t^2 I)^{-1},\\
     C_t&=(XX^*+t^2 I)^{-1}X,\qquad
     G_t=\begin{pmatrix}tI&X\\-X^*&tI\end{pmatrix}^{-1}
          =\begin{pmatrix}R_t&-C_t\\ C_t^*&S_t\end{pmatrix}.
 \end{aligned}
$$
固定一个矩阵元的位置，包括行和列各自在其点及标签内的编号。不存在时将该位置的读数补零。先取在支撑上的位置，即行点是列标签的一个端点。则
$$
 \boxed{\qquad
      (C_t)_{ia}-C_{ia}\longrightarrow0\quad\text{依概率},
             \qquad L\to\infty,\quad t\downarrow0 .
       \qquad}                                                      \tag{1}
$$
两个参数可按任意相对速度变化。这不是在按 $t$ 改权的矩阵律下取极限。下面的证明先比较一次微分，再用高斯分部得到二次矩等号。用[沿路添行列](palm.md)，(1) 对偏离支撑的位置也成立，并在无限环境中给出可测的逆。

## 有限图上的体积代价

写 $V=L^3$，$F_t=\det(XX^*+t^2 I)$，$F_0=\det(X^*X)$，记
$$
                   p_L(t)=V^{-1}\log\mathbb E(F_t/F_0)^2 .
$$
则
$$
        \boxed{\qquad
   \frac{t}{V}\mathbb E(\operatorname{tr}R_t+\operatorname{tr}S_t)
                \le p_L(t)=o(t) .
        \qquad}                                                    \tag{2}
$$
第一步逐奇异值用 $x/(1+x)\le\log(1+x)$ 再用 Jensen。第二步给定外坐标，用[两边分配场 (1)](split.md#两边独立给参数)的两份参数都取 $a_i=b_e=t$。长方阵求和只取行列数相同、$F_0>0$ 的部分即为当前读数，因方阵上 $F(t,t)=F_t$。因此
$$
 p_L(t)\le C t^2+
     V^{-1}\log\mu_{0,L}\exp\left(2t\sum_i
              \left(1+\tfrac12\sum_e c_e v_{e,i}\right)u_i^1\right),
                                                                    \tag{3}
$$
其中 $\mu_{0,L}$ 是原球面零场律，$u_i^1$ 为内轴单位方向的第一坐标。括号中 $c_e$ 指各标签强度，$v_{e,i}$ 指其列在 $i$ 的值。右侧指数是平移求和的有界局部读数，关于第一轴为奇。最后的对数项除以 $t$ 至多是倾斜后的相应导数。任何 $t\to0,L\to\infty$ 下的倾斜律局部极限都是原平移不变 Gibbs 态，因为固定窗内倾斜相互作用一致趋零。内轴半径为零的间断集由单点有限能量可略。由[零磁化时的平移不变态分类](../../input/README.md#哪些温度必须分清)，导数趋零。故得 (2)。

## 一次局部变换

把所选位置按格平移，同时改变这些元。每格至多一项，每行每列也各至多一项。对每个存在的所选元，用小写字母
$$
             z=X_{ia},\quad c=(C_t)_{ia},\quad
             r=(R_t)_{ii},\quad s=(S_t)_{aa}.
$$
此处 $i,a$ 指单个有编号的行列，$r,s$ 是非负实数。取光滑紧支向量函数 $g(z,c,r,s)$，值在 $\mathbb F\simeq\mathbb R^\delta$。只在所选元上给速度 $B_{ia}=g(z,c,r,s)$，其余元不动。$\|B\|_{\rm op}\le\|g\|_\infty$。各实坐标内积用 $\langle\cdot,\cdot\rangle$，单元上记作点积。

只将 $z$ 沿 $\xi\in\mathbb F$ 微分，分块逆式给
$$
       dc=rs\xi-c\bar\xi c,\qquad
       dr=-2r\, c\cdot\xi,\qquad ds=-2s\,c\cdot\xi .                 \tag{4}
$$
因而散度减高斯项为
$$
        \operatorname{div}B-\delta\langle X,B\rangle
                     =\sum_{\rm 所选}\ell(z,c,r,s),
$$
其中 $\ell$ 是固定光滑紧支函数。另有
$\nabla\log F_t=2 C_t$，梯度限制在允许元上。置
$$
       J_t=4\langle C_t,B\rangle+
                         \operatorname{div}B-\delta\langle X,B\rangle.
$$
逐行列表，在允许元的实坐标上沿 $B$ 流动时间 $u$，记 $\Phi_u X$ 为结果。速度有界，固定 $t>0$ 时有全局可逆光滑流。设 $\varphi$ 是自由高斯密度。由 (4)，$J_t$ 是所选各元上同一紧支函数的和。则 $|u|\le c_g t$ 时
$$
 \left|
 \log\frac{ F_t(\Phi_u X)^2\,\varphi(\Phi_u X)\,|\det_{\mathbb R}D\Phi_u(X)|}
              {F_t(X)^2\,\varphi(X)}
        -u J_t(X)\right|
     \le C_g u^2\left(V+\frac{\operatorname{tr}R_t+
                                         \operatorname{tr}S_t}{t}\right).
                                                                    \tag{5}
$$
确实对数的瞬时导数是 $J_t(\Phi_u X)$。每个位置函数的一阶导数都一致有界。对 $z$ 的速度直接求和至多 $C_gV$。另三项的速度绝对值之和至多常数倍 $\|\dot G_t\|_1$，这里是奇异值的一次和，因每一组所选元的行列不重复。又
$$
       \|\dot G_t\|_1\le \|G_t\|_{\rm HS}^2\|B\|_{\rm op},\qquad
       \|G_t(X)\|_{\rm HS}^2=
                 (\operatorname{tr}R_t+\operatorname{tr}S_t)/t .
$$
沿这段流，矩阵改动的算子范数至多 $t/2$，$\|G_t(X)\|_{\rm op}\le1/t$，故新的 Hilbert–Schmidt 范数至多原值两倍。这证明 (5)，四元数情形也可一律用实矩阵化。

在 $\mathbb E(F_t/F_0)^2$ 的分子作这一换元。每组行列表上只要存在可逆矩阵，奇异集的高斯测度即为零，不影响换元。对换元后的密度比用 Jensen 及 $F_t/F_0\ge1$，得到
$$
          V p_L(t)
             \ge u\,\mathbb E J_t
                  -C_g u^2 V(1+p_L(t)/t^2).
$$
取 $u=\pm c_g t$，有
$$
                     V^{-1}|\mathbb E J_t|
                           \le C'_g(t+p_L(t)/t)=o(1).               \tag{6}
$$
而在原零场密度下直接用高斯分部，
$$
         \mathbb E[4\langle C,B\rangle+
                    \operatorname{div}B-\delta\langle X,B\rangle]=0 .
$$
这里 $F_0^2$ 是多项式。由平移不变性减去 (6)，在一个指定元存在的事件 $A$ 上得到
$$
              \mathbb E\,\mathbf1_A(C_{ia}-c)\cdot g(z,c,r,s)
                                   \longrightarrow0 .              \tag{7}
$$

## 从一次到二次

支撑上的 $c$ 在 $L,t$ 中一致紧。固定行列表和其余元，$z$ 的零场条件密度是高斯乘 $F_0^2$ 再归一，至多 $C_\delta(1+|z|^4)e^{-\delta|z|^2/2}$。事实上 $F_0$ 是常数或 $\lambda|z-b|^2$，$\lambda>0$，由删去这一行列后的 Schur 补即知，退化的补块可用极限。$F_t$ 由全部方子阵的 Gram 行列式非负求和得到，所以是
$\lambda'|z-b'|^2+d'$，$\lambda',d'\ge0$，也允许常数。这一展开可在 $XX^*$ 上先按主子式，再按列上的秩一系数作。故 $|c|\le1/|z-b'|$ 或为零，给出紧性。原 $C_{ia}$ 还有一致四阶矩，由条件权 $|z-b|^4$ 消去四次分母即得。

沿任一联合收敛子列，仍用 $z,C_{ia}$ 表示极限，记 $c_*$ 为 $c$ 的极限变量。由 (2) 得 $r,s$ 在极限中为零。于是 (7) 给
$$
               c_*=\mathbb E[C_{ia}\mid z,c_*,A]\quad\text{在 }A\text{ 上}.
                                                                    \tag{8}
$$
特别 $c_*$ 平方可积。在 (6) 的每格式上取同样的极限，再用 (4)，得对任意光滑紧支 $g=g(z,c_*)$
$$
   \mathbb E\,\mathbf1_A\left[(4c_*-\delta z)\cdot g+
      \operatorname{div}_z g-
         \operatorname{tr}_{\mathbb R}\big(D_c g\circ
                             (\xi\mapsto c_*\bar\xi c_*)\big)\right]=0.
$$
可在 $r,s$ 上乘一个原点附近为一的截断。取 $g=c_*$ 再作大球截断，令截断半径趋于无穷。所需导数一致有界，故由二次可积合法。映射 $\xi\mapsto c_*\bar\xi c_*$ 的实迹为 $(2-\delta)|c_*|^2$。于是
$$
         (\delta+2)\mathbb E\,\mathbf1_A |c_*|^2
                    =\delta \mathbb E\,\mathbf1_A z\cdot c_* .
$$
同一等式对 $C_{ia}$ 也成立，由零场高斯分部或条件密度 $|z-b|^4$ 直接计算。两处右侧由 (8) 相同，故条件均值损失的二次矩为零，即 $C_{ia}=c_*$ 几乎处处。这对任意子列成立，证明 (1)。
