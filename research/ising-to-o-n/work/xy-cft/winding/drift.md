# 两色标记的角流与柱曲率

**研究推导，待复核。** 在有限铁磁 XY 图取两张支撑不交的非负场 $u,v$，都指向单位向量 $e$，写 $h=u+v$。设图连通，取 $f_i\in\{0,1\}$ 使 $u_i=h_i f_i$。按垂直于 $e$ 的分量 $Y$ 置 $K_{ij}=\langle Y_iY_j\rangle$，$m_i=\langle s_i\cdot e\rangle$，$T=u^{\mathsf T}Kv$。下文先在任意有限图上给出能量等式，再在三维曲率纪录处定位主项。

## 两个终点标签

取两正交坐标使 $e=(\cos\varphi,\sin\varphi)$，$0<\varphi<\pi/2$，$w=\sin\varphi\cos\varphi$。在
$s_i=(a_i\sigma_i,b_i\tau_i)$ 中取 $a_i=\cos t_i$、$b_i=\sin t_i$，$0\le t_i\le\pi/2$。沿用[两色的标记路](../../continuity/scalar-variance/transport.md)及[伴随输运](../../continuity/scalar-variance/adjoint.md)，置
$$
\begin{aligned}
 \ell_i&=h_i\cos\varphi,\qquad r_i=h_i\sin\varphi,\qquad
 x_i=a_i M_i,\quad y_i=b_i N_i,\quad V_i=M_iN_i,\\
 p_i&=M_i[\ell f]/M_i,\qquad z_i=N_i[r f]/N_i,\qquad
 q_i=\ell_i y_i,\quad q'_i=r_i x_i,\quad A_{ij}=J_{ij}y_i x_j .
\end{aligned}
$$
$M_i,N_i$ 为给定全部 $t$ 的两组 Ising 符号均值，$p_i,z_i$ 分别为标记终点在第一组场上的概率。任选各边方向，置
$$
 c_{ij}=A_{ij}+A_{ji},\qquad j_{ij}=A_{ij}-A_{ji},
 \qquad \nabla_{ij}g=g_i-g_j,\qquad \bar g_{ij}=(g_i+g_j)/2 .
$$
特别 $j_{ij}$ 是给定振幅后 $J_{ij}\sin(\theta_i-\theta_j)$ 的条件均值。写 $\sum_{ij}$ 时对边的两个方向求和，$\sum_e$ 时只按选定方向求一次。

