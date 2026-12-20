# 两色终点的乘积只付一次实际访问

采用[径向导数](derivative.md)与[角度输运](transport.md)的记号。先在有限 XY 图取任意正同向场 $h_i(1,1)/\sqrt2$，$\ell_i=r_i=h_i/\sqrt2$。允许 $0\le f_i,g_i\le1$。记 $u_i(f)=M_i[\ell f]/M_i$，$z_i(g)=N_i[r g]/N_i$，$v_i=M_iN_i$。$K_{xy}$ 是横向二点，$\Pr_{xy}$ 是相应的[标记开路律](../predict-ward.md#一任意共同的观测集)。

**定理。** 若 $x,y$ 可以重合，且零核的项记零，则
$$
 \boxed{\quad
     \mathbb E[v_i u_i(f)z_i(g)]\le
       C\sum_{x,y}\ell_x f_x K_{xy}\Pr_{xy}(\gamma\ni i) r_y g_y.
       \quad}                                                       \tag{1}
$$
这里 $C$ 为绝对常数，不损失访问次数。记
$$
            \widetilde K_{xi}=K_{xi}+\sum_{j\sim i} K_{xj}.
$$
若度数、边强与场强有统一上界，则
$$
  \mathbb E[v_i u_i(f)z_i(g)]\le C
        \left(\sum_x h_x f_x\widetilde K_{xi}\right)
        \left(\sum_y h_y g_y\widetilde K_{yi}\right).                 \tag{2}
$$
这是两种不同颜色终点概率的乘积。对同一颜色的平方，不在此作相同断言。

在三维有序温度、$0<h\le1$ 齐次场的自由穷竭极限中，令 $f=g=\mathbf1_{Q_R}$，$\delta=hR^2\le1$，并令 $T_i=\partial_i(B-A)$ 如[径向导数 (1)](derivative.md)。则对任意 $0<\epsilon<1/2$，
$$
             \sum_i\mathbb E[v_i u_i(f)z_i(f) T_i]
                            \le C_{\beta,\epsilon} R^3
                                           \delta^{3/2-\epsilon}.    \tag{3}
$$
因此该文 (2) 右侧第一项在**全格**具有高于一次的幂。

## 一、在指定点拼路

(1) 左侧是 $\mathbb E[M_i[\ell f] N_i[r g]]$。按[两套标记路径](transport.md#一带终点标签的-ising-符号)展开。固定第一色从 $i$ 到 $x$、第二色从 $i$ 到 $y$ 的两条路径。第一条反转后与第二条相接，得到一条 $x$ 到 $y$ 的路径及其中指定的一个 $i$ 出现位置。反向过程唯一，两路均允许零长度。

两套分母由真实角密度消去。在未标记的余图上作坐标幂展开，所有剩余单项式系数非负。各点两色的剩余次数均须为偶数，记为 $2p,2q$。在一固定点，两路访问次数分别为 $j,l$。若该点不是 $i$，由[单点积分](transport.md#三平均后的标记路)其局部权为
$$
      \frac{\mathbb E_0 a^{2p+2j} b^{2q+2l}}{D(p,j)D(q,l)}
            =\frac{\mathbb E_0 a^{2p} b^{2q}}
                         {2^{j+l}(p+q+1)_{j+l}},
 \qquad D(p,j)=\prod_{n=1}^j(2p+2n-1).
$$
$(c)_k=c(c+1)\cdots(c+k-1)$，$\mathbb E_0$ 为单点均匀象限角平均。右侧恰为原 XY 核标记一次完整路径的局部权。

在 $i$ 处，$j,l\ge1$，拼好后只访问 $k=j+l-1$ 次。此处两条路各少起点的一个振幅，故相对于原 XY 路权的比为
$$
 \begin{aligned}
 \frac{\mathbb E_0 a^{2p+2j-1} b^{2q+2l-1}}{D(p,j)D(q,l)}
   \frac{2^k(p+q+1)_k}{\mathbb E_0 a^{2p}b^{2q}}
  &= \frac{\Gamma(p+j)\Gamma(q+l)}
               {2\Gamma(p+j+1/2)\Gamma(q+l+1/2)}\\
  &\le \frac{C}{\sqrt{jl}} .
 \end{aligned}
$$
等号用 $\mathbb E_0 a^u b^v=\mathrm B((u+1)/2,(v+1)/2)/\pi$。不等号也可用 Gamma 函数对数凸性，两相邻半整数点的乘积支配中间整数值的平方。固定拼好的路径与余项，对指定访问位置求和，损失至多
$$
              C\sum_{j=1}^k[j(k+1-j)]^{-1/2}\le C' .
$$
这正是只付一次访问的原因。最后求和所有路径与余图，保留两端标签 $\ell_x f_x,r_y g_y$，得 (1)。

## 二、单点预测

令 $H_x=\mathbb E[Y_x\mid s_i]$，其中 $Y$ 是空轴坐标。由[同号预测 (1)](../predict-ward.md)，
$$
             K_{xy}\Pr_{xy}(\gamma\ni i)
                  \le \mathbb E H_x H_y\le\|H_x\|_2\|H_y\|_2 .
$$
我们有 $\|H_x\|_2\le C\widetilde K_{xi}$。若 $x=i$，单点条件密度有一致正下界，故 $K_{ii}\ge c$。若 $x\ne i$，将给定的角 $\theta_i$ 微分，得到 $Y_x$ 与所有接触 $i$ 的边的角导数之和的条件协方差。由[实向量比较](../real-wick.md#被标记的一条路)，其模至多
$$
                \sum_{j\sim i} J_{ij}K^\circ_{xj}(\mathcal F_{\{i\}}).
$$
按真实 $s_i$ 平均后，条件标记路求和只保留未经过 $i$ 的路径，故期望至多 $\sum_{j\sim i}J_{ij}K_{xj}$。单点密度一致离零，因此 $H_x$ 在整个角区间的总变差至多 $C\widetilde K_{xi}$。再用零均值即得所称二阶范数界，代回 (1) 得 (2)。

## 三、全部起点求和

在齐次正场无限态用 (2)。有限体积极限可直接按[固定正场的两套参数](../road.md#一全格参数与能量)逐点读取。令 $D_i=h\sum_{x\in Q_R}\widetilde K_{xi}$，则
$$
         \sum_i D_i\le C R^3,\qquad
         \sum_i D_i^2\le C h^{3/2}R^6=C R^3\delta^{3/2}.
$$
第一项由 Ward 行和。第二项用 $\sum_x K_h(x)^2\le C h^{-1/2}$ 以及平移三角不等式。具体地，$K_h(x)\le C/(1+|x|)$ 由[最大相关](../maximal.md)或零场横向核支配得到。在 $|x|\le h^{-1/2}$ 内按壳求和，外部用单点上界乘 Ward 行和。

$T_i$ 在原角律下有一致的任意固定阶矩，见[符号条件导数](field.md#对数密度的异点偏导)。对 $0<\eta<1/2$，由 (2) 与 Hölder，
$$
 \begin{aligned}
 \sum_i\mathbb E[v_i u_i z_i T_i]
     &\le C_{\beta,\eta}\sum_i D_i^{2-2\eta}\\
     &\le C_{\beta,\eta}
           \left(\sum_i D_i\right)^{2\eta}
           \left(\sum_i D_i^2\right)^{1-2\eta}
       \le C'_{\beta,\eta} R^3\delta^{3/2-3\eta}.
 \end{aligned}
$$
取 $\eta=\epsilon/3$ 即得 (3)。
