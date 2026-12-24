# 四分量的四次检验等于两列旋转平均的方差比较

**研究推导，待复核。** 对[真空行列式的四次项](../arrival/quartic.md)，四分量时可只用一列 Hopf 映射的模方及一枚复二阶行列式。若在[磁极点](../arrival/puncture.md)的极限上，给出所有格点的第一列以后，第二列的模方仍保留固定比例的方差，就能排除这条 W 分支。下文给出两个等价的方差检验，尚未证明所需下界。

## 任意有限图

取四分量零场铁磁单位球面图，实权 $H_i$，置
$$
    P(t)=\mathcal P_J(t\operatorname{diag}H),\quad
    c=[y^4]P(\mathrm i y)P(-\mathrm i y),\quad
    Q=\sum_i H_i(s_i s_i^{\mathsf T}-I_4/4).
$$
把 $s_i$ 看成单位四元数，$R_i\in SO(3)$ 是在纯虚四元数上作共轭 $u\mapsto s_i u\bar s_i$ 的矩阵。用 $\mathbf i,\mathbf j,\mathbf k$ 对应 $e_1,e_2,e_3$。令
$$
            D=\sum_i H_i R_i,\qquad M=D^{\mathsf T}D,\qquad
            L_a=M_{aa}=|D e_a|^2,\qquad
            v=\operatorname{Var}L_1,\quad g=\operatorname{Cov}(L_1,L_2).
$$
置 $z_i=s_i^1+\mathrm i s_i^2,\ w_i=s_i^3+\mathrm i s_i^4$，并记
$$
      \Xi=\left(\sum_i H_i z_i^2\right)\left(\sum_i H_i w_i^2\right)
                  -\left(\sum_i H_i z_i w_i\right)^2
        =\sum_{i<j}H_iH_j(z_i w_j-z_j w_i)^2.
$$
写 $M_0=M-I_3\operatorname{tr}(M)/3$，$\mathcal C=\sigma(R_i e_1:i\in V)$。则
$$
 \boxed{\begin{aligned}
  9216c &=6\mathbb E\|M_0\|_{\rm F}^2
                                    -\operatorname{Var}\operatorname{tr} M
               =27v-36g,\\
  v-g  &=4\mathbb E|\Xi|^2, \qquad
                    1024c=16\mathbb E|\Xi|^2-v,\\
   \tfrac12(v-g)&\le \mathbb E\operatorname{Var}(L_2\mid\mathcal C)
                                          \le 2(v-g).
 \end{aligned}}                                                      \tag{1}
$$
对 $H$ 不需任何对称性，也不需同号。除去 $c$ 的等式，其余只用整体正交不变性。

## 去掉迹

