# 任意边表与同向场的冻结圆周指数矩

研究推导，待复核。在[有限图角能量](circuit.md)的任意有限简单图、$N\ge3$ 和真实球面律 $\pi_J$ 上工作。活动平面内的场沿实轴，强度 $0\le h_i\le b_1$，正交补允许任意有界场。只记录平面半径平方 $q_i$，条件角律记为 $K$，长度表边缘记为 $\lambda$。保留整个正交补也给同样的 $K$。写
$$
 C_{ij}=X_i\cdot X_j,\qquad
      T=\sum_e a_e C_e+\sum_i v_i h_i X_i^1,\qquad
      B=\sum_e a_e^2+\sum_i h_i v_i^2 .
$$
各表为任意确定实表，$K_T=e^T K/K(e^T)$。有
$$
 \boxed{\qquad
   \log\pi_J e^{T-KT}\le C B,\qquad
   \log\lambda e^{D(K\Vert K_T)}\le C B,\qquad
   \log\lambda e^{D(K_T\Vert K)}\le4C B .
   \qquad}                                                          \tag{1}
$$
常数只依赖度上界、$N$ 和原参数范围，普通边强位于 $[b_0,b_1]\subset(0,\infty)$。新作用不需要在原范围内。此处将[真实零场格点的冻结改温](../doubling/tilt.md)中活动圆周的逐边结论扩展至一般有界度有限图和同向场。另有[符号版本](noise.md)，其场项也可用下文的单独处理。

## 保留两份有差异的条件律

先只取普通边，$0\le a_e\le b_0/2$。给定 $q$ 抽两份独立原角，记为 $+,-$，保留同一份正交补。联合律为 $P$，令
$$
 \Psi=\log P e^{T_+-T_-},\qquad
 dQ=e^{T_+-T_--\Psi}dP,\qquad \mathcal H=D(Q\Vert P).
$$
在 $Q$ 上，给定 $q$ 的两份角独立，边强分别为 $J_\pm=J\pm a$。正交补的条件律未变。记 $Q_\pm$ 为保留一份角及正交补的边缘，$\widetilde\lambda$ 为共同的长度表边缘。写
$$
 d_e=Q_+ C_e-Q_- C_e\ge0.
$$
非负性来自角图逐边增耦合。由数据处理及定义，
$$
 D(Q_\pm\Vert\pi_J)\le\mathcal H,\qquad
                \mathcal H+\Psi=a\cdot d,\qquad \Psi\ge0.           \tag{2}
$$
关键是
$$
  \frac{d\widetilde\lambda}{d\lambda}(q)
    =e^{-\Psi}\frac{Z_X(J_+,q)Z_X(J_-,q)}{Z_X(J,q)^2}.
                                                                    \tag{3}
