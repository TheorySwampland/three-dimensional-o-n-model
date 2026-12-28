# 方格和菱形的角流环量与两色配对

**研究推导，待复核。** 取三维临界全格自由 XY 和 W。沿用[四个全等扇区](quarter.md#两张相对半平面的二次型)的向量 $p_j,q_j$ 及中心 $c_0$，$j\ge1$。此处 $P,Q$ 是空间差而非投影，
$$
     P_j=s_{c_0+p_j}-s_{c_0-p_j},\qquad
     Q_j=s_{c_0+q_j}-s_{c_0-q_j}.
$$
用两种中心和尺度
$$
\begin{array}{c|c|c|c|c}
 \tau&c_0&p_j&q_j&k_\tau(j)\\ \hline
 D &(e_1+e_2)/2&(j-1/2)(e_1+e_2)&(j-1/2)(e_1-e_2)&2j-1\\
 F &0&j e_1&j e_2&j
\end{array}
$$
取 $H_j=P_j\cdot Q_j/4$，$R_j=\det(P_j,Q_j)$。记 $\epsilon_{12}=1,\epsilon_{21}=-1$，$\epsilon_{11}=\epsilon_{22}=0$。下标 $a,b$ 作内部颜色。$J_i$ 为连续角流。

## 反对称项的系数

在任意互离混合核和固定阶位置差商中有
$$
 \boxed{\quad
    a^{-3}R_j\ \longrightarrow\
              d_\tau(j)\,(\partial_1J_2-\partial_2J_1),
 \qquad d_\tau(j)=
     \begin{cases}
       -(2j-1)F_1((2j-1)e_1),&D,\\
       2jF_1(j(e_1+e_2)),&F .
     \end{cases}
       \quad}                                                       \tag{1}
$$
$a$ 在 (1) 表格距。两种系数均非零，同一类型中符号固定。这里 $F_i$ 是[弦的流投影](length.md#结论)。

证明用四条定向弦。取 $u=q_j-p_j,\ v=-p_j-q_j$，以 $c_0+p_j$ 为起点按 $u,v,-u,-v$ 行进。令 $Z_w(x)=\det(s_x,s_{x+w})$。逐弦展开得
$$
        R_j=\big((1-\tau_v) Z_u+(\tau_u-1) Z_v\big)(c_0+p_j).
$$
固定格向量 $w$ 在这张格面内时，$a^{-2}Z_w\to F(w)\cdot J$，含位置差商，见[面对角的处理](wall.md#单面元和方格边)。因此上式给
$$
   (u\cdot\nabla)(F(v)\cdot J)-(v\cdot\nabla)(F(u)\cdot J).
$$
$D$ 的两弦为负向第二、第一轴，$F$ 的两弦为 $j(-e_1+e_2), j(-e_1-e_2)$。代入即得 (1)。特别方格周长四时 $d_D(1)=-1/\beta_\chi$。此时的环量本身就是四条原格键流的带号和除以 $\beta_\chi$。

## 四个颜色指标

固定 $j,m$。给高度零的读数加撇号表示将其平移 $n e_3$。置
$$
 \begin{aligned}
    \alpha_{jm}
       &=4(A_\tau:A_\tau) C_T L_{S_{k_\tau(j)}}L_{S_{k_\tau(m)}},\\
    \gamma_{jm}
       &= C_J d_\tau(j)d_\tau(m)>0 .
 \end{aligned}
$$
$S_k$ 为[星形](star.md)的同型读数。则
$$
 \boxed{\quad
 \lim_{n\to\infty} n^6 E[P_j^a Q_j^b (P_m^c Q_m^d)']
     = \alpha_{jm}\delta_{ab}\delta_{cd}
                     +\gamma_{jm}\epsilon_{ab}\epsilon_{cd}.
       \quad}                                                       \tag{2}
$$

确实在格点有
$$
       P_j^a Q_j^b=2 H_j\delta_{ab}
                          +\tfrac12 R_j\epsilon_{ab}+U_j^{ab},
$$
其中 $U$ 是内部对称无迹的二荷项。由[单色处理](quarter.md#读到的系数)和[非零偶荷的余幂](color.md)，$m_s(U_j^{ab})=O_j(s^{-3-\eta})$，并有 $a^{-3}H_j\to L_{S_{k_\tau(j)}}T^E(A_\tau)$。各个实颜色分量用单位向量极化即可，固定的整体二阶差分照常保留余幂。不同内部表示的混合配对为零。对环量，由[流二点](noether.md#反对称化及定号)
$$
  \begin{aligned}
   \langle(\partial_1J_2-\partial_2J_1)(e_3)
            (\partial_1J_2-\partial_2J_1)(0)\rangle
       &=(-\partial_1^2 K_{22}-\partial_2^2 K_{11}
                          +2\partial_1\partial_2 K_{12})(e_3)\\
       &=(4+4-4)C_J=4C_J ,
  \end{aligned}
$$
其中 $K_{ab}(x)=\langle J_a(x)J_b(0)\rangle$。由此得 (2)。

## 扇区二次型的正阈值

在[扇区二次型 (4)](quarter.md#两张相对半平面的二次型)中，以 $P_1,P_m'$ 代表第一对相对射线上的两枚差。第二对射线使用同式的 $Q_1,Q_m'$。定义
$$
   Z_\pm(n,m)=\tfrac12 E\!\left[
      (P_1^1(P_m^1)'\pm P_1^2(P_m^2)')
      (Q_1^1(Q_m^1)'\pm Q_1^2(Q_m^2)')\right].
$$
对 $Z_+$ 只需两对射线各自的点积。对 $Z_-$ 可同乘内部反射矩阵 $\operatorname{diag}(1,-1)$。按该文 (1)、(4)，它们也是同一个 $W_K$ 上的两个实二次型，射线函数换成上述两项之和或差，归一因子为 $1/(2\operatorname{Tr}K^4)$，再撤中心条件和有限盒。式 (2) 给
$$
       n^6 Z_\pm(n,m)\longrightarrow\alpha_{1m}\pm\gamma_{1m}.
                                                                    \tag{3}
$$
还可把 $Z_+$ 中的两个点积都换成行列式。该式的极限仍为 $\alpha_{1m}+\gamma_{1m}$，由收缩 (2) 得到。

取充分大的固定 $m$，则 $L_{S_{k_\tau(m)}}>0$。由[一圈的精确系数](star.md#最近邻的精确关系)，$L_X=2 L_{S_1}$。所以
$$
  L_X>0\quad\Longleftrightarrow\quad
         \lim_{n\to\infty} \frac{n^6 Z_+(n,m)}{C_J d_\tau(1)d_\tau(m)}>1.
                                                                    \tag{4}
$$
分母严格为正且完全由角流读出。只得 $Z_+$ 非负不足以判定 (4)。若对 $Z_-$ 得到 $n^6 Z_-$ 的非负上极限，则已足够。该充分条件比所求的正号强，尚未证明它成立。
