# 保留一窗的完整二荷测度

**研究推导，待复核。** 用[平面半径下的截取](cut.md#真实余图中的两种点权)的全部假设，固定有限 $N\ge4$。三维最近邻单位球面在偶周期磁化率端点 $\beta_*$ 先取偶周期热力学极限。假设 W，取可积二荷纪录及主磁窗，在相应的大周期逼近上给第四轴加极点尺度实场。保留原来剂量的整个正紧区间。

## 两个不同窗之间的混合估计

沿用 $H_y=C(z_y^2\bar z_f^2), K_{xj}^\rho=C(z_x^2\bar z_j^2)$。取有固定正距离的两内支格盒，$x,j$ 在第一盒，$y$ 在第二盒。以下位置字母表示格点。给定任意 $\epsilon>0$，可在同一窗中指定一个对称的点对集 $P$，其补集的 $\omega^{\otimes2}$ 测度上极限不超过 $\epsilon$，使
$$
     \boxed{\qquad
       \mathbf1_{\{(x,j)\in P\}}\,
           \frac{\mathbb E[K_{xj}^{\rho} H_y]}{b^3}
              \quad\text{关于 }\omega_x\omega_j\omega_y\text{ 一致可积}.
         \qquad}                                                     \tag{1}
$$
点对集只看图和实场，$\omega_i=R^{-3}$。补集的损失可用[单窗一致可积 (2)](cut.md#真实余图中的两种点权)在 $\epsilon\downarrow0$ 时去掉。

### 三个位置各冻结一根腿所需的分母

写 $a_i(t)=\langle z_i\bar z_f\rangle_t$，用[同号辅助表](bound.md#删除只涉及一两个点)的 $A_J(t)$。在位置都处于固定内支紧集且各对间距至少 $cR$ 时，$c>0$ 固定，$|J|\le3$，有
$$
                A_J(t)\gtrsim_c g^{|J|/2},\qquad g=g_R.             \tag{2}
$$
先说明零场的点对。令 $M=X_f^4$，$\xi_i=s_i^4+\mathrm i s_i^1$。则
$$
   A_{\{i,j\}}(0)=\langle \xi_i \xi_j M^2\rangle_0,\qquad
   S_{ij}=a_i(0)a_j(0)-A_{\{i,j\}}(0)\ge0,\qquad
   \sum_{ij} f_i f_j S_{ij}=\tau^2 .
$$
首式用转动不变性和同号约束，后两式见[两点亏损](../harmonic/strong.md#一张有限图上的比较)。在所说分离处 $S_{ij}/g\to0$ 一致。确实可按[零场磁腿的内区插值 (1)](../harmonic/chart.md#结论)取 $T=t$、$n=2$，$0<\delta<1/4$ 固定，以 $H=\lfloor R t^{-\delta}\rfloor$ 为单坐标插值宽度。$\xi_i\xi_j$ 的插入已是两个允许的标记，故第二项除 $g$ 后可沿每个坐标以 $O(\log t)$ 次多项式逼近，误差小于任意 $t$ 的负幂。第一项除 $g$ 后在这些位移下变化至多 $O(t^{-\delta})$，由主特征方程及[主窗的一阶差分 (4)](../harmonic/chart.md#主磁窗仅沿一条坐标的内区差分)。在六个坐标逐个用[离散投影](../harmonic/point.md#把积分界用于六个坐标)，每个权绝对值至多 $C(1+\log t)^2/H$。故
$$
          S_{ij}/g
             \lesssim(1+\log t)^{12}
                        (t^{6\delta}\tau^2+t^{-\delta})\to0.
$$
原格上的总量用 $f_i\gtrsim\omega_i/\sqrt g$，所有移位仍在略大内支盒且两点分离。这里 $t\lesssim R^{9/4}$ 如所引证明。在固定 $R$ 可让周期逼近对上述零场有限位置表充分准确。

因 $a_i(0)\asymp\sqrt g$，由[同号表 (3)](bound.md#删除只涉及一两个点)得 (2) 在零场的结论。再按[分子交错](../harmonic/point.md#一份可在极点尺度展开的量)依次插入各 $\xi_i$。每次增加一枚腿，原点重数增加一，去掉原点的分子根计数至多落后一位。实际有
$$
         \left\langle \prod_{i\in J}\xi_i\right\rangle_t
                    =(t/\sqrt2)^{|J|} A_J(t)
$$
因为所有腿都必须接场。故去掉原点幂比较根乘积，$A_J(t)/A_J(0)\ge(1+t^2\tau)^{-|J|}$，同[平移单腿 (2)](../duplicate/shift.md#用原场的磁根控制系数)。这证明 (2) 的带场结论。

取 $P$ 为同窗对间距大于固定小倍数 $R$、并且
$$
      U_{xj}+U_{jx}+L_{xj}\le C_\epsilon,\qquad
      U_{ij}=\frac{B_{i|j}(t)}{\sqrt g\,b},\quad
      L_{ij}=\frac{l_{ij}(t)}{b^2}.
$$
先选分离倍数再选门槛。由[一访和双访的积分](../duplicate/spectral.md#归一化的三个核)满足所需测度要求。三点间所有 $V_{ij}(t)/g$ 都有统一上界，用[分离磁核 (1)](../harmonic/point.md#结论)及零场磁核分离极限。此外 $a_i(t)\lesssim\sqrt g,\ b_i(t)\lesssim b$ 在整个内支盒上成立，见[原场磁根](../duplicate/shift.md#用原场的磁根控制系数)的同号交错及[谱估计 (6)](../duplicate/spectral.md#三腿核分成两项)所用的初值。

### 两条内边

给定 $(x,j)\in P$。角图里先用余弦 Ginibre，对 $K_{xj}^\rho H_y$ 取平均后，只需上控
$$
        b^{-3}\langle z_x^2 z_y^2\bar z_j^2\bar z_f^2\rangle_t
$$
和交换 $x,j$ 后的式子。用[同一纵轴的零方向](star.md#虚边界上的正系数区间)，在 $x,y$ 上取 $q_x=z_x,q_y=z_y$，在 $j$ 上取 $q_j=q(1)_j=2(s_j^1+\mathrm i s_j^3)$，记 $h=\bar z_f$。所需矩即 $b^{-3}\langle q_x^2 q_y^2 q_j^2 h^2\rangle_t$，由平面转动可知 $q_j^2$ 只留下 $\bar z_j^2$。以下各 $i,k,l$ 是这三个位置的不同排列，写 $d_{ik}=(c_i-c_k)^2$，特别 $d_{xy}=0$。

记
$$
 \begin{aligned}
      F_i&=(bg)^{-1}\langle q_i^2 q_k q_l h^2\rangle_t,\\
      T_{ik}&=(b^2\sqrt g)^{-1}\langle q_i^2 q_k^2 q_l h^3\rangle_t .
 \end{aligned}
$$
令常数依赖 $P$ 的门槛和分离倍数。用[主窗作辅助腿的交换](bound.md#只用主窗作辅助腿)，有
$$
 \begin{aligned}
       F_i&\lesssim 1+d_{ik}U_{ki}+d_{il}U_{li},\\
       T_{ik}&\lesssim d_{ik}L_{ik}+F_i+F_k,\\
       b^{-3}\langle q_x^2 q_y^2 q_j^2 h^2\rangle_t
           &\lesssim T_{xy}F_j+T_{xj}F_y+T_{yj}F_x .               \tag{3}
 \end{aligned}
$$
具体地，辅助表每处二荷各一原腿和一根 $h$，分母用 (2)。共有主窗腿也全部冻结。

* 在第一式中指定余腿 $q_i$。和 $q_k$ 或 $q_l$ 移入得相应的 $U$，另一张表只剩普通腿。和 $h$ 一同移入得 $2b_i(t)$，余表 $q_i q_k q_l h$ 以普通配对上控。
* 在第二式中指定余腿 $q_i$。和另一余腿 $q_k$ 移入得 $4d_{ik}l_{ik}(t)$，余表质量至多 $C g^{3/2}$。和 $q_l$ 一同移入得 $F_i$ 的表，余表 $q_i q_k^2h^3$ 质量至多 $C b\sqrt g$，用所有腿接主窗的同号 Rayleigh。和 $h$ 一同移入得 $q_i^2 q_k h^3$，余表为 $F_k$ 的表。
* 在末式中指定 $q_x$ 的余腿。和 $q_y$ 或 $q_j$ 一同移入给前两项。从辅助表移回唯一未冻结的 $h$，给末项。这里没有重新选择 $x$ 与 $j$ 谁在同号侧。

由于 $x,j$ 之间各量有界，$F_x\lesssim1$，$F_y\lesssim 1+U_{jy}$，$F_j\lesssim1+U_{yj}$。且 $T_{xy}$ 中双访系数为零。故 (3) 末行至多为常数乘
$$
                   1+L_{yj}+U_{jy}+U_{yj}+U_{jy} U_{yj}.
$$
前三种核均在一次范数收敛，末项由[排除转置乘积的集中](../duplicate/spectral.md#排除转置乘积和二荷的集中)一致可积。该式不依赖 $x$，所以也在三点乘积测度中一致可积。交换 $x,j$ 相同，完成 (1)。

## 一项未截边缘的乘积

继续用[多小窗截取](cut.md#截取边缘)的 $Q_j,\nu_j,Y_j,\widetilde\nu_j,\widetilde Y_j$，固定 $M,L$。只作总量截取，写
$$
              Y_j^\circ=Y_j\mathbf1_{\{Y_j\le M\}},\qquad
              d_j=Y_j^\circ-\widetilde Y_j\ge0 .
$$
对任意 $k$ 个不同窗的集合 $J$ 有加强的[乘积上界 (5)](cut.md#截取边缘)，
$$
 \boxed{\quad
       \limsup_R\mathbb E
       \left[\prod_{j\in J}\widetilde Y_j+
          \sum_{j\in J}d_j\prod_{l\in J\setminus\{j\}}\widetilde Y_l\right]
           \le 2^k(1+o_{u\downarrow0}(1)).
   \quad}                                                          \tag{4}
$$
每个固定窗组可用同一上界，右侧与 $M,L$ 无关。

为证，在每个窗中先把同窗的两点限到 (1) 的 $P$ 中。若有多对窗，对每个窗取所需的有限交集，测度门槛按窗数分配。误差至多固定常数乘 $M^{k-1}$ 再乘各窗失去的二荷质量的期望，由[单窗一致可积](cut.md#真实余图中的两种点权)可任意小。保留 $P$ 不动，再删跨窗的坏点对。若两端都来自截取过边缘的窗，损失仍由[两份一访的乘积 (2)](cut.md#真实余图中的两种点权)控制。若一端来自 $d_j$，对这份正差测度用未截边缘的 $\nu_j$ 上控，另一端用其截取后的行界，损失至多
$$
    M^{k-2}L
       \sum_{\substack{(x,z)\in P\\(x,y)\in E}}
             v_{jx}v_{jz}v_{ly}\,\mathbb E[K_{xz}^\rho H_y] .
$$
这里 $l\ne j$，$E$ 是[坏点对表](bound.md#删除只涉及一两个点)。先送坏对门槛趋零，(1) 给损失趋零。若同窗两点另被 $E$ 删去，仍用单窗一致可积。以上对每个固定 $k,u,M,L$ 均成立。

在留下的每个元组上，展开 (4) 左侧的各项之和，条件权至多为未截边缘的各 $\nu_j$ 的乘积。确实每个差项只允许对应的一窗未通过边缘截取，其余必须全通过，各项互斥。故同样可用角度 Ginibre 和[好对的首项 (4)](bound.md#小窗上的首项)。最后令 $P$ 的原始缺失测度趋零，证明 (4)。
