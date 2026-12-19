# 至少四分量时纯态固定一个磁化坐标后的支撑函数

固定三维最近邻铁磁 $O(N)$，$N\ge4$，$\beta>0$，令 $X,Y,Z,U$ 为四个正交坐标。记 $\mathcal E$ 为零场平移遍历 Gibbs 态的集合，$m_*=\max_{\nu\in\mathcal E}|\nu(s_0)|$。此集合紧，见[最大相关](../../continuity/maximal.md)。对于 $|b|\le m_*$ 和任意单变量实多项式 $F$，置
$$
 \phi(\lambda)=\max_{\nu\in\mathcal E:\,\nu(Y_0)=b}
     \{\lambda\nu(X_0)+\nu(F(Y_0))\},\qquad\lambda>0 .
$$

**定理。** $\phi$ 对 $\lambda$ 凸、对 $\lambda^2$ 凹，故它在正轴可微。特别是固定 $Y$ 磁化后，上述目标在所有最大化态给相同 $X$ 磁化，随 $\lambda$ 连续，且
$$
 0\le\phi'(\lambda_1)\le\phi'(\lambda_2)
 \le(\lambda_2/\lambda_1)\phi'(\lambda_1)
 \qquad(0<\lambda_1\le\lambda_2).                                      \tag{1}
$$
此处 $F$ 可任意变号，不要求它凹。约束集非空，因为可将实现 $m_*$ 的态整体旋转。结论也适用于连续 $F$，由一致逼近即可。

## 一，稀疏单点权

沿用[淬火变分式](variational.md)的证明。那里的维数条件来自一般两窗改动的比较，这里改用投影上的单点权，所有 $N\ge4$ 均可。具体有三点更改。

