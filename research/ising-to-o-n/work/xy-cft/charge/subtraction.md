# 固定端报告在平方泡图端点的精确扣除

沿用[两枚端点角](report.md)和[双层小盒](difference.md)的条件，现在允许 $\Delta=3/4$。对中段 $D$ 保留真实磁场单位 $S=(s_i)_{i\in D}$。两端都取零角，删去两端层后两张场表组成 $h=u+v$，没有额外中段场。记 $G$ 为同一张删端图撤去 $h$ 后在 $D$ 的单分量零场核，$A=G\otimes I_2$，$B=\mathbb E_h SS^{\mathsf T}$，$\lambda=t/X_R$，$0\le t\le t_0$。以下 $A,B$ 为矩阵，两枚端标改记 $A_*,B_*$。

## 结论

设 $P_\lambda$ 是 $Y=\sqrt\lambda S+Z$ 的律，$Z$ 是标准高斯，$Q_\lambda=\mathcal N(0,I+\lambda A)$。则在曲率纪录 $T=T_R\ge1$ 上

$$
 \boxed{\qquad D(P_\lambda\Vert Q_\lambda)
                         \le C_{t_0,c_0} T^{2\theta} .\qquad}       \tag{1}
$$

特别地，[真实报告下后验端标趋于完全相关](report.md#定理)的结论 (1) 原样延伸到 $\Delta=3/4$。这里需要匹配的二次项，即使只控制一个固定精度的角信息，也不能把可能发散的 $\lambda^2\operatorname{Tr} A^2$ 留在上界中。与[真角观测的补偿熵](../exit/subtraction.md)和[角度二次参考](../exit/reference.md)类似，下文按整个观测表同时扣除这个贡献。

## 纯噪声熵只需二阶矩对数的一半

对任意有限维有界随机向量 $U$ 和标准高斯 $\gamma$，设 $f$ 是 $U+Z$ 对 $\gamma$ 的密度。则

$$
               \int f\log f\,d\gamma
                \le \tfrac12\log\int f^2d\gamma
                =\tfrac12\log\mathbb E e^{U\cdot U'} .             \tag{2}
$$

此处 $U'$ 是独立副本。写 $g=\log f$。它是 $x\mapsto\log\mathbb E\exp(x\cdot U-|U|^2/2)$，因而凸且一阶导数有界。取与 $U$ 独立的标准布朗运动 $W_s$，$0\le s\le1$，置

$$
 X_s=W_s+sU,\qquad
 v_s=\mathbb E[U\mid X_r,\ 0\le r\le s]
     =\mathbb E[U\mid X_s],\qquad
 Y_s=X_s+\int_0^s v_r\,dr .
$$

第二个等号因布朗桥部分与终点和漂移独立。特别 $v_1=\nabla g(X_1)$。令
$$
 b(s,x)=\tfrac12\log\mathbb E\exp(2g(x+\sqrt{1-s}Z)).
$$
热方程给 $\partial_s b+\frac12\Delta b=-|\nabla b|^2$。对 $b(s,Y_s)$ 用 Itô 公式取平均，漂移 $U+v_s$ 可换成 $2v_s$，因 $Y_s$ 是观测历史的函数。故

$$
 \mathbb E g(Y_1)-b(0,0)
    =\mathbb E\int_0^1(2v_s\cdot\nabla b-|\nabla b|^2)ds
    \le\mathbb E\int_0^1 |v_s|^2 ds .
$$

各导数在固定维度可由 $U$ 的有界性控制。另一面，凸性和条件期望的鞅性给
$$
 \mathbb E[g(Y_1)-g(X_1)]
      \ge \mathbb E\left[v_1\cdot\int_0^1 v_s\,ds\right]
      =\mathbb E\int_0^1|v_s|^2ds .
$$
相减得 (2)。末项由高斯积分直接得到。常向量 $U$ 给等号。

## 重叠中只保留一次穿层的项

令 $\mathcal B_h(b)=\log\mathbb E_h\exp(b S\cdot S')$，其中 $S'$ 为独立副本。对 $0\le b\le 2t_0/X_R$ 有

$$
           \mathcal B_h(b)\le\tfrac12 b^2\operatorname{Tr} A^2
                                      +C_{t_0,c_0}T^{2\theta}.      \tag{3}
$$

这里各轨迹在竖边上只按 $D$ 中的点求和，特别是主项不放大到整个柱。

给两份之间的这些竖边共同强度 $x\in[0,b]$，则 $\mathcal B_h'(x)$ 是实际双层在各个对应点的点积均值之和。给定 $i\in D$，取 $r=\lfloor cR\rfloor$，其中 $c=c(t_0,c_0)$ 充分小。将两份 $Q_r(i)$ 之外的全部点都固定到第一轴正向。由 Ginibre，这只会增大点积均值。对侧壁不完整处，保留与原柱的交集，未添普通边。所得小盒系统在两份内部具有相同的非负边界场。由[双层小盒磁化 (3)](difference.md#小盒内真实的双层磁化)，中心均值至多 $C a_R T^\theta$。该磁化上界可先将缺点补齐，但以下的协方差上界只用未补齐的小盒。

记 $\widehat G$ 为一份小盒自由零场核，限制到 $D\cap Q_r(i)$。令 $K(x)$ 表示两份上同一位置表的带场横向核，$P$ 交换两份。由[普通边导数](../../large-charge/derivative.md)有逐项比较
$$
 K'(x)\le K(x)P K(x),\qquad K(0)\le\mathcal G=\operatorname{diag}(\widehat G,\widehat G).
$$
因 $\|\widehat G\|\le C X_r$，取 $c$ 充分小可使 $x\|\widehat G\|\le1/2$。故 $K(x)\le (I-x\mathcal G P)^{-1}\mathcal G$ 逐项成立。点积均值中纵向的连通项至多为横向项，于是

$$
 \begin{aligned}
 \langle s_i\cdot s_i'\rangle_{x,h}
   &\le C a_R^2 T^{2\theta}
           +2\sum_{l\ge0}x^{2l+1}(\widehat G^{2l+2})_{ii}\\
   &\le C a_R^2 T^{2\theta}+2x(G^2)_{ii}+C x^3(G^4)_{ii}.
 \end{aligned}
$$

最后用 $\widehat G\preceq\|\widehat G\| I$ 控制四次以上的对角幂，另用增边的逐项比较把二次、四次幂放到 $G$。因此虽各点的小盒不同，求和后首项以外只出现两个固定的迹。

对任意 $2\Delta<p<2$，有 $G(i,j)\le C a_R^2(R/(1+|i-j|))^p$，故

$$
        \|G\|\le C X_R,\qquad
        \operatorname{Tr}G^3\le C X_R^3,\qquad
        \operatorname{Tr}G^4\le C X_R^4.                            \tag{4}
$$

第二项由固定一点后对三步卷积用 $\ell^{3/2}$ 的 Young 不等式得到，第三项再用算子范数。对 $x$ 积分，$b |D|a_R^2\le C_{t_0}$，且 $2\operatorname{Tr} G^2=\operatorname{Tr} A^2$。这给出 (3)。

## 匹配参考

取 $U=\sqrt\lambda S$，由 (2)、(3) 得
$$
 D(P_\lambda\Vert\gamma)\le
           \tfrac14\lambda^2\operatorname{Tr} A^2+C T^{2\theta}.
$$
用高斯密度公式，$L=\lambda A(I+\lambda A)^{-1}$，有

$$
 \mathbb E_{P_\lambda}\log\frac{dQ_\lambda}{d\gamma}
   =\tfrac12\operatorname{Tr}(\lambda A-\log(I+\lambda A))
     +\tfrac\lambda2\operatorname{Tr}(L(B-A)).
$$

第一项与 $\tfrac14\lambda^2\operatorname{Tr}A^2$ 相差至多 $C\lambda^3\operatorname{Tr} A^3\le C'$。在第二项中 $\operatorname{Tr}(A(B-A))\ge0$，因为两色之和读点积，且 $G$ 逐项非负。由 $0\preceq\lambda A-L\preceq\lambda^2 A^2$，有

$$
 \lambda\operatorname{Tr}(L(B-A))
       \ge-\lambda^3\operatorname{Tr}(A^2 B)
       \ge-C(1+T^{2\theta}).
$$

确实，带场点积至多为 $2G(i,j)+m_i m_j$，其中 $m_i$ 为两端同角的单份均值。故 $\operatorname{Tr}(A^2 B)\le 2\operatorname{Tr}G^3+\|G\|^2\sum_{i\in D}m_i^2$，再用 (4) 及 $m_i\le C a_RT^\theta$。这就证明 (1)。

## 返回二值试验

由[匹配参考的旋转 Fisher 估计](../pressure/rotation.md)，$I_J$ 在精度 $t/X_R$ 处至多为常数乘精度 $3t/X_R$ 的匹配相对熵，常数只需 $t\|A\|/X_R$ 的上界。这里 $J$ 是所有格点上的共同直角旋转生成元，正与 $A$ 对易。因此 $I_J\le C_{t_0,c_0} T^{2\theta}$，即使 $\Delta=3/4$ 也成立。将它代入[两枚端标](report.md#两个端标)，即可得到
$$
 \mathbb E\left\|\mathcal L(A_*,B_*\mid Y)
            -\tfrac12(\delta_{++}+\delta_{--})\right\|_{\rm TV}
         \le C_{t_0,c_0}T^{\rho-\delta/2}+C e^{-cT^{2\rho}} .
$$
该结果是无界纪录的必要现象。尚需在至少一个固定精度使两个端标发生可检测的损失，方能由它反推热迹有界。