令 $T_j=\operatorname{tr} Q^j$，$u=\sum_i H_i/4$。按[外幂公式](../arrival/wedge.md#全阶的恒等式)，只算到四次时，
$$
     e^{-ut}P(t)= 1+\sum_{j=2}^4
        \frac{(4-j)!}{4!}\mathbb E e_j(Q)\,t^j+O(t^5).
$$
确实 $e_k(Q+u I_4)=\sum_{j=0}^k\binom{4-j}{k-j}u^{k-j}e_j(Q)$。点数少于四时也可补零权孤立点。由 $e_2=-T_2/2,\ e_4=(T_2^2-2T_4)/8$，得到
$$
              576c=\mathbb E[7T_2^2-12T_4]-\operatorname{Var}T_2 .  \tag{2}
$$

四元数共轭矩阵的每个元素都是原四坐标的无迹二次型，故 $D$ 由 $Q$ 线性决定。四维的任一保向正交变换都可写作 $s\mapsto a s\bar b$，$a,b$ 为单位四元数。具体先用左乘使这个变换固定四元数 $1$，余下的是纯虚空间旋转。绕单位轴 $u$ 转角 $\theta$ 可用 $\cos(\theta/2)+u\sin(\theta/2)$ 的共轭实现。因此 $D$ 只多出左右两个旋转，可以对角化 $Q$。若其对角元为 $x_1,x_2,x_3,x_4$，和为零，则 $D$ 对角元为 $2(x_1+x_j)$，$j=2,3,4$。展开即得
$$
         \operatorname{tr} M=4T_2,\qquad
            \tfrac38\|M_0\|_{\rm F}^2=7T_2^2-12T_4 .
$$
代入 (2) 给出 (1) 第一行的首个等号。

## 两列的差

由右旋转不变，三列可以带符号地置换，且 $M_{22}-M_{33}$ 与 $2M_{23}$ 同律。这给出
$$
       \operatorname{Var}\operatorname{tr}M=3v+6g,\qquad
          \mathbb E\|M_0\|_{\rm F}^2=2(v-g)+3(v-g).
$$
其中对角项用三份两两差的平方和除以三。由此得到 (1) 第一行最后的等号。

把 $s_i=z_i+w_i\mathbf j$ 代入共轭。若 $A=\sum H_i z_i^2,\ B=\sum H_i w_i^2,\ C=\sum H_i z_i\bar w_i$，则
$$
 D_{12}=2\operatorname{Im} C,\qquad D_{13}=2\operatorname{Re} C,\qquad
 D_{22}+\mathrm i D_{32}=A+B,\qquad
 D_{23}+\mathrm i D_{33}=\mathrm i(A-B).
$$
所以
$$
 M_{22}-M_{33}+2\mathrm i M_{23}
             =(D e_2+\mathrm i D e_3)^{\mathsf T}(D e_2+\mathrm i D e_3)
             =4(\bar A B-\bar C^2).
$$
对每个 $i$ 同时作 $z_i\mapsto\bar z_i$ 不改原图的律。两侧取模方均值，左侧为 $4(v-g)$，右侧为 $16\mathbb E|\Xi|^2$，给出 (1) 第二行。

给定 $\mathcal C$ 后仍可以共同绕 $e_1$ 作右旋转，所以 $\mathbb E[L_2-L_3\mid\mathcal C]=0$。两列条件方差相同，故 $\mathbb E(L_2-L_3)^2\le4\mathbb E\operatorname{Var}(L_2\mid\mathcal C)$。反向只用 $L_1$ 已知，用它预测 $L_2$，代价等于 $2(v-g)$。这给出末行。

## 磁极点上的后果

取三维最近邻模型，四分量，[偶周期磁化率端点](../../continuity/endpoint.md)，采用[磁极点 (1)](../arrival/polemode.md#正秩一增边后一个高斯向量的二次型)的 W 假设、可积二荷纪录、有限图增边及极限次序，$H$ 用该页张量权。此时
$$
        v\longrightarrow1344,\qquad g\longrightarrow1344,\qquad
        c\longrightarrow-21/16,\qquad
        \mathbb E\operatorname{Var}(L_2\mid\mathcal C)\to0.
$$
确实 $Q$ 收敛到 $Z Z^{\mathsf T}-I_4 |Z|^2/4$，$Z$ 为四维标准正态，且有一切固定阶矩收敛。因此 $D$ 趋于 $|Z|^2 R(Z/|Z|)$，各列模方同时趋于 $|Z|^4$。后者方差为 $4\cdot6\cdot8\cdot10-(4\cdot6)^2$。代入 (1) 即得所有极限，包括[四次系数的原值](../arrival/quartic.md#有限图的前三种时间矩)。

因此任一不退化的 $\mathbb E|\Xi|^2$ 下界或上述条件方差下界都足以排除此分支。更具体地，给定 $\mathcal C$ 等于给定所有 $\big(|z_i|^2-|w_i|^2,2\operatorname{Im}(z_i w_i),-2\operatorname{Re}(z_i w_i)\big)$。在每点选一份代表 $z_i^0,w_i^0$，原两数写成 $e^{\mathrm i\theta_i}z_i^0,e^{-\mathrm i\theta_i}w_i^0$。单点均匀球面的条件角均匀，故角度的条件密度正比于
$$
       \exp\!\left(\sum_{i<j}J_{ij}\operatorname{Re}
           \left[(z_i^0\overline{z_j^0}+\overline{w_i^0}w_j^0)
                              e^{\mathrm i(\theta_i-\theta_j)}\right]\right).
$$
即使 $J$ 非负，括号中的复系数也未必能同时转成非负实数。上述方差检验没有为这份条件角图假设铁磁的相关不等式。