* 只用单点改动 $W_j=\exp V_j(Y)$，其中 $V_j$ 为凹实多项式。各类仍在不交的周期位置独立激活，激活率 $s c_j$。额外允许齐次场 $s(\lambda X+\delta Y)$，$\delta\in\mathbb R$。
* (3) 的微分公式中，场项相应改为 $\lambda\nu(X_0)+\delta\nu(Y_0)$。在所有环境上，按 $X,Z$ 转动，新增的权都不改变，故仍有 $s\lambda\sum_j K(i,j)=\langle X_i\rangle$，$K(i,j)=\langle Z_i Z_j\rangle\ge0$。对包含 $X,Y$ 且正交于 $Z,U$ 的 $N-2$ 维子空间 $E$ 用[共同余维二的协方差支配](../../ising-ii/lorentz.md#任意分量数的协方差支配)，所以所有 $E$ 内分量的热方差估计和极限压强关于 $\lambda^2$ 的凹性完全不变。两个横向分量 $Z,U$ 均值恒为零。
* 为实施 Efron–Stein，比较一个新位置在乘权前后的 $X,Y$ 期望。只需沿 $tV_j$ 对 $0\le t\le1$ 积分。全程单点权对数凹，[仿射单点权](../../os/vector/energy.md#仿射单点权)给任一活跃分量与新位置的多项式 $V_j$ 之间的协方差绝对值至多为 $C_j K_t$。给定除 $Z$ 外的投影后，$Z$ 符号仍为零场铁磁 Ising，故 $K_t\le e^{2\|V_j\|_\infty} K_0$。于是该变分式 (4) 对所有 $E$ 内分量都成立。

因此对 $s\to0$、$Ls\to\infty$ 和固定 $\lambda>0,\delta$，[微观极限的磁化确定性](variational.md#微观极限的磁化确定性)给局部随机极限 $\xi$ 的平移不变性和空间平均磁化确定，且其值位于 $E$。这里需要重新说明纯性。任一可出现的 $\xi$ 都可用刚才的有限图逼近，在固定内窗缺陷最终消失。对 $E$ 内的任意固定局部坐标多项式 $P$，上述仿射权论证给
$$
 |\operatorname{Cov}_\xi(P_x,P_y)|
   \le C_P\sum_{u\in x+D,v\in y+D}\xi(Z_u Z_v)
$$
其中 $D$ 是固定支撑。故所有这类多项式的空间平均方差为零，由多项式稠密性，$\xi$ 的遍历分量几乎处处有相同的 $E$ 投影律。用[条件圆周唯一性](../../continuity/face.md#条件圆周)及 $Z,U$ 的空间平均为零，完整态亦相同，故 $\xi$ 平移遍历。

至此压力上界沿用[稀疏变分式](variational.md#压强上下界)，孤立点下界无须旋转，得到
$$
 \max_{\nu\in\mathcal E}
 \left(\lambda\nu(X_0)+\delta\nu(Y_0)+
              \sum_j a_j \log\nu(e^{V_j(Y_0)})\right)
 \quad\text{对 }\lambda^2\text{ 凹}                                      \tag{2}
$$
其中 $a_j=\rho_j c_j$ 是任意非负常数。对 $\lambda$ 的凸性直接由上确界得到。特别注意 (2) 的每一项都在同一个遍历态下先取期望再取对数，不能先对遍历分量混合。

## 二，去除凹性限制

取 $C\ge0$ 充分大使 $F(Y)-CY^2$ 在 $[-1,1]$ 凹。在 (2) 中取三类权的指数
$$
 \epsilon (F(Y)-CY^2),\qquad +\sqrt{2C\epsilon}\,Y,\qquad
 -\sqrt{2C\epsilon}\,Y
$$
及系数 $1/\epsilon,1/(2\epsilon),1/(2\epsilon)$。对每个固定 $\epsilon>0$ 先作 (2)，再送 $\epsilon\downarrow0$。由有界性，对所有概率律一致地
$$
 \frac1\epsilon\log\nu(e^{\epsilon(F-CY^2)})
 +\frac1{2\epsilon}\sum_{\pm}\log\nu(e^{\pm\sqrt{2C\epsilon}Y})
 \longrightarrow\nu(F)-C\nu(Y)^2 .
$$
取 $\delta=2Cb$ 并减去常数 $Cb^2$，故 $\lambda\nu(X)+\nu(F)-C(\nu(Y)-b)^2$ 在所有纯态上的最大值对 $\lambda^2$ 凹。令 $C\to\infty$，紧性给约束最大值，证明 (1)。

## 三，具有平面角逼近的最大化态

固定 $\lambda>0$，约束变分式中至少有一个最大化态 $\eta$ 可由有限图逼近，使各图在 $X,Z$ 平面角上只有非负 $X$ 场。更准确地说，给定各点其余坐标，平面半径为 $r_i=(X_i^2+Z_i^2)^{1/2}$，平面角的条件律是铁磁 XY，耦合 $\beta r_i r_j$，场为 $s\lambda r_i$。这一步只要求存在一个这样的最大化态，未声称所有最大化态的有限图逼近都已知。

先固定 (2) 中的输入。取上述有限图局部极限，在[淬火压强导数上界](variational.md#压强上下界)里只会用到这些可逼近的遍历态。相应的最大值能在这些态中实现。确切地，将所有具备所述平面角逼近的遍历态构成集合 $\mathcal E_+$，其中局部场趋零，有限图取本节允许的正场、附加 $Y$ 场和单点权。由对角选取和 $\mathcal E$ 的紧性，此集合闭。导数上界中的积分不超过目标在 $\mathcal E_+$ 的最大值，孤立点下界却对整个 $\mathcal E$ 有效，故两个最大值相同。随后取 $\epsilon\downarrow0$ 和 $C\to\infty$ 都可保持 $\mathcal E_+$，由紧性即得。

若 $\eta(X_0)>0$，则每个 $l\ge1$ 都有 $\eta((X_0+\mathrm i Z_0)^l)>0$。事实上 $\eta(Z_0)=0$，混合性给相距足够远的 $l$ 个点的复乘积正均值。沿固定路径用[搬运正电荷](harmonic.md#搬运正电荷)即可，该证明只用上述条件圆周及单点边缘绝对连续，与其余坐标数目无关。

更一般地，最大化态的磁化向量只能位于 $XY$ 平面，且 $X$ 分量非负，因为绕 $Y$ 轴的整体正交变换不改变约束和 $F(Y)$ 项。当 $\eta(X_0)>0$ 时，[条件圆周和整数电荷](../charge-axis.md)因此给**每一个**最大化态
$$
 \eta((X_0+\mathrm i Z_0)^l)\ge |\eta(s_0)|^{l^2-l}\eta(X_0)^l .
$$
这个推论不需要第三节的逼近性质。用约束支撑斜率的连续性与高次球谐的相邻零点，见[磁化长度的分离](../../continuity/sphere.md#高次球谐排除这段区间)。
