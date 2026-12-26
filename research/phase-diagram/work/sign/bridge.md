# 有空轴时的三点乘积下界

**研究推导，待复核。** 有限单位球面图，$N\ge2$。写 $s_i=(X_i,V_i)$，作用为
$$
 \sum_{ij}\left(J_{ij}X_iX_j+V_i^{\mathsf T}L_{ij}V_j\right)
          +\sum_i\left(b_i\cdot V_i-V_i^{\mathsf T}B_i V_i\right),
 \qquad J_{ij}\ge\|L_{ij}\|_{\rm op},\quad B_i\succeq0 .
$$
实垂直场 $b_i$ 任意，$X$ 是空轴。记 $T_{xy}=\langle X_x X_y\rangle$、$D_z=\sum_j J_{zj}$。则
$$
     \boxed{\quad
        T_{xy}\ \ge\ \tfrac12 e^{-4D_z}
                    \frac{T_{xz}T_{zy}}{T_{zz}} .
       \quad}                                                       \tag{1}
$$
特别普通点积格图上损失只依赖边强和度数上界。未用振幅格条件或场方向对齐。允许把有限多个球面点换成仅有 $X$ 号的 Ising 点，与其它点仅用 $X$ 连接，这是相应单点取 $B_i=tI$ 后送 $t\to\infty$ 的极限。

## 条件于中间点

只须考虑 $x,y\ne z$，允许 $x=y$。固定 $s_z=u$，余图期望记为 $\mu_u$，在邻点加入相应的实向量场。记 $K_{ij}(u)$ 为余图的[标记路核](../../../ising-to-o-n/work/continuity/real-wick.md#被标记的一条路)。此核只用普通边走标记路，边的权重用 $J$，其余未标记部分全按实际作用计算。逐路非负，且
$$
          K_{ij}(u)\le e^{4D_z}K_{ij}(u')\qquad(|u|,|u'|\le1).
                                                                    \tag{2}
$$
这是因为每条路的权重是一个非负常数乘削弱半径的配分与原配分之比。某点被标记配对占去 $l$ 次，未用部分若有 $2m$ 条腿，将球面矩系数 $c_m$ 换成
$$
       c_{m+l}=c_l c_m\,\mathbb E R^{2m},\qquad
       c_m=\prod_{\nu=0}^{m-1}(N+2\nu)^{-1},\qquad
       R^2\sim {\rm Beta}(N/2,l).
$$
$l=0$ 时 $R=1$。各点的削弱变量独立，场与二次作用也随半径缩放。参见[带标号的球面积分](../../../ising-to-o-n/work/continuity/return.md#带标号的球面积分)。从 $u$ 换到 $u'$，每个配分至多损失 $e^{2D_z}$ 倍。所有参数有限，展开与重新求和绝对收敛。

由单条 $X$ 标记腿必经普通边到一条 $X$ 场腿，
$$
       m_i(u)=\mu_u(X_i)=u_X\,a_i(u),\qquad
             a_i(u)=\sum_{k\sim z} J_{kz} K_{ik}(u)\ge0 .           \tag{3}
$$
确实横向矩阵与二次势都不混入 $X$，标记路核的余项允许任意方向。令 $\nu$ 为 $s_z$ 的真实边缘再乘 $X_z^2/T_{zz}$。于是
$$
       T_{iz}=T_{zz}\nu a_i,\qquad
       \mathbb E[m_x(s_z)m_y(s_z)]=T_{zz}\nu(a_x a_y).
$$
由 (2) 对其中一项使用上下界，得
$$
 e^{-4D_z}\frac{T_{xz}T_{zy}}{T_{zz}}
 \le\mathbb E[m_x(s_z)m_y(s_z)]
 \le e^{4D_z}\frac{T_{xz}T_{zy}}{T_{zz}}.                           \tag{4}
$$

## 避开中间点的部分

在原图上 $T_{xy}$ 正好等于标记路核，因为 $X$ 为空轴。写 $T_{xy}^{\neg z}$ 为其中标记路完全不访问 $z$ 的归一化权。则
$$
      \mathbb E K_{xy}(s_z)=T_{xy}^{\neg z}\le T_{xy}.
$$
用 (2) 前的逐路配分比即可验证等式。给定 $s_z$ 后的分母由边缘密度抵消，$z$ 的半径没有削弱，再积分正好还原原图中这条路的配分。

由[实向量场协方差 (1)](../../../ising-to-o-n/work/continuity/real-wick.md#被标记的一条路)，即使给定 $s_z$ 后已不留空轴，仍有
$$
           |\operatorname{Cov}_{\mu_u}(X_x,X_y)|\le K_{xy}(u).
$$
条件期望分解给出
$$
   T_{xy}-T_{xy}^{\neg z}\le
      \mathbb E[m_x(s_z)m_y(s_z)]\le
                 T_{xy}+T_{xy}^{\neg z}\le 2T_{xy}.                 \tag{5}
$$
与 (4) 合用即得 (1)。同时 (4) 的上界控制了标记路至少访问一次 $z$ 的真实权重。这里没有将给定 $s_z$ 后的协方差直接认作非负。

对任意非负的起终点权，可在 (1) 中分别对 $x,y$ 求和。若 $z,z'$ 相邻，且两处场、二次势和加权度有界，底边强 $J_{zz'}$ 有固定正下界，则 $T_{zz'}$ 有固定正下界，因给定其余投影后的 $X$ 符号二点至少为 $\tanh(J_{zz'}|X_z X_{z'}|)$，两个振幅均可用有界单点作用积分。故两端权重的读数在相邻点接合也只付固定倍数。
