# 稀疏真角的 Hermite 表示与共同正截断

取[完整真角](angular.md)的有限铁磁 XY 图、同向纵场 $h\ge0$ 及内部无边的取样表 $S$。记 $L=|S|$。下面选择保留单点 Hermite 系数的表示。代价是取一次小的总变差误差，作用是便于扣去短距二点的平方。以下为研究推导，待复核。

## 一个局部条件

假定可给定某个不随坐标轴改变的外部记录域 $\mathcal B$，使 $S$ 各点角度条件独立，并且
$$
    |p_{i,n}|=\big|\mathbb E[e^{\mathrm i n\theta_i}\mid\mathcal B]\big|
                          \le w^{|n|},\qquad n\ne0 .                  \tag{1}
$$
只须 $w$ 小于某一固定常数。应用于标准柱中取样间隔至少 $l$ 的表时，给出各个半径 $\lfloor l/4\rfloor$ 的格盒以外全部自旋，各盒与原图相交，取样点离端面至少 $l$。此时 $w$ 可取同半径的全正边界磁化。事实上[全部荷的对齐比较](../../continuity/order.md#正边界的极端性与四单位电荷)先给出全正外界上界，再用[同号矩上界](../../large-charge/ghost.md#边界定向和跨副本标记)并补齐缺点。三维 $\beta_\chi$ 的[非零全格距磁极限](../normalization.md)下，
$$
                    w\le C l^{-\xi},\qquad \xi>0,                   \tag{2}
$$
这是[一臂增益](../charge/soft.md)乘上 $\mathcal T_r\le Cr$ 的结果，因 $\Delta>1/2$。这里无须小尺度也是纪录。

## 单点提升

以下令 $\gamma$ 为标准二维高斯，$z(x)=(x_1+\mathrm i x_2)/\sqrt2$。固定 $\rho=1/2$。给定 $\mathcal B$，定义
$$
  q_i(x)=1+2\Re\sum_{k\ge1}
          \frac{p_{i,k}\,\overline{z(x)}^k}
               {\rho^k\Gamma(1+k/2)},\qquad
  g(x)=\mathbb E\prod_{i\in S}q_i(x_i).
$$
各 $q_i$ 相对 $\gamma$ 积分一，但暂允许正负。将 $g\,d\gamma^{\otimes S}$ 作为输入，独立生成标准高斯 $N_i$，则
$$
                \left(\arg(\rho x_i+\sqrt{1-\rho^2}\,N_i)\right)_{i\in S}
                                                                    \tag{3}
$$
的输出恰为原真角表。确实每个同号幂是 OU 算子的特征向量，特征值为 $\rho^k$，在标准二维高斯下 $|z|^k$ 的均值为 $\Gamma(1+k/2)$，因此输出条件角谐波恰为 $p_{i,k}$。由 (1)，单点级数绝对值至多 $C\exp(C w^2|x|^2)$，小 $w$ 时可在高斯下逐点积分，再用点表的条件积性。

取充分小的固定 $c>0$，令
$$
          E=\{\max_{i\in S}|x_i|\le c/w\}.
$$
在 $E$ 上所有 $q_i$ 都大于 $1/2$，因非常数项绝对值之和至多为 $C c$。而在一枚点的坏集上，绝对值积分至多 $C e^{-c'/w^2}$，其中 $c'>0$ 固定。且每枚点的绝对值总积分至多 $1+C e^{-c'/w^2}$。所以当 $L e^{-c'/w^2}$ 充分小时，
$$
       \int_{E^c}|g|\,d\gamma^{\otimes S}\le C L e^{-c'/w^2}.
$$
在 $E$ 上归一化 $g\,d\gamma^{\otimes S}$，得正概率 $P$。以 $P$ 作为 (3) 的输入，输出真角近似律 $\widetilde P$ 与原表的总变差至多 $C L e^{-c'/w^2}$。$E$ 逐点旋转不变，故允许先转输入或先生成输出再转。这里截断放在对所有外界平均以后，无须控制各个条件乘积的二阶矩。

## 用匹配核检验旋转

取 $G$ 为[完整真角](angular.md)的零对角点积核。置
$$
        c_k=\frac{k!}{\rho^k\Gamma(1+k/2)},\quad
        W=c_1^2G,\quad Q=(I+W)\otimes I_2,\quad
        \Gamma_Q=\mathcal N(0,Q),
$$
假定 $\|W\|_{\rm op}\le1/4$。给带号标记表 $A=((i_j,\epsilon_j))_{1\le j\le n}$，$\epsilon_j=\pm1$，定义
$$
    M(A)=
      \mathbb E_h\exp\left(\mathrm i\sum_j\epsilon_j\theta_{i_j}\right)
                       \prod_{i\in S} c_{k_i}
$$
当每个位置上的所有标签同号，其中 $k_i$ 是重数。若任一点出现异号标签，定义 $M(A)=0$。写
$$
       D(A)=\sum_\pi
               \left(\prod_{(j,l)\in\pi} - W_{i_j i_l}\right)
                            M(A\setminus\pi) .                      \tag{4}
$$
和遍及一切异号标签的部分配对，$A\setminus\pi$ 去掉已配的标签。则
$$
  \boxed{\quad
    I_{\rm rot}(\widetilde P)\le
         C\log\left[\sum_{n\ge0}\frac{2^n}{n!}
                         \sum_{A:\,|A|=n}|D(A)|^2\right]
                           + C L e^{-c'/w^2}.
    \quad}                                                          \tag{5}
$$
此处 $I_{\rm rot}$ 只对所有点的共同转角，$A$ 是有序表，允许任意位置重合。取 $n=0$ 的项为一。

事实上用相对于单位协方差的 Wick 词测试 $g$，则单点同时含两种符号时正交性给零，同号时积分为 $c_{k_i} p_{i,\pm k_i}$，故整个表为 $M(A)$。转到相对 $Q$ 的 Wick 词即给 (4)。在实坐标及两种复坐标间的变换为酉变换，每枚标签白化的算子范数至多 $\sqrt2$。由[匹配高斯的 Hermite 展开](../exit/lift.md#回到-gaussian-多项式空间)，
$$
        \int\left|\frac{g\,d\gamma^{\otimes S}}{d\Gamma_Q}\right|^2
                                                         d\Gamma_Q
         \le\sum_{n\ge0}\frac{2^n}{n!}\sum_{A:\,|A|=n}|D(A)|^2 .
$$
此处二阶可积性也可由 $\|W\|\le1/4$ 及上文的单点指数上界在有限维直接得到。截到 $E$ 后先用 Jensen 控制 $D(P\Vert\Gamma_Q)$，归一化使对数增加至多 $C L e^{-c'/w^2}$。最后在[旋转信息式 (1)](rotation.md)取输入 $P$，$A$ 为这里的 $Q$，精度 $\rho^2/(1-\rho^2)$。参考输入 $\Gamma_Q$ 在任意精度通过同一高斯通道即是对应的匹配高斯。因此由相对熵数据处理及最终取角，得 (5)。
