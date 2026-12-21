# 稀疏一次谐波报告的最佳预测渐近线性

取[整盒熵定理](entropy.md)的三维临界 XY 自由态及半径列。即沿该列 $X_s/X_R\le C_0(s/R)^{3/2}$（$1\le s\le R$），且归一磁场的每个子列极限都为高斯。固定有界长方体 $Q$，记 $S=(s_i)_{i\in RQ}$，$G_0=\mathbb E SS^{\mathsf T}$，$X=X_R$。在盒内给定自旋后，各点独立产生记录 $\omega_i$，条件律为
$$
       dP_i(\omega_i\mid s_i)
          =(1+h_i(\omega_i)\cdot s_i)\,d\rho_i(\omega_i),\qquad
       \int h_i\,d\rho_i=0,\qquad |h_i|\le1 .
$$
$\rho_i$ 是概率律。只要求
$$
               A_i=\int h_i h_i^{\mathsf T}d\rho_i\le(T/X)I_2         \tag{1}
$$
其中 $T$ 固定。可取 $h_i=0$ 忽略某些点。例子是以 $p_i\le 2T/X$ 的概率抽中，抽中时给相对圆周均匀律密度为 $1+u\cdot s_i$ 的方向 $u$，未抽中时给空符号。单次命中的强度可固定到一。

## 结论

记 $L_\omega$ 为用所有 $h_i(\omega_i)$ 坐标作线性预测。则
$$
  \boxed{\qquad
     \sup_{\|u\|_2\le X^{-1/2}}
      \big\|\mathbb E[u^{\mathsf T}S\mid\omega]
                       -L_\omega(u^{\mathsf T}S)\big\|_2^2=o(1).
          \qquad}                                                  \tag{2}
$$
误差一致于所述报告。特别地，若只观测过去，所有这些目标的预测范数至多为整个过去的最佳线性预测范数加 $o(1)$。因此在同时满足[非线性预测差](../../large-charge/predictgap.md)放大比条件时，给定这些记录仍有 $\|\mathbb E[F_R\mid\omega]\|_2=o(1)$，用同一有限光滑逼近即可。未给出真实角度的精确报告。

可与[有序相的稀疏二元观测](../../longitudinal-zero/sparse.md)对读。这里不要求归一二点核平方和有界。用一份逐渐退出的高斯观测吸收每点随机的后验协方差误差，可保留 (1) 的精度常数，允许单次报告似然降到零。

## 同时增删两类观测

取 $0\le a\le1$，以概率 $a$ 独立保留每个原通道，丢弃时给出空标记。保留与否也可读取。此外在每点给
$$
            Y_i=\sqrt b\,A_i^{1/2}s_i+Z_i,\qquad b=B(1-a),
$$
$Z_i$ 为独立标准实高斯。常数 $B$ 将取充分大但固定。所有通道在给定自旋后独立。写 $A=\bigoplus_i A_i$，$\widehat S$ 为给定全部这些数据的条件均值，$S^*$ 为用 $Y_i$ 和保留的 $h_i$（丢弃时计为零）作的最佳线性预测。只使用这个固定线性空间，条件均值则使用完整数据。

对 $J=u^{\mathsf T}S$，定义
$$
   f_u(a)=\mathbb E\widehat J^2,\quad l_u(a)=\mathbb E(J^*)^2,\qquad
   \Delta(a)=\sup_{\|u\|\le X^{-1/2}}\{f_u(a)-l_u(a)\}.
$$
由[后验均值估计 (2)](prediction.md)有 $\Delta(0)=o(1)$，因为该处只使用总精度 $BA\le BT I/X$ 的高斯观测。全程 $\|G_0\|_{\rm op}\le C X$，故 $\Delta(a)\le C$。

单点保留读数在给定自旋时的均值为 $a A_i s_i$，无条件二阶矩为 $a A_i$。扣去线性信号后的噪声与所有自旋不相关，在不同点也不相关。因 $\mathbb E s_i s_i^{\mathsf T}=I_2/2$，这个噪声的协方差为 $a A_i-a^2 A_i^2/2$。所以在只算线性预测时，两类资料合起来的精度矩阵是
$$
       D=bA+aA(I-aA/2)^{-1},\qquad
       D'=(1-B)A+E,\qquad 0\le E\le (C_T/X)A .
$$
核空间按零处理。令 $H=(I+G_0D)^{-1}G_0$，则 $0\le H\le G_0$，是线性残差的协方差。写 $w=Hu$，对 $H$ 求导给
$$
 l_u'=w^{\mathsf T}D'w\ge (1-B)\|A^{1/2}w\|^2,\qquad
 \|w\|\le C\sqrt X,\quad \|A^{1/2}w\|\le C_T .                       \tag{3}
$$

## 随机协方差的两个比较

记 $v=\operatorname{Cov}(S,J\mid\text{全部数据})$，$v_i$ 为其中点 $i$ 的块。定义
$$
      e_u=\mathbb E\|A^{1/2}(v-w)\|^2,\qquad
      j_u=\mathbb E\|A^{1/2}v\|^2 .
$$
全方差公式给 $\mathbb E v-w=-\mathbb E[(\widehat S-S^*)(\widehat J-J^*)]$。取内积到 $Aw$，因 $\|Aw\|\le C_T/\sqrt X$，由 $\Delta$ 的定义可得
$$
     |j_u-\|A^{1/2}w\|^2-e_u|
          =2|\langle Aw,\mathbb E v-w\rangle|\le C_T\Delta(a).       \tag{4}
$$

