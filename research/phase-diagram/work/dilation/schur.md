# 避开点集的二点阵与删一点后的差

研究推导，待复核。沿用[擦圈与避开的总长](retain.md)的有限图及 $N\ge2$，$D$ 是任意点集，$O=V\setminus D$。在全部原顶点上定义对称阵
$$
        K^D_{ij}=
           \sum_{\substack{P:i\to j\text{ 自避}\\V(P)\subseteq O}}
                 w(P)\frac{W(D\cup V(P))}{W(D)} .
$$
若任一端点在 $D$ 则定义为零。$K^\varnothing=G$。本页把避开的总长化到一个有秩限制的比较，证明了正半定性和删第一点时的秩界。删任意多点后的秩界仍是条件。

## 总长只需要控制少数方向

任意有限图有
$$
   \boxed{\quad
         K^D\succeq0,\qquad
         0\le K^D_{ii}\le1,\qquad
         E(D)=\tfrac12\operatorname{tr}(J K^D).
        \quad}                                                       \tag{1}
$$
在三维最近邻偶周期令 $\Delta$ 为正格 Laplace 阵，$J=\beta(6I-\Delta)$。写
$$
        b_D=\sum_i(1-K^D_{ii}),\qquad
          r_D=\#\{\text{$G-K^D$ 的严格正特征值，计重数}\}.