有
$$
 \boxed{\quad
 \mathbb E\sum_{e} c_e|\nabla_e p|^2+
       \mathbb E\sum_i(q_i+q'_i)(p_i-f_i)^2=2wT .
 \quad}                                                           \tag{1}
$$
$z$ 也满足完全相同的式子。此外，两种标签之差给出一个在振幅律下散度为零的向量场。对任意光滑 $H(t)$，
$$
             \mathbb E\sum_i V_i(p_i-z_i)\partial_i H=0 .            \tag{2}
$$

事实上，[能量式 (2)](../../continuity/scalar-variance/adjoint.md)给第一项等于
$\mathbb E\sum_i(2q_i f_i p_i-(q_i+q'_i)p_i^2)$。加上第二项，由 $f_i^2=f_i$ 及 $\mathbb E q_i=\mathbb E q'_i=w h_i m_i$，得到 $2\mathbb E\sum_i q'_i f_i(1-p_i)$，即 $2wT$。对 $z$ 换色即可。(2) 由[同一角导数的两种写法 (3)](../../continuity/scalar-variance/transport.md)相减。这里可以先给每点加同方向趋零正场，分别归入 $f=1,0$ 的标签，最后用有界收敛。场不恒零及正权连通保证开象限内各点分母为正。

## 确定截面与实际开路

取任意实表 $g$，在 $u$ 的支撑上为零，在 $v$ 的支撑上为一。则
$$
 \boxed{\begin{aligned}
   2wT
     &= \mathbb E\sum_{ij} A_{ij}\nabla_{ij}g\,(p_j-z_i)\\
     &= \mathbb E\sum_e \nabla_e g
       \left[j_e(\bar p_e-\bar z_e)-\tfrac12c_e\nabla_e(p+z)\right].
 \end{aligned}}                                                     \tag{3}
$$

确实，把 $Bp=q f$ 和 $B'z=q'f$ 分别与 $g$ 配对，将算子移到 $g$ 上。导数项为零，源端为零，余下两项分别给
$\mathbb E\sum_{ij} A_{ij}\nabla_{ij}g\,p_j=\mathbb E\sum_i q'_i g_i p_i=wT$
及 $\mathbb E\sum_{ij} A_{ij}\nabla_{ij}g\,z_i=-wT$。按无向边合并即得第二行。

第一行还能逐边读取。按权 $u_aK_{ab}v_b/T$ 取端点 $a,b$，然后按[一条标记开路](../../continuity/real-wick.md)取从 $a$ 到 $b$ 的路 $\gamma$。以 $n_{ji}$ 记该路走 $j\to i$ 的次数，允许重访。则
$$
 \mathbb E[A_{ij}p_j(1-z_i)]=wT\,\mathbb E_\gamma n_{ji},
 \qquad
 \mathbb E[A_{ij}(p_j-z_i)]=wT\,\mathbb E_\gamma(n_{ji}-n_{ij}).       \tag{4}
$$
对第一式，展开 $x_jp_j$ 与 $y_i(1-z_i)$ 的两条标记路，分别反转第一条及保留第二条，中间放指定的一次 $j\to i$ 跳步。两个条件配分分母由振幅密度消掉。和[在指定点拼路](../../continuity/scalar-variance/visit.md#一在指定点拼路)相比，两条路在所指定的一步两端都保留了起始振幅。因此在每一点，余图两色次数为 $2d,2b'$，两条路访问次数为 $k,l$ 时，只留下原余图矩乘
$1/[2^{k+l}(d+b'+1)_{k+l}]$。这里 $(a)_n$ 是上升阶乘。这正是拼成一条路的配对权，另有边权 $J_{ij}$ 和端角因子 $w$。反向拆开每个指定步可唯一恢复两路，得到第一式。交换两个源，反转整条路再相减得第二式。

## 大尺度上的反对称项

对有界加权度和有界场，振幅 FKG 给
$$
      \mathbb E A_{ij}\le w J_{ij} m_i m_j .                        \tag{5}
$$
这里 $y_i$ 随各 $t$ 不减，$x_j$ 随各 $t$ 不增，其均值分别为 $\sin\varphi\,m_i$、$\cos\varphi\,m_j$。故由 (1)、(3)，
$$
 \left| 2wT-\mathbb E\sum_e j_e\nabla_e g(\bar p_e-\bar z_e)\right|
    \le 2w\sqrt{T\sum_{e=ij}J_{ij}m_i m_j|\nabla_e g|^2}.            \tag{6}
$$
另有退化轴极限。将 $A_{ij},q_i,q'_i,c_e,j_e$ 同除以 $w$，使 $\varphi\downarrow0$。此时 $x_i$ 是给定振幅后的普通纵向均值，第二色为零场 Ising，写 $L_{ia}=b_i b_a\mathbb E_t[\tau_i\tau_a]$。有
$$
 A_{ij}/w\to J_{ij}(Lh)_i x_j,\quad
 z_i\to(Lu)_i/(Lh)_i,\quad
 q_i/w\to h_i(Lh)_i,\quad q'_i/w\to h_i x_i .
$$
这里 $\mathbb E_t$ 表示给定振幅。由第二色的零场线性响应及标记核在零场等于真实二点即得。固定有限图上归一后的各量一致有界，$Lh$ 在开象限逐点为正。

现在取三维 $\beta_\chi$ 的标准柱，假设自由态有[非零全格距极限](../normalization.md)，沿无界曲率纪录 $T=T_R$。令 $g$ 在中间一半柱段作线性过渡，其余恒定。由[一臂增益 (1)](../charge/soft.md)，此段 $m_i\le C a_R T^{(1-\delta)/2}$，其中 $\delta>0$。又 $R a_R^2\to0$，见[严格指数](../endpoint/strict.md)。于是
$$
 \boxed{\quad
  \frac1{2wT}\mathbb E\sum_e j_e\nabla_e g(\bar p_e-\bar z_e)
       =1+O\!\left(\sqrt{R a_R^2/T^\delta}\right).
 \quad}                                                             \tag{7}
$$
特别，记 $D$ 为 $g$ 改变的边集，由 $|j_e|\le c_e$ 及 Cauchy 有
$$
      \mathbb E\sum_{e\in D} c_e|\bar p_e-\bar z_e|^2
                \ge c w\, T^{1+\delta}/(R a_R^2).
$$
两个标签各自的空间梯度在同一权下只有 $O(wT)$ 的平方和。上述估计一致于所选坐标。尚需排除一个在振幅律下满足 (2)、空间变化受 (1) 控制、又与真实反对称流保持 (7) 所示强配对的终点差。单用 (1) 控制梯度并不控制这个差本身。
