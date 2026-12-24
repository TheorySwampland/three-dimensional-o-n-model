# 一侧次数上的局部正交向量

**研究推导，待复核。** 取有限二分图 $V=E\cup O$ 上的 XY，边 $ij$ 的作用为 $2J_{ij}s_i\cdot s_j$，$J_{ij}\ge0$。可以有任意实角外场，但下述试验向量所在的点不得直接受场。因而也可在整格任意 Gibbs 态上使用。结果给出物理二点逆矩阵的一族局部上界，右边只读[平面次数](degree.md)的一点和相邻两点边缘。不要求这些次数的配对展开逐项为正。

## 公式

按二分色取 $w_i=z_i$ 于 $E$，$w_j=\bar z_j$ 于 $O$，$z_i$ 为原自旋的复记法。令
$$
        A(w)=\exp\left\{\sum_{i\in E,j\in O}J_{ij}w_iw_j
                                  +\sum_i h_i w_i\right\},\quad
        Z=\|A\|_2^2 .
$$
内积取 Haar 乘积，$h_i$ 可为复数。按 $A$ 在单项式 $w^n$ 上的系数模平方除以 $Z$ 得次数 $n$ 的概率，以 $\mathbb E$ 记其期望。取无场点集 $E_0\subset E,O_0\subset O$。写 $G$ 为 $z_i$ 在 $E_0\cup O_0$ 上的 Gram 矩阵，即 $G_{ij}=\langle\bar z_i z_j\rangle$，为正定 Hermitian 矩阵。

对每个 $i\in E_0$，取实函数 $a_i(m)$，$m=0,1,\ldots$，至多多项式增长。记 $\Delta a(m)=a(m)-a(m-1)$，$m=0$ 时含 $m^2$ 的项取零，置
$$
 \begin{aligned}
        b_i&=\mathbb E a_i(n_i),\\
        c_i&=\mathbb E[(2n_i+1)a_i(n_i)^2+n_i^2(\Delta a_i(n_i))^2],\\
        p_j&=\Pr(n_j=0)\quad(j\in O_0),\qquad
        B_{ij}=J_{ij}\mathbb E[a_i(n_i)\mathbf 1_{\{n_j=0\}}].
 \end{aligned}
$$
则 $D=\operatorname{diag}(b_i,p_j)$ 满足
$$
      \boxed{\qquad
       D G^{-1}D\ \preceq          \begin{pmatrix}
              \operatorname{diag}(c_i)&-B\\
              -B^{\mathsf T}&\operatorname{diag}(p_j)
          \end{pmatrix}.
      \qquad}                                                       \tag{1}
$$
例如 $a_i(m)=1/(m+1)$ 时
$$
             b_i=\mathbb E\frac1{n_i+1},\qquad c_i=1
$$
因为每个 $m$ 上的两个平方项之和都是一。次数概率生成函数给
$$
       B_{ij}=J_{ij}\int_0^1
         \frac{Z(t_i=t,t_j=0)}{Z(1)}\,dt ,
$$
这里 $Z(t)$ 将每个角耦合乘 $\sqrt{t_i t_j}$，其它位置参数为一。因而右端涉及同一个根路径中先删去一端再在另一端作一次停留的配分比。

## 直接构造

在非负次数的 Hardy 空间上，写 $S_i$ 为乘 $w_i$，$N_i$ 为次数算子，$P_{i0}$ 为零次投影。必要时将这些向量放进全部 Laurent 空间，负一次乘子明写为 $\bar w_j$。设
$$
        Q_i=\partial_{w_i}-\sum_j J_{ij}S_j,\qquad
        Q_i^*=S_i(N_i+1)-\sum_j J_{ij}S_j^*
                            \quad(i\in E_0).
$$
有 $Q_i A=0$。先取
$$
       R_i=Q_i^* a_i(N_i) A
                    -\sum_{j\in O}J_{ij}\bar w_j P_{j0}a_i(N_i)A,
        \qquad T_j=\bar w_j P_{j0}A\quad(j\in O_0).
$$
负一次部分对不同 $j$ 正交，并与所有 Hardy 向量正交。把 $\Phi_k=z_k A$ 作为物理向量。对 $k\in E_0$，用 $Q_i S_k A=\delta_{ik}A$ 得
$$
           Z^{-1}\langle R_i,\Phi_k\rangle=\delta_{ik}b_i .
$$
对 $k\in O_0$，可写 $\Phi_k=S_k^*A+T_k$，且 $Q_i S_k^* A=J_{ik}P_{k0}A$。这项与 $R_i$ 的负一次部分抵消，故内积为零。$Z^{-1}\langle T_j,\Phi_k\rangle$ 仅在 $j=k$ 时非零，此时为 $p_j$。$R,T$ 的交叉 Gram 除以 $Z$ 是 $-B$。

对 $i,l\in E_0$，有对易式
$$
     [Q_i,Q_l^*]=\delta_{il}(2N_i+1)
                              -\sum_{j\in O}J_{ij}J_{lj}P_{j0}.
$$
第二项和 $R_i,R_l$ 的负一次部分的内积抵消。其余还需计算
$$
       \langle Q_l a_i(N_i) A, Q_i a_l(N_l) A\rangle .
$$
当 $i\ne l$ 时为零。$i=l$ 时除以 $Z$ 得 $\mathbb E[n_i^2(\Delta a_i(n_i))^2]$，因为在每个 $w^n$ 上与多项式微分交换次序多出 $n_i\Delta a_i(n_i)$，其余乘子均与 $a_i(N_i)$ 对易。这样得到右边的整张 Gram 表。把这些向量投影到 $\Phi_k$ 的张成空间，便是 (1)。指数级数系数有任意阶矩，因此以上乘法和微分可以逐次作在所给函数上。

## 传到任意外角及有限次试验

取 $E_0,O_0$ 在一个有限内窗。给定更大窗口外的全部实自旋，刚才的联合 Gram 矩阵半正定。对该条件取平均，左上物理块变成实际 $G$，另外各项只读次数边缘。由[局部平面次数](degree.md#概率及一份混合观测)，其生成函数在每个有限集都正是相应原 Gibbs 律下的削弱配分比。故不需另对随机矩阵取逆以后作 Jensen，先平均联合块再取 Schur 补即得全格式。$n_i$ 的一致指数矩可直接将 $t_i$ 增大到任意固定正数。

若只保留上式的右端正性，可对所有 $a_i$ 在有限支撑上优化。设 $P_i(m)=\Pr(n_i=m)$。对实数 $u_j$ 写
$$
          k_i(m)=\sum_{j\in O_0} J_{ij}u_j
                              \Pr(n_j=0\mid n_i=m).
$$
则
$$
   \sum_{i\in E_0}\sup_{a_i}
       \left[2\sum_m P_i(m) k_i(m)a_i(m)-c_i\right]
                       \le\sum_{j\in O_0} p_j u_j^2 .              \tag{2}
$$
这是一维三对角二次式的检验，零概率下条件值任取。只用 $a_i(m)=1/(m+1)$ 的各自倍数，得到 $\sum_i(\sum_j B_{ij}u_j)^2\le\sum_j p_j u_j^2$。这里没有证明这些局部信息已能控制任意远处的配分比。