$$
$b_D$ 是[按 $D$ 擦圈的完整访问集](../inequality/erase.md#记号和结论)的平均大小，$D$ 中各点也计入。此处 $b_D$ 与[独立抽圈](retain.md#给定骨架后的独立抽圈)中的圈数不同。则
$$
  \boxed{\quad
    2\big(E(D)-E(\varnothing)\big)
         \le -6\beta b_D+
         \beta\|\Delta^{1/2}G\Delta^{1/2}\|\,r_D
         \le -6\beta b_D+C_N r_D .
     \quad}                                                         \tag{2}
$$
确实 $K^D_{ii}=W(D\cup i)/W(D)$ 对 $i\in O$ 就是未访概率。总长式是[逐键式 (4)](retain.md#真实变温)。用 (1)，
$\Delta^{1/2}(G-K^D)\Delta^{1/2}$ 的正特征值个数至多 $r_D$，单个至多 $\|\Delta^{1/2}G\Delta^{1/2}\|$，得 (2)。最后用周期非零频率的[红外界](../../../ising-to-o-n/work/continuity/periodic.md#从等长到连续)，常量方向已被 $\Delta$ 去掉。

若按[磁路](retain.md#两个读数)取 $D$，$\mathbb E b_D\le 1+\sum_e m_e\le1+C_N\beta\chi_L$。因此在逆温正紧区间，一次倒数的正向粗界只需 $\mathbb E r_D=O(\chi_L)$，更强的逐点集条件 $r_D\le C|D|$ 也足够。这里用的是正方向的个数，不要求 $G-K^D$ 整体半正定。

## 一个普通球面图的混合

用[主子式的变换](../inequality/erase.md#主子式的变换)记号，$M=\operatorname{diag}(t)-J/2$，$F=\det M^{-\alpha}$，$\Delta_D=\det M_{OO}/\det M$，$R^O=(M_{OO})^{-1}$，延拓到 $D$ 为零。这里有下标的 $\Delta_D$ 是主子式，与上一节的格 Laplace 阵区分。写 $U_D$ 为 $F\Delta_D$ 的径向逆变换，即所引页的标量 $K_D(r)$。则在 $r=\mathbf1$，
$$
    K^D_{ij}=
       \frac{\alpha}{U_D}
            \mathcal L^{-1}(F\Delta_D R^O_{ij}),\qquad
    F\Delta_D=\det(M_{OO})^{-\alpha}\,\Delta_D^{\alpha+1}.          \tag{3}
$$
第一式把 $R^O$ 中的路擦圈合并主子式即可，和[两条不交路](avoid.md#一条路擦圈另一条避开它)相同。第二式右边两因子都是正测度的变换。特别 $\Delta_D^{\alpha+1}$ 用
$$
 \log \Delta_D=-\sum_{i\in D}\log t_i+
        \sum_{\substack{\text{碰到 }D\text{ 的有根有向闭步列 }C}}
         \frac1{|C|}\prod_{x\to y\in C}\frac{J_{xy}}{2t_x}
$$
乘 $\alpha+1$ 后取指数。对大正 $t$ 收敛，负幂逐项按 Gamma 公式取逆，允许在未访问的位置有零点质量。这不需要 $\alpha+1$ 为整数。

将后一因子的径向时间 $s$ 和前一因子的径向时间 $\rho$ 按卷积在 $r=\mathbf1$ 取样，归一化为概率，记期望为 $\mathbb E_D$。即在 $D$ 上由后一因子供给全部时间，在 $O$ 上 $\rho_i=1-s_i$，按前一因子在 $\rho$ 的径向密度给后一因子加权。设
$$
        \mathcal G_{ij}
         =\sqrt{\rho_i\rho_j}\langle u_i\cdot u_j\rangle_\rho ,
$$
其中 $u$ 是 $O$ 上 $N$ 分量单位球面，边强 $J_{ij}\sqrt{\rho_i\rho_j}$，矩阵向 $D$ 延拓为零。式 (3) 恰给
$$
                      \boxed{K^D=\mathbb E_D\mathcal G.}             \tag{4}
$$
这证明了 (1) 的半正定性。此处从外图时间扣掉的是升维后所有碰到 $D$ 的圈的时间，不能只扣掉[擦去的那份](retain.md#给定骨架后的独立抽圈)。

## 删一点

令 $i\in O,\ t_i^*=K^D_{ii}>0$。在 (4) 的条件图上记
$$
      z_j=\sqrt{\rho_j}(u_j^1+\mathrm i u_j^2),\qquad
      H_i(f)=\frac{N(N+2)}8\langle z_i^2\bar z_f^2\rangle_\rho,
        \qquad \bar z_f=\sum_j f_j\bar z_j .
$$
允许任意实表 $f$，点指标与实表下标按双线性使用。则
$$
 \boxed{\begin{aligned}
       t_i^* K^{D\cup i}_{ff}
          &=\mathbb E_D[\rho_i\mathcal G_{ff}-H_i(f)],\\
       t_i^*(K^{D\cup i}_{ff}-K^D_{ff})+(K^D_{if})^2
          &=\mathbb E_D[\mathcal G_{if}^2-H_i(f)]\\
          &\qquad +\operatorname{Cov}_D(\rho_i,\mathcal G_{ff})
                               -\operatorname{Var}_D(\mathcal G_{if}).
 \end{aligned}}                                                      \tag{5}
$$
第二式右边的第一行非负。事实上固定 $u_i=e_1$ 后，$H_i(f)$ 等于 $\rho_i$ 乘 $f$ 窗的第一分量平方均值减第二分量平方均值，两个分量都含 $\sqrt\rho$。这由绕根轴平均，即[固定一点的二荷式](../doubling/charge.md)得到。第一分量方差不超过第二分量方差，由非负同向场下[单侧荷源的对数凹性](../../../ising-to-o-n/work/phase-diagram/charge.md)，允许有符号方向。$f_i$ 在固定根后只改常数。于是 $H_i(f)\le\mathcal G_{if}^2$。

为证 (5)，在 (3) 使用
$$
   \Delta_{D\cup i} R^{O\setminus i}_{ff}
                =\Delta_D\big(R^O_{ii}R^O_{ff}-(R^O_{if})^2\big).
$$
在第一因子的逆变换中，
$$
  \frac{\mathcal L^{-1}[\det(M_{OO})^{-\alpha}(R^O_{if})^2]}
                 {\mathcal L^{-1}[\det(M_{OO})^{-\alpha}]}
       =\frac12\langle z_i^2\bar z_f^2\rangle_\rho
       =\frac{H_i(f)}{\alpha(\alpha+1)} .
$$
这是同号复高斯配对。对 $\det(M_{OO})^{-\alpha}R^O_{ff}$ 用 $-\partial_{t_i}$，另给 $R^O_{ii}R^O_{ff}$ 的对应比值是
$\rho_i\mathcal G_{ff}/\alpha^2-H_i(f)/(\alpha^2(\alpha+1))$。又 $U_{D\cup i}/U_D=t_i^*/\alpha$，代入即得。第二式仅重新分组。

$D=\varnothing$ 时没有混合余项，故无条件有 $K^{\{i\}}\succeq G-G_{\cdot i}G_{i\cdot}$。一般情形即使只对满足 $K^D_{if}=0$ 的 $f$ 保住 (5) 左边非负，按点相加也有 $r_D\le |D|$。确实每步的差 $K^D-K^{D\cup i}$ 在一个余维至多一的子空间上非正，取这些空间之交即可。这里尚未控制第二式中的混合余项。
