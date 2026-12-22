# 三维相图交接

三维最近邻单位球面铁磁，固定有限整数 $N\ge2$。$m_\beta$ 为最大体磁化，$M_\beta(h)$ 为齐次正场磁化。下述研究推导待复核。零磁化点包括两个临界端点，未假定两者相同。

## 已得结论

* [正场幂界 (1)](ordering/bubble.md)（`bc55536`）给出 $m_\beta=0$ 时 $M_\beta(h)\le C h^{1/125}$、$m_{\beta'}\le C|\beta'-\beta|^{3/314}$。常数可依赖 $N$ 和正紧逆温区间。[$N=2$](ordering/circle.md) 的场指数可取 $1/33$。
* [刚度 (1)、(4)](ordering/stiffness.md)（`5c7e551`）补齐 $N=3$。体刚度连续，$m=0$ 时为零，$m>0$ 时为 $m^2/A_T$，其中 $A_T$ 是纯态单个横分量的牛顿核系数。周期正方形截面先取无限柱长，面积 $A\to\infty$、$1\le q=o(A)$ 时，$AE_q/[q(q+N-2)]$ 在两种情形分别趋于无穷和 $1/(2\rho_*)$。

## 停点与缺口

* **自由盒固定中心。** [最新一步 (1)](center/enlarge.md)（`d3f1b15`）将 $m=0$ 时全列收敛到唯一平移不变态的范围从 $N\ge1136$ 扩至 $N\ge852$。[$2\le N\le4$](../ising-ii/center.md) 已覆盖。余下 $5\le N\le851$。由[柱端估计 (2)](center/decay.md)和[采样 (1)](../ising-ii/prism/sampling.md)，只需 $\lfloor N/2\rfloor a_*>1$。目前 $N\ge7$ 时 $a_*=4/1701$。接续可改进[窗口比较](center/smooth.md)对盒长的限制和[预测误差 (4)](center/predict.md)要求的 $2p>3a$，或在[柱端积分 (6)](../center-plane/tilt-cost.md)省去一个对数。
* **任意 Gibbs 态唯一性。** $m=0$ 已有[平移不变态唯一](../continuity/face.md)。[横核判据 (1)](boundary/gap.md)只须沿一列 $h\downarrow0$ 控制 $h\sum_x\sqrt{K_h(x)}$，即可覆盖沿一根轴可逼近的态。$N\ge3$ 也可走[两次读数 (1)、(2)](center/scale.md)，例如证明正场横向二阶长度满足 $hM(h)\xi(h)^3=O(1)$。还须排除异常纯态中[相反符号无穷簇共存](boundary/interface.md)。
* **排除重入。** $N\ge3$ 仍开放。若有序分支有有限右端，[单个远点的终止与继续热响应积分 (1)](ordering/confinement.md)必发散。下一步只需沿一列趋向右端的有序点给出单侧上界。另一入口是[长路密度代价 (3)](ordering/length-cost.md)，按正场幂界末段可取 $I(s,\delta)\ge c\delta^{126}$，但只在零磁化点成立。[单点条件](ordering/row.md)不能直接推广到[多点](../phase-diagram/conditional.md)。
