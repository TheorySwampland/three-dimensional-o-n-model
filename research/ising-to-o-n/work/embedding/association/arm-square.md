# 普通单臂的访问概率也有发散的平方和

三维最近邻零场铁磁 XY 模型，取自由态和 $\beta_\chi\le\beta\le\beta_m$。[普通单臂](../../xy-threshold/arm.md)从 $0$ 出发，令 $A(x)$ 为访问概率，$T_x$ 为总停留时间。$A(x)=a_{2x-0}$ 是[一荷系数](../../xy-threshold/fusion.md)的一个特例。则
$$
        \boxed{\qquad
           \sum_x A(x)T_x=\infty\quad\text{几乎必然},\qquad
           \sum_x A(x)^2=\infty .
        \qquad}                                                          \tag{1}
$$
与 $B_R=\sum_{Q_R}G(x)^2$ 相比，这里每个远点都有 $A(x)=o(G(x))$。沿任意固定的平移 $j$，还可同时把第一式的 $A(x)$ 换为 $A(x-j)$。

## 确定性削弱的价格

对任意确定的 $0<r_v\le1$，用[最后一步切开](last-exit.md)的 $\Lambda_j(r)$。有
$$
          1-\Lambda_j(r)
                \le C_\beta \sum_x (1-r_x^2) A(x-j).                       \tag{2}
$$
先作有限处的改动，固定另一端 $b$。对任一条格边 $e=xy$，在从原图降到改图的插值图 $J'$ 上，
$$
        0\le\frac{\partial G^{J'}(j,b)}{\partial J'_e}
             \le\tfrac12 c^{J'}(x+y-j-b)
             \le\tfrac12 c(x+y-j-b).
$$
第一上界是[点积协方差的精确比较 (1)](../energy.md#精确比较)，最后一步由 Ginibre。对所有改动边积分，再除以 $G(b)$ 并送远，右侧每条边留下
$$
                  \tfrac\beta2(1-r_x r_y)a_{x+y-j}.
$$
按原图[沿一条近邻键移荷](../energy.md#有界电荷的局部换位)，$a_{x+y-j}$ 同时不超过 $C_\beta A(x-j)$ 和 $C_\beta A(y-j)$，常数与各点无关。因 $1-r_xr_y\le (1-r_x^2)+(1-r_y^2)$，按端点归集得到 (2)。最后用有限处截断的单调极限。

更强地，若 $\Lambda_j(r)=0$，则 (2) 右侧必须无穷。事实上恢复任意有限内窗的全部半径后，$\Lambda_j$ 仍是零，见[有限处正改动](tail-cost.md#耗尽次序)。对只保留盒外削弱的半径再用 (2)，可知每个外尾的和都至少为正常数。

## 应用

普通臂的全部剩余半径 $p_x^2=1-T_x$ 几乎必然处处严格正，且由[最后一次离盒 (1)](last-exit.md#结论)，$\Lambda_j(p)=0$ 对所有 $j$ 同时成立。应用刚证的确定性结论即得 (1) 第一项和所有平移。由[普通臂的时间均值](../../xy-threshold/remaining.md#从时钟到一阶矩) $\mathbb E_0 T_x=A(x)/2$ 和 Tonelli 得第二项。

因而若 $\Gamma,\Gamma'$ 是两条独立普通臂，则给定几乎每条 $\Gamma$，$\Gamma'$ 与它共访的不同顶点数有无穷条件期望。这里还没有从无穷期望推出几乎必然的无穷次相交。
