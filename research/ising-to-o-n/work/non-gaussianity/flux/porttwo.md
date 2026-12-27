# 任意距离两枚端口对一处振幅的预测

**研究推导，待复核。** 在[分离小片](portgap.md)的真实割边次数表上，对次数至多二的多项式允许任意位置。用两块半径的正关联消去所有带标量键能的项，使需要检验的量只含原图二点及两枚同号磁腿向一点合并的四点。以下给定量上界，一般情形还差一份尺度估计。

## 整圈的二次多项式

取三维最近邻零场铁磁球面，$N=3,4$，原温度偶周期磁化率端点先取热力学极限。$D$ 是各边长与 $s$ 可比的格长方体。$M$ 为穿过 $D$ 边界的逐实色计数，$\Pi_2$ 为次数至多二的多项式正交投影。写
$$
   G_{uv}=\langle z_u\bar z_v\rangle,\quad
   H_i(u,v)=\langle z_i^2\bar z_u\bar z_v\rangle,\quad
   z=X+\mathrm iY,\qquad
   g_l=G_{0,l e_1},\quad b_l^2=H_0(l e_1,l e_1).
$$
记 $U$ 为内侧端口位置，$i\in D$ 到 $U$ 的距离至少 $c s$。$q_i$ 是任一块平方长度减均值。置
$$
      L(i,u,v)=\min\{H_i(u,v)G_{uv},\
                       H_u(i,v)G_{iv},\ H_v(i,u)G_{iu}\}.
$$
则取 $r=\max(1,\lfloor cs/2\rfloor)$ 有
$$
    \boxed{\quad
       \|\Pi_2 q_i\|_2
         \lesssim s b_r^2+
                 \left(\sum_{u,v\in U}L(i,u,v)^2\right)^{1/2}
         \lesssim s b_r^2+
            s g_r^2\left(1+\sum_{1\le l\le C s}l g_l^2\right)^{1/2}.
         \quad}                                                      \tag{1}
$$
特别第二项至多 $C s g_r^2\sqrt{\log(2s)}$。若在[二叉树的应用](appell.md#所需的估计)中，第一行平方和开根后至多 $C b_R(R/s)^{\rho_1}$，则得到 $k=1$ 的目标二阶界在整个二次多项式子空间上的版本。首项已经足够，因为 $s b_r\lesssim1$。无需假定 W。

## 实色的三角形

取三根正交轴 $X,Y,Z$。对任何三处位置，有
$$
        0\le D(i,u,v):=\langle X_iY_i X_u Z_u Y_v Z_v\rangle
                           \le \tfrac1{16}L(i,u,v) .                \tag{2}
$$
确实，给定 $XY$ 平面的平方半径 $a$，第一块内 $X_i Y_i X_u Y_v$ 的条件均值等于 $z_i^2\bar z_u\bar z_v$ 条件均值的 $1/8$。只须按角展开，$i$ 处两腿同号，另两处只能同时取相反号。这个量非负且随 $a$ 不减。另一块中 $Z_u Z_v$ 的条件均值随 $a$ 不增，两块条件独立。于是[半径正关联](../../os/vector/cluster.md#振幅单调差与正链权)给 $H_i(u,v)G_{uv}/16$ 的上界。轮换三处和三色即得 (2)。

## 消掉标量键能

先在有限图上记 $T(P;x,y)=s_x^\top P s_y$，$P$ 为对称无迹矩阵，$\|P\|_{\rm op}\le C$。$e=uu', f=vv'$ 为两条割边，内端在前。用[实配对](../plateau/port.md#一枚穿过外层的链)，
$$
    |\langle T(P;i,i)T(Q;u,u')T(B;v,v')\rangle|
                                       \lesssim D(i,u,v).           \tag{3}
$$
每对同一矩阵的腿自行相接时系数为迹，故有效的配法只成三角形。对每一种配法，三条线分别取三个不同的实色，得到它的非负权。再把 $u',v'$ 各移一格到内端，用[移动标签 (2)](../twoplane/current.md#移动单个实标签)。矩阵收缩只付固定常数。这也适用于重合的边及端点。

若第三个矩阵换为单位阵 $I$，需扣掉第三份的均值。仍有
$$
    |\operatorname{Cov}(T(P;i,i)T(Q;u,u'), T(I;v,v'))|
                                       \lesssim D(i,u,v).           \tag{4}
$$
为此，左侧取绝对值前是 $P,Q$ 的不变双线性式，正比于 $\operatorname{tr}(PQ)$，在实配对中保留的两份矩阵要么同在一条收缩圈，要么有一个单独取迹。故只须使用复矩阵使前两份为 $z_i^2,\bar z_u\bar z_{u'}$，此时 $\operatorname{tr}(PQ)=4$。对其积 $H$，用 $P_A$ 表 $XY$ 平面的投影、$P_B=I-P_A$。按[两块边比较](../plateau/radial.md#两块边强度)，
$$
          \operatorname{Cov}(H,T(P_A;v,v'))\ge0,\qquad
          \operatorname{Cov}(H,T(P_B;v,v'))\le0.
$$
这里的两枚反号腿已可分处 $u,u'$，给出半径后仍只用同一块内两份角和余弦的 Ginibre 比较。虚部按角反号消失。故两项和的绝对值受第一项减去第二项的 $2/(N-2)$ 倍控制。所得第三个矩阵无迹，按 (3) 即可。若两份键都是标量，所有含 $q_i$ 的联合累积量为零，由共同旋转即得。

## 真实次数的投影

写 $\lambda=(e,a),\ \mu=(f,b)$，$S_\lambda=J_e s_u^a s_{u'}^a$。由[阶乘换元](portpoly.md)，
$$
 \begin{aligned}
    \kappa(q_i,M_\lambda)&=\langle q_i S_\lambda\rangle,\\
    \kappa(q_i,M_\lambda,M_\mu)&=
       \kappa(q_i,S_\lambda,S_\mu)
                      +\mathbf1_{\lambda=\mu}\langle q_i S_\lambda\rangle .
 \end{aligned}
$$
首式至多 $C b_r^2$，可用[局部实色协方差 (3)](portface.md#只移动两根实标签)及轴值比较。次式将 $S$ 中的矩阵按无迹部分和标量分开，用 (3)、(4) 及换序，得
$$
          |\kappa(q_i,M_\lambda,M_\mu)|
                  \le C D(i,u,v)+C\mathbf1_{\lambda=\mu} b_r^2.
$$
用[按次数 Appell 展开](portgap.md#按片数付费)及[偏导平方和](portgrad.md#多项式的二阶能量)，$\|\Pi_2 q_i\|_2$ 至多是上述一阶和二阶累积量各自的全表平方和开根相加乘固定常数。计入每点有界多个方向、颜色，由 (2) 得 (1) 第一个上界。最后 $H_i(u,v)\le C G_{iu}G_{iv}$ 可用[四腿比较 (2)](../../continuity/cut.md#两个交叉配对)在两根腿同点时的结论。对 $u$ 固定，最大范数距离在 $[l,2l)$ 的 $v$ 至多 $C l^2$ 个，按二进档求和再用轴值递减，得 (1) 余下部分。
