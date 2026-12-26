# 一层自旋对无磁化发散点的逐温度检验

研究推导，待复核。三维最近邻，任意固定 $N\ge2$。逆温在预定正紧区间。记
$$
    \mathcal Z=\{\beta\in\mathcal D_N:m_*(\beta)=0\},\qquad
         n=4R,\quad R=2^j,\qquad u=R^{-9/5}.
$$
只在边长 $n$ 的偶周期立方体计算。取 $h=b_{\beta,n}(u)>0$ 使有限图每点增压为 $u$，齐次场 $H$ 长度为 $h$。$M_n$ 为磁化长度。取坐标平面内任意边长与 $R$ 同阶的正方形 $B$，写
$$
       y_B=|B|^{-1}\sum_{i\in B}s_i,\qquad
       A_R=\{u^{3/8}\le |y_B|\le u^{1/32}\}.
$$

## 只读一张正方形

对每一个固定 $\beta$ 有
$$
 \boxed{\qquad
       \Pr_{\beta,H,n}(A_R)\longrightarrow\mathbf1_{\mathcal Z}(\beta).
       \qquad}                                                      \tag{1}
$$
在 $\mathcal Z$ 上误判概率一致至多为 $C e^{-cR^{1/5}}$，在可和集及有序集各自的紧子集上也有这样的界，常数可依赖紧子集。还可以只取确定点集 $B$，将指数 $R^{1/5}$ 换成 $|B|u$，只要 $|B|u\to\infty$。

确实，由[有限周期与体增压误差 (2)](../rootwave/strip.md#实场中两张相隔的整层与周期压强的绝对误差)及凸性，$h/b_\beta(u)\to1$ 在正紧温区一致。这里 $b_\beta$ 是体增压的正反函数。又 $u\le h M_n\le 2u$。因此，
$$
 \begin{array}{c|c|c}
       & b_\beta(u) & M_n \\ \hline
   \beta\notin\mathcal D_N  &\asymp \sqrt u&\asymp\sqrt u\\
   \beta\in\mathcal Z & c u^{61/64}\le b_\beta(u)\le C u^{11/16}
                          & c' u^{5/16}\le M_n\le C' u^{3/64}\\
   m_*(\beta)>0 &\asymp u&\asymp 1 .
 \end{array}                                                        \tag{2}
$$
第一行由[有限磁化率和正场积分](../pressure/strip.md#正则化的一次倒数)得到，在可和紧集可用 $P_\beta(h)\le S(\beta)h^2/2$ 及 $S$ 的局部有界性。第二行用[全分量弱场下界](../disorder/average.md)及[无磁化实场上界](../sampling/sparse.md)给出的 $P_\beta(h)\lesssim h^{1+3/61}$，XY 用[磁化起点上界](../response/cut.md#结论)及 Ginibre。第三行用 $P_\beta(h)\ge h m_*(\beta)$。这三个范围的先验划分仅依据[阈值的已知方向](../../input/README.md#哪些温度必须分清)。

令 $e=H/h$。由[同向背景下的次高斯界 (6)](../../../ising-to-o-n/work/ising-ii/semicircle.md#逐点停止给出任意向量扰动)，对每个单位方向 $v$ 有
$$
   \log\langle \exp\{t\,v\cdot(y_B-M_n e)\}\rangle_{\beta,H,n}
                   \le \frac{t^2 M_n}{2 h |B|}.
$$
用的是横向普通二点逐项非负和 Ward 行和 $M_n/h$。选各个坐标及其相反方向，得到
$$
     \Pr\{|y_B-M_n e|\ge M_n/2\}
            \le 2N\exp[-|B|hM_n/(8N)] .
$$
由 (2) 在余下事件上正确判别三种情形。还可把硬截断换成支于原区间、在 $[2u^{3/8},u^{1/32}/2]$ 上为一、值在 $[0,1]$ 的连续函数。

## 把检验写成同一函数的期望差

以下取原正方形。可在与 $B$ 分开的另一片三层厚度区域，构造一致有界的向量函数 $A$，不读 $\beta,H$，使给定观察点以外的全部自旋时
$$
                       |\mathbb E_{\beta,H,n}(A\mid\mathcal F)-H|
                                   \le C R^{-6}.                    \tag{3}
$$
这里允许零场，$B$ 全部在 $\mathcal F$ 内。取[两块插值及先定位式 (2)、(3)](../response/parameter.md#单条边的观测与两条边的插值)，参数集取逆温紧区间乘单位场球。一批二点块估出 $\theta_0$，用另一批互不相邻二点块成对取多项式 $P$ 的平均，次数取五。取 $\theta_0+\operatorname{av} P$ 的向量场坐标即可，条件均值误差至多为 $C\mathbb E[|\theta-\theta_0|^6\mid\mathcal F]$。在共同旋转下 $A$ 按向量变换。

写 $F_R=A\cdot y_B\,\mathbf1_{A_R}$，$\Delta$ 表真实齐次场与零场周期读数的差。有
$$
 \boxed{\qquad
       L_R(\beta)=\frac{\Delta F_R}{hM_n}
               \longrightarrow\mathbf1_{\mathcal Z}(\beta),\qquad
       -o(1)\le L_R(\beta)\le1+o(1)
                       \quad\text{在整个预定温区一致}.
       \qquad}                                                      \tag{4}
$$
末尾的一致性仅指两个不等式。因为由 (3)
$$
     L_R(\beta)=\Pr_{\beta,H,n}(A_R)+
                         O\!\left((|B|u)^{-1/2}+R^{-6}/u\right),
$$
其中 $e\cdot(y_B-M_n e)$ 直接用二阶界。$F_R$ 本身内部旋转不变，且 $\|F_R\|_\infty\le C u^{1/32}$。因此在每个固定正紧区间 $J$，
$$
             \lim_R\int_J L_R(\beta)\,d\beta=|J\cap\mathcal Z| .
$$
即使临界温度单点无法在温度积分里看见，(1) 与 (4) 的逐点判别仍然成立。这里没有从温度积分收敛推出发散点集合连通。
