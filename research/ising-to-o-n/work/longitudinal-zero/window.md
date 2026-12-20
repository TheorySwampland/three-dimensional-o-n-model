# 任意有限窗的稀疏观测

在[停止估计](stop.md)的模型和读数条件下，固定 $T>0$，在 $C_R=[0,R)^3\cap\mathbb Z^3$ 取 $L=\lfloor TR\rfloor$ 个独立均匀位置，允许重复。每次在抽到的位置 $x$ 记录一种结果 $b$，给定自旋后的概率为 $P_{b,x}$。所有概率为固定有限窗的投影多项式，有统一正下界，每种结果的似然均为正连续对数凹单点权的乘积。该投影空间 $E$ 含磁化轴，维数至多 $N-2$。实际依赖的投影方向可以更少。

**定理。** 对任何满足[停止重叠定理](overlap.md)两项条件的实目标 $H_R$，
$$
              \boxed{\qquad
                  \mathbb E|\mathbb E(H_R\mid\omega)|^2\to0 ,
              \qquad}                                                 \tag{1}
$$
其中 $\omega$ 是全部 $L$ 次记录。特别可取[有限窗自由场极限](moment.md)中任一涂抹场，若它的长波向量正交于全部 $[P_b]$。任一固定有限组这样的场的线性组合也适用。抽样强度 $T$ 在 $R\to\infty$ 时固定，可以在事后任意增大。

以下证明去掉停止。这一步用到两点。未受场核的行和是一个横向自由场与一个局部自旋的混合读数，其低频不能由记录预测。而行和的剩余部分，可通过两份后验的横向重叠控制。再用逐项非负性和略高于二阶的核积分界，排除由少数行导致的算子范数增大。

## 停止后两份横向自旋的重叠