接着只略去第 $i$ 点的原通道，保留它的高斯报告。写 $\mathcal E_i$ 为所得数据，$m_i=\mathbb E[s_i\mid\mathcal E_i]$，$C_i=\operatorname{Cov}(s_i\mid\mathcal E_i)$，$v_i^0=\operatorname{Cov}(s_i,J\mid\mathcal E_i)$。若在该点加入一次原通道，预测平方范数的条件增益为
$$
       (v_i^0)^{\mathsf T} M_i v_i^0,\qquad
       M_i=\int\frac{h_i h_i^{\mathsf T}}{1+h_i\cdot m_i}\,d\rho_i .
                                                                    \tag{5}
$$
条件均值的改变量为 $h_i^{\mathsf T}v_i^0/(1+h_i\cdot m_i)$，对 $s_i$ 的改变量为 $C_i h_i/(1+h_i\cdot m_i)$。取两者乘积并计及保留概率，得
$$
                   \mathbb E[v_i\mid\mathcal E_i]
                              =(I-a C_i M_i)v_i^0 .                 \tag{6}
$$

在 $\|\sqrt b A_i^{1/2}Y_i\|\le1$ 上，由单点 Gibbs 密度的一致正下界，$|m_i|\le1-c_\beta$。确实，即使已知其余真自旋，原作用的局部场有界，新的一次场有界，二次项 $\tfrac b2 s_i^{\mathsf T}A_i s_i$ 对充分大 $R$ 至多为一。取 $c_\beta$ 时可与 $B$ 无关。例外事件的概率至多 $C e^{-c_{B,T} X}$，因为高斯场强度为 $O_{B,T}(X^{-1/2})$。该事件上对 (5) 整个条件增益直接用 $\|J\|_\infty^2$，这至多为 $C R^3/X$，故对全盒求和仍为 $o(1)$。对 $v_i^0,v_i,w_i$ 的平方使用同样的多项式粗界。

在上述好事件有
$$
 M_i\le(1+C_\beta |m_i|) A_i,\qquad
 \|A_i^{1/2} C_i M_i v_i^0\|
                \le (C_{\beta,T}/X)\|A_i^{1/2} v_i^0\| .
$$
第二式用 $M_i=A_i^{1/2}D_i A_i^{1/2}$，$0\le D_i\le C_\beta I$。由 (6) 和条件 Jensen，先对每点再求和，得
$$
 \begin{aligned}
  \sum_i\mathbb E\|A_i^{1/2}v_i^0\|^2&\le (1+O(1/X))j_u+o(1),\\
  \sum_i\mathbb E\|A_i^{1/2}(v_i^0-w_i)\|^2
                          &\le 2e_u+O(1/X^2)j_u+o(1).
 \end{aligned}                                                       \tag{7}
$$
这里每项中的 $\mathcal E_i$ 可以不同。

## 先验尾平凡与一次扰动

一致地有 $\sup_i\mathbb E|m_i|=o(1)$。先增给 $i+Q_r$ 外全部真自旋，$r$ 固定。外部通道不再有用。余下有限个报告可在总变差中换成纯噪声及原来各 $\rho_j$，保留标记照旧。逐点费用至多 $C_{B,T}/\sqrt X$，对原通道用 $\int|h_j|d\rho_j\le\sqrt{\operatorname{tr} A_j}$。这也控制给定外部后最优预测 $s_i$ 的一阶范数差，由有界对偶测试即可。先送 $R\to\infty$，再令 $r\to\infty$，由[临界自由态尾平凡](../../ising-ii/mixing.md)和平移不变性得断言。

所以 (5) 右侧相对 $\|A_i^{1/2}v_i^0\|^2$ 的额外损失，在好事件求和后至多
$$
  2C_\beta\sum_i\left(
       \mathbb E|m_i|\,\|A_i^{1/2}w_i\|^2
         +\mathbb E\|A_i^{1/2}(v_i^0-w_i)\|^2 \right).
$$
第一项用 (3) 给 $o(1)$，第二项用 (7)。连同例外事件得到
$$
      \sum_i\mathbb E[(v_i^0)^{\mathsf T} M_i v_i^0]
           \le (1+O(1/X))j_u+C_\beta' e_u+o(1).                      \tag{8}
$$
$C_\beta'$ 可与 $B$ 无关，其余误差在固定 $B$ 后一致趋零。

## 插值

在 $b$ 固定时，对独立保留概率 $a$ 求偏导，逐点正是一次加入与不加入的差，故为 (8) 左侧。在 $a$ 固定时，对高斯精度 $b$ 求偏导，按[创新公式](../../ising-iii/plateau/information.md#熵与条件协方差)恰为 $j_u$。两者在有限格点上都可积分到端点。因此沿 $b=B(1-a)$，由 (3)、(8)
$$
  (f_u-l_u)'\le
       (1-B)(j_u-\|A^{1/2}w\|^2)
                       +O(1/X)j_u+C_\beta'e_u+o(1).
$$
代入 (4)，取固定 $B>C_\beta'+2$，再取 $R$ 大，所有 $e_u$ 项总系数为负。余下给出
$$
                    (f_u-l_u)'\le C_{\beta,B,T}\Delta(a)+o(1).
$$
先积分再对 $u$ 取上确界，由 Gronwall 不等式和 $\Delta(0)=o(1)$ 得 $\Delta(1)=o(1)$。这就证明了 (2)。同一证明还给每个方向的 $\int_0^1 e_u\,da=o(1)$，允许 $u$ 随 $R$ 改变。