$$
只改动有界大小窗的长度时，此密度的倍率有统一上下界。两个单份 $Q_\pm$ 相对 $\pi_J$ 的密度也有相同的局部倍率界。确实还只需乘本份的指数改权和相应条件配分比。因此即使不控制整张表的密度，局部二次矩比较及[重数表的 Beta 积分](circuit.md#正的重数表)仍可使用。这里保留两份正负扰动，避免在长度权中放入非局部的条件均值。

## 两次原作用得分

取 $\ell_i=1-q_i$，$A_i$ 为半径十图球，
$$
       w_i=\prod_{x\in A_i}\ell_x^{-1/(4+1/20)},\qquad
       V_i=(\ell_i X_i,-q_iY_i),
$$
其中 $Y$ 为正交补。用原作用 $J$ 取
$$
 R_i=\operatorname{div}_i(w_i V_i)
                +w_i V_i\cdot(H_i+\sum_{j\sim i}J_{ij}s_j).
$$
由[局部熵估计 (4)](temperature.md#局部得分的熵预算)及 (2)–(3)，
$$
                 \sum_i |Q_\pm R_i|^2\le C\mathcal H.
$$
这里按稀疏颜色分组，单点条件相对熵在每组求和。带 $w_i$ 的二次矩只用局部密度上界，截断后取极限即可。两式相减，所有只读长度的项及正交补项完全相同，得到
$$
 \begin{aligned}
 L_i&=\int w_i\ell_i\left[
        h_i(\langle X_i^1\rangle_{+,q}-\langle X_i^1\rangle_{-,q})
        +\sum_{e\ni i}J_e
          (\langle C_e\rangle_{+,q}-\langle C_e\rangle_{-,q})
                                  \right]\,d\widetilde\lambda(q),\\
             0&\le L_i=Q_+ R_i-Q_- R_i,\qquad
                         \|L\|_2\le C\sqrt{\mathcal H}.
 \end{aligned}                                                       \tag{4}
$$

现在沿 $J_-+2s a,\ 0\le s\le1$ 用[平面边的积分 (9)](temperature.md#平面边的积分)，有
$$
                     \|d\|_2\le C(\|a\|_2+\|L\|_2).                \tag{5}
$$
说明该推导中两处替换。第一，积分的长度律始终改成 (3)，故重数表的积分测度乘同一个局部倍率有界的正因子。所有单窗 Beta 比较和环降阶不变。第二，(4) 只有固定普通边强 $J_e$ 乘均值差，没有边强本身的差。该页 (9) 用到 $L_i$ 时只保留积分的普通协方差项。因线段上的边强均在 $[b_0/2,2b_1]$，把该项系数改成 $J_e$ 只需固定倍。场边及虚拟邻场按逐表的行和界支付，仍只付 $C_n\sqrt{2 a\cdot d}$，照旧吸收。因此 (5) 不要求 $\widetilde\lambda$ 本身来自线段上某个作用。

由 (2)、(4)、(5)，
$$
            \|d\|_2\le C(\|a\|_2+\sqrt{\|a\|_2\|d\|_2}),
               \qquad \Psi\le a\cdot d\le C\|a\|_2^2 .
$$
条件 Jensen 给 $\pi_J e^{T-KT}\le e^\Psi$。

## 放开权重

两份相同原角律的任意边差乘积均值非负。用[和差角的差矩](../doubling/tilt.md#任意边权)，场边也按与公共角零的差展开，奇数枚交换两份，偶数枚得到相同两因子之积。因此 $P e^{T_+-T_-}$ 在把各 $a_e$ 换成绝对值后不减。对 $|a_e|>b_0/2$ 的每条边直接用 $2|a_e|\le 4a_e^2/b_0$ 控制对数代价。

只取场项时先给定长度。在 $|v_i|\le1/2$ 的部分，沿 $h_i(s)=(1+s v_i)h_i$ 作两次积分。由[同向场 (11)](circuit.md#同向场)，置 $u_i=h_i(s)\sqrt{q_i}$，有
$$
     \sum_j u_j \operatorname{Cov}_s(\cos\theta_i,\cos\theta_j)
                       \le\langle\cos\theta_i\rangle_s\le1.
$$
逐项非负，$h_i\sqrt{q_i}\le2u_i$。用 $2|v_i v_j|\le v_i^2+v_j^2$，二次导数至多 $4\sum h_i v_i^2$。其余点用 $2 h_i |v_i|\le4 h_i v_i^2$。单轴时也有相同行和界，由[符号射线比值](../dilation/ray.md#结论)随场不增得到。场与边用 Cauchy 合并。最后按[条件熵恒等式](../doubling/tilt.md#三种允许的扰动)，
$$
          D(K\Vert K_T)=\log K e^{T-KT},\qquad
          D(K_T\Vert K)\le\log K e^{2(T-KT)} .
$$
这给出 (1)。

## 真实旧记录上的逐边斜率差

作为推论，取 $\Delta_e$ 为任意确定普通边表，$T=\sum\Delta_e C_e$。若另以一张密度 $f\ge0,\ \lambda f=1$ 读旧记录，则
$$
 \boxed{\quad
 \left\|\int (K_T C_e-K C_e)_{e\in E} f\,d\lambda\right\|_2^2
          \le C\left(\sum_e\Delta_e^2+\lambda[f\log f]\right).
       \quad}                                                       \tag{6}
$$
确实，将长度边缘换成 $f\lambda$，给定长度后使用 $K_T$。此试验律对原律的相对熵由链式法则、(1) 和熵变分至多为 $4C\sum\Delta_e^2+2\lambda[f\log f]$。对任意实表测试 $\sum a_e(C_e-K C_e)$ 再用 (1) 的首式及熵变分，优化倍数即得 (6)。特别 $f=1$ 时，旧记录上从原耦合出发的条件能量平均向量有一致的线性变化界，不要求热压二阶展开或改动有共同符号。换成新温度的真实记录时仍要支付记录熵。