沿用[停止估计](stop.md#记录及停止)的 $\Lambda_R,K,G,\mathcal K,\tau$，固定 $B>C_0+1$ 和 $M>1$。在真实记录下按停止后的 $\mu_\tau$ 抽取两份条件独立自旋，记其联合边缘为 $\sigma_R$。以下写
$$
     z_i=Z_i/R\quad (i\in\Lambda_R),\qquad
     q_R=\langle u,u'\rangle,
$$
后者仍是记录信号的重叠。$z'$ 对应第二份自旋。令 $P_l^\Lambda$ 在 $[-1,2)^3$ 上按边长 $2^{-l}$ 的二进小盒取平均，$Q_l^\Lambda=I-P_l^\Lambda$，对各格向量使用通常欧氏内积。则
$$
   \lim_{l\to\infty}\limsup_R
        \mathbb E_{\sigma_R}|\langle Q_l^\Lambda z,z'\rangle|=0.      \tag{2}
$$

先证相应的依概率收敛。对任一只依赖两份样本的事件 $A$、$\epsilon>0$ 和 $K_*>0$，
$$
 \sigma_R(A)\le
    \epsilon+C_{B,T} K_*^{-2}
           +\epsilon^{-1}e^{T K_*}(\nu\otimes\nu)(A).                  \tag{3}
$$
真实记录下 $D_\tau<\epsilon$ 的概率至多为 $\epsilon$。由[停止重叠二阶界 (3)](stop.md#记录及停止)，$|q_R|>K_*$ 的概率至多为第二项。在其余事件上，$\sigma_R$ 只需估计
$$
    \epsilon^{-1}\int\mathbf1_{A,\,|q_R|\le K_*}\,
                  L_{s,\tau}L_{s',\tau}\,d\nu(s)d\nu(s')d\gamma .
$$
对固定两份样本，$L_{s,\tau}L_{s',\tau}/(1+q_R/R)^\tau$ 的参考期望为一，故有 (3)。由[独立原律的投影重叠 (2)](overlap.md#二进坐标与重叠)，$\langle Q_l^\Lambda z,z'\rangle$ 在 $\nu\otimes\nu$ 下按所示极限二阶趋零。对其超过任一正阈值的事件应用 (3)，先送 $R,l$，再送 $K_*$，最后送 $\epsilon$ 到零，即得依概率收敛。

又由 $\mu_\tau(zz^{\mathsf T})=\mathcal K_\tau$，
$$
    \mathbb E_{\sigma_R}\langle Q_l^\Lambda z,z'\rangle^2
       =\mathbb E\|Q_l^\Lambda\mathcal K_\tau Q_l^\Lambda\|_{\rm HS}^2
       \le\mathbb E J_\tau\le C_{B,T}.
$$
因此得到 (2)。

## 横向核行和的强收敛

以 $e_i=R^{-3/2}$ 为常数向量，$\|e\|^2=27$，令 $W=\langle e,z\rangle$。这是盒 $[-1,2)^3$ 上的正常化横向自旋场。要证
$$
                 \mathbb E\|(\mathcal K_\tau-\mathcal K_0)e\|^2
                           \longrightarrow0.                         \tag{4}
$$
先取 $Q_l^\Lambda$ 分量。两份后验样本给出
$$
          \mathbb E\|Q_l^\Lambda\mathcal K_\tau e\|^2
             =\mathbb E_{\sigma_R}\big[
                         \langle Q_l^\Lambda z,z'\rangle W W'\big].
$$
在 $|WW'|$ 有界部分用 (2)。在其余部分用 Cauchy 及上述重叠二阶界。因为两份样本各自边缘正好为原律，$W,W'$ 的各固定阶矩一致有界，故 $(WW')^2$ 一致可积。于是该式在先 $R$ 后 $l$ 的极限为零。对 $\mathcal K_0$ 可直接用 Jensen，因其为 $\mathcal K_\tau$ 的真实期望。

固定 $l$，对 $P_l^\Lambda$ 的任一归一化盒基向量 $v$，有
$$
    \langle v,(\mathcal K_\tau-\mathcal K_0)e\rangle
       =\mu_\tau\big(W\langle v,z\rangle-\nu(W\langle v,z\rangle)\big).
$$
括号内目标满足[停止重叠定理](overlap.md)的假设。事实上由[有限窗联合自由场](moment.md)有联合收敛和所有混合矩收敛，$Z$ 反号保证横向自旋场与所有 $P_b$ 的极限正交，故独立。两个横向盒坐标乘积减均值后仍独立于整组信号坐标。由该定理，右边在二阶趋零。固定 $l$ 只有有限个坐标，结合高频结论即得 (4)。

## 排除越界

写 $r_i=\int_j G_{ij}(\tau)$，$r_i^0=\int_j G_{ij}(0)$。注意 $\mathcal K_\tau e$ 的第 $i$ 坐标为 $R^{-3/2}r_i$，所以 (4) 就是
$$
                   \mathbb E\int_i |r_i-r_i^0|^2\to0 .
$$
因 $r_i^0\le C_0$，集合 $A_R=\{i:r_i>C_0+1\}$ 的归一体积 $|A_R|/R^3$ 依概率趋零。$G(\tau)$ 限制到补集的两坐标上后仍逐项非负，行和至多 $C_0+1$，由对称性其算子范数不超过此数。被删除部分的 Hilbert–Schmidt 范数平方至多为
$$
      2\int_{i\in A_R,j}G_{ij}(\tau)^2
        \le 2(27|A_R|/R^3)^{1/5}
                  \left(\int_{i,j}G_{ij}(\tau)^{5/2}\right)^{4/5}.
$$
由[停止估计 (2)](stop.md#记录及停止)右端依概率趋零。因此 $\Pr(\|\mathcal K_\tau\|_{\rm op}>B)\to0$。在 $B$ 固定时，
$$
                    \limsup_R\Pr(\tau<L)\le C_{B,T}/\log M .           \tag{5}
$$

最后，对有界目标用[停止重叠定理 (1)](overlap.md)及 (5)，先令 $R\to\infty$，再令 $M\to\infty$。因 $\tau=L$ 时后验完全相同，得到 (1)。对一般目标，亦可直接对停止与未停止两份条件期望用条件 Jensen，在事件 $\{\tau<L\}$ 上的二阶误差至多为 $4\mathbb E(H_R^2\mathbf1_{\{\tau<L\}})$。这个事件对两份记录都可测，由一致可积和 (5) 得零，证毕。
