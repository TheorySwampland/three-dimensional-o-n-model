# 两次旋转给出的四阶比较

**研究推导，待复核。** [只给定第一层模长](reduce.md)的最优场可改用实轴。给定最优场下的绝对坐标，下面给出四种条件读数，它们对绝对坐标平均后都等于所求的实轴二点。其中两对读数的乘积分别受同一个四次谐波控制。该谐波的现有体压强幂足够用于三张平面，仍缺从乘积到均值平方的一步。

## 实场

取[原格二次读数](reduce.md#所需的估计)中的 $A_i=X_i+\mathrm iY_i$、$A'_i=T_i+\mathrm i C_i$。本页 $C_i$ 是第二张平面的**原点实坐标**。给定第一层记录 $x_A$，用 $\langle\ \rangle_0$ 表普通条件律。第二层中央及叶均已积分掉。第一层原点有固定模长，其角图含中央与叶。第二组是原格上模长固定的 $N-2$ 维球面。两张图独立。只用同点与有向近邻的实场 $h=(h_{ij})$，在其余位置置零。定义
$$
   Z(h)=\left\langle\exp\sum_{ij}h_{ij}X_i T_j\right\rangle_0,\qquad
   F^{\rm r}(v)=\max_h\left\{\log Z(h)-\frac1{2v}\sum_{ij}h_{ij}^2\right\}.
$$
记 $F^{\rm c}$ 为[复数最优场](reduce.md#所需的估计)在同一记录上的最大值。则
$$
             F^{\rm r}(v)\le F^{\rm c}(v)\le F^{\rm r}(4v).          \tag{1}
$$
两个最大值都可选非负场。复数情形按圆周 Fourier 展开取绝对值。实数情形为对实坐标的符号作铁磁展开。对非负场，在实作用上再加 $\sum h_{ij}Y_i C_j$，按相同展开只增大配分，得左式。反向将复数读数的实部分成 $X_iT_j,Y_iC_j$，由旋转同律和 Cauchy 得右式。

以下对任何 $h\ge0$ 把普通条件律以 $Z(h)$ 中的作用倾斜，归一后的均值记作 $\langle\ \rangle$，写
$$
       m_{ij}=\langle X_iT_j\rangle,\qquad
       D_{ij}=\langle (X_i^2-Y_i^2)(T_j^2-C_j^2)\rangle .
$$
这两张表可读任意 $i,j$。在 $F^{\rm r}(v)$ 的最大点，有 $h_{ij}=v m_{ij}$ 于允许的指标上。

## 四种条件读数

给定所有实坐标的绝对值，包括第一层辅助点的两根实坐标。第一层按其对应圆周耦合乘单位方向分量读符号边。 $X,T$ 两色由 $h$ 连接成同一张铁磁 Ising 图，$Y,C$ 各自的符号图与它独立且互相独立。以 $\mathbb E$ 表绝对坐标的平均，记
$$
      G_P(i,k)=\mathbb E[P_iP_k\mid\text{绝对坐标}],\qquad
      M_{ij}=\mathbb E[X_iT_j\mid\text{绝对坐标}],
$$
其中 $P=X,Y,T,C$，均乘回实际模长。定义普通矩阵积
$$
 \begin{aligned}
    U&=G_Y h G_T,\qquad V=G_X h G_C,\\
    Z_0&=G_Y h G_C,\qquad R=G_Y h M^{\mathsf T}h G_C,\qquad W=Z_0+R.
 \end{aligned}
$$
这些表均逐项非负。对每对 $i,j$，
$$
    \boxed{\quad
    m_{ij}=\mathbb E M_{ij}=\mathbb E U_{ij}
                          =\mathbb E V_{ij}=\mathbb E W_{ij} .
           \quad}                                                    \tag{2}
$$
而且
$$
   \boxed{\quad D_{ij}\ge\mathbb E[M_{ij}W_{ij}],\qquad
      D_{ij}\ge\mathbb E[M_{ij}(Z_0)_{ij}+U_{ij}V_{ij}] .\quad}       \tag{3}
$$

为证 (2)，第一层全部角同时转动，使 $\dot X=-Y,\dot Y=X$，或在第二组转动 $T,C$ 使 $\dot T=-C,\dot C=T$。未倾斜的两组条件律各自不变。分别对 $Y_iT_j,X_i C_j$ 分部，得到
$$
     m_{ij}=\sum_{kl} h_{kl}\langle Y_iY_k T_j T_l\rangle
           =\sum_{kl} h_{kl}\langle X_i X_k C_j C_l\rangle .
$$
按条件符号独立性即得 $U,V$ 的两个等式。再对 $Y_iY_k C_j T_l$ 用第二组转动，
$$
   \langle Y_iY_k(T_j T_l-C_j C_l)\rangle
              =\sum_{pq}h_{pq}\langle Y_iY_k C_j C_q X_p T_l\rangle .
$$
代入第一个等式即得 $W$ 的等式。特别地，指标限于同点和近邻时，最优 $m$ 在核 $\langle Y_iY_k T_j T_l\rangle$ 与 $\langle X_i X_k C_j C_l\rangle$ 上同时满足 $v K m=m$。两个核都是逐项非负的 Gram 矩阵。

为证 (3)，先对 $X_iY_i(T_j^2-C_j^2)$ 作第一组转动，再对 $X_iY_i Y_k T_j C_j T_l$ 作第二组转动，得到
$$
  D_{ij}
      =\sum_{kl} h_{kl}\langle X_iY_iY_k T_j C_j C_l\rangle
       +\sum_{kl,pq} h_{kl} h_{pq}
                 \langle Y_iY_k C_j C_q X_iT_j X_p T_l\rangle .     \tag{4}
$$
首项为 $\mathbb E[M_{ij}(Z_0)_{ij}]$。次项先固定绝对坐标。由 $X,T$ 符号的 Griffiths 第二不等式，其四个实坐标乘积的条件均值分别不小于
$$
                   M_{ij}M_{pl},\qquad G_X(i,p)G_T(j,l).
$$
各代入一次，得 (3)。这一步允许端点重合。

## 与四次体压强的联系

在记录上按 $e^{F^{\rm r}(v)}$ 倾斜普通边缘并归一，每张记录上按实最大场取角与其余分量。写所得全图律为 $\nu$，记录边缘为 $\lambda$，并置
$$
   p=n^{-1}\mathbb E_\lambda\sum_{i=j\ \mathrm{或}\ i\sim j} m_{ij}^2,
                     \qquad d=n^{-1}D(\nu\Vert\mu).
$$
由[最优场对偶](envelope.md#有限图的对偶式)，$d\le vp/2$。取任何体积子列使 $p,d$ 分别趋向 $p_*,d_*$。对任意 $e<e_*$ 充分接近[已有幂](../response/entropy.md#四次谐波及定心参数)的上端点 $e_*>0.37094$，
$$
   \limsup_n n^{-1}\mathbb E_\lambda
                 \sum_{i=j\ \mathrm{或}\ i\sim j} D_{ij}
                    \le C_e d_*^e.                                  \tag{5}
$$
这里 $v$ 取充分小。确实在原格普通律中，测试
$(X_i^2-Y_i^2)(T_j^2-C_j^2)$ 是两项余弦
$\cos(2\theta_i\pm2\theta'_j)$ 的和乘 $|A_i|^2|A'_j|^2/2$。用 Hölder 分开两项，第二层对称反射可换符号。各幂矩固定模长后展开 Fourier，每项非负，因此去掉两个平方模长只增大正场配分。按[局部二倍词增压 (5)](branch.md#先给一枚外荷移位)得到所需齐次压强，熵变分即得 (5)。它对记录时刻及最大场的可测选择一致。

若在 (3) 中有任何一对的乘积能在上述平均下控制 $p$，便可由 $p_*\le C(vp_*)^e$ 推出实最优增压幂至少为 $1/(1-e)>3/2$，再由 (1) 与[转移 (3)](reduce.md#所需的估计)给出三张平面的定心结论。目前 (2) 只给出相同的条件均值，未排除产品的负协方差损失。更弱地，若左侧 (5) 支配 $p_*^{1+\epsilon}$，只要 $\epsilon<3e-1$，同样足够。
