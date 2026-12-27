# 变动一列荷源时异号二点的平方根

**研究推导，待复核。** 在[一元留数的两次用法](../frame/slope.md#一元留数的两次用法)中保留两枚不同的终点。沿场方向变化的异号二点，其导数恰是一个半正定三阶型上的交叉项。下面先在有限图求估计，再给出实场内的整行平方范数。

## 有限图

任意零场铁磁球面图，固定有限 $N\ge2$，采用[同号亏损](first.md#结论)的单实轴单位
$$
   z=(X+\mathrm iY)/\sqrt2,\quad
   L(p,q)=\log\langle e^{z_p+\bar z_q}\rangle,\quad
   K(g,w)=\langle X_g X_w\rangle .
$$
令 $f,g,w$ 为非负实窗。记 $S$ 为该处的两对型，
$$
   B(g)=S(g,g;f,f),\qquad m_w=S(f,f;f,w),
   \qquad D=B(f).
$$
以 $\Lambda_g$ 表 $y\mapsto\langle e^{y z_g+\bar z_f}\rangle$ 的最近根模倒数，无根时取零。置 $s=t^2/2$，记 $C_t,T_t$ 为真实场 $t X_f$ 下纵向协方差、横向二点，定义
$$
    J_s=(T_t+C_t)/2=L_{pq}(sf,f),\qquad
    R_s=(T_t-C_t)/2=-s L_{pp}(sf,f).
$$
等式由总荷配平给出。有
$$
  \boxed{\begin{aligned}
   \left|\sqrt{J_s(g,w)}-\sqrt{K(g,w)}\right|
           &\le s\sqrt{\Lambda_g m_w},\\
    0\le\Lambda_g&\le\min\{K(g,f),\sqrt{B(g)}\},\\
    0\preceq R_s&\preceq J_s,\qquad R_s(g,g)\le s B(g).
  \end{aligned}}                                                     \tag{1}
$$
$J_s$ 和 $R_s$ 还逐项非负。首式可以交换 $g,w$ 后取较小者。所有结论均允许固定窗先取热力学极限。

为证，按[一列源的曲率](../harmonic/plane.md#一列源的曲率变化)，
$$
          A_w(s)=-L_{pp q_w}(sf,f)\succeq0 .
$$
在[两荷多项式逼近](../../continuity/cone-source.md#两个独立荷源及定向作用)上，函数 $y\mapsto L_{q_w}(sf+y g,f)$ 关于上半平面虚部非负，理由见[两种符号的留数](../frame/slope.md#一元留数的两次用法)。其非常数部分可写成
$$
                a y-\sum_l\frac{c_l}{y+1/\lambda_l},
                        \qquad a,c_l\ge0,\quad\lambda_l>0 .
$$
这里 $\lambda_l$ 是相应配分的倒根模。由[随正源增大的单调性](../frame/slope.md#保留最大倒根)，每个 $\lambda_l$ 都不超过同一逼近在 $s=0$ 的最大倒根模。因此在零点取一、二阶导数，过逼近极限，有
$$
        J_s(g,w)\ge0,\qquad
          A_w(s)(g,g)\le 2\Lambda_g J_s(g,w).
$$
若 $g=f$，也可直接从 $s=0$ 的留数读 $s$ 处的二阶导数，得到
$$
         A_w(s)(f,f)\le A_w(0)(f,f)=2m_w .
$$
最后等号用 $-L_{pp}(0,q)(f,f)=S(f,f;q,q)$。由此
$$
      |\partial_s J_s(g,w)|
          =|A_w(s)(f,g)|\le2\sqrt{\Lambda_g m_w J_s(g,w)}.
$$
在平方根内先加小正数作积分即得首式。第二式用 $s=0$ 时全部倒根的一次和、平方和分别趋于 $K(g,f),B(g)$。第三式由[同号的矩阵公式 (7)–(8)](first.md#虚场下改看两种荷)及 $C_t\succeq0$。$R_s$ 逐项非负由[同号源的符号](../spur/field.md#一侧荷源)。以上对数导数仅在正源上取值，逼近及极限时配分严格为正，倒根上界可按最近零点收敛取极限。

## 每一行的平方积分

取三维最近邻零场球面模型，固定有限整数 $N\ge3$，在偶周期磁化率端点先取同温周期热力学极限。假设 W，沿 $1<\rho<3/2$ 的可积二荷纪录。按[真实格点的费用](fourier.md#结论)取单轴磁列、协方差 $K$ 和常数盒窗或主特征窗 $f$，$K(f,f)=1$。写
$$
      h_i=(Kf)_i\asymp f_i\asymp n^{-1/2},\quad
      \mu_i=f_i h_i,\quad k_{ij}=K_{ij}/(h_i h_j),\qquad
                  j_{ij}=(J_s)_{ij}/(h_i h_j).
$$
选 $2<p<3/\rho$，则 $k$ 逐行按 $\mu$ 有一致 $p$ 次矩。置 $H=sD^{3/4}$。有
$$
  \boxed{\quad
       \sup_i\left(\sum_j\mu_j|j_{ij}-k_{ij}|^2\right)^{1/2}
                \lesssim H+H^2\sqrt{\log(2/D)} .
         \quad}                                                     \tag{2}
$$

事实上任取 $E$ 且 $\mu(E)=u$，令 $g=f\mathbf1_E$。因 $S(\cdot,\cdot;f,f)$ 逐项非负，且由[逐点四阶费用 (1)](fourier.md#结论)有 $m_{e_i}\lesssim D h_i$，
$$
               B(g)\le m_g\lesssim D u,\qquad
                   \Lambda_g\lesssim\min\{u,\sqrt{D u}\}.
$$
在 (1) 以 $w=e_i$ 代入并除以 $\sqrt{h_i}$，将平方根之差还原为原量之差，使用 $\int_E k_{ij}\,d\mu(j)\lesssim u^{1-1/p}$，即得
$$
    \int_E |j_{ij}-k_{ij}|\,d\mu(j)
              \lesssim H u^{3/4-1/(2p)}
                          +H^2\min\{D^{-1/2}u,\sqrt u\}.
$$
这里对差的正部及负部分别选集，故左边可带绝对值。对每行按大小降序排列，排在质量坐标 $u$ 处的值至多为右边除以 $u$，因为可取包含整枚末尾原子的前缀，且比值不增。首项平方可积，由 $p>2$；次项在 $u=D$ 分开积分即得 (2)。

## 全部颜色及中心矩

同一实场下，令 $\Sigma_t$ 为所有位置、颜色的协方差，$Y$ 在这里恢复为全色磁列，$X=Y-\langle Y\rangle_t$，$Y^{\rm G}$ 为协方差 $K\otimes I_N$ 的中心高斯。设
$$
       H+H^2\sqrt{\log(2/D)}\longrightarrow0 .
$$
则有固定 $\alpha,r>0$ 使
$$
 \boxed{\begin{aligned}
      \|\Sigma_t-K\otimes I_N\|_{\rm HS}
         &\lesssim H+H^2\sqrt{\log(2/D)}+(s D)^\alpha ,\\
    \sum_{k\ge2}\frac{r^k}{k!}
       \left\|\langle X^{\otimes k}\rangle_t
           -\mathbb E[(Y^{\rm G})^{\otimes k}]\right\|_{\rm HS}^2
                   &\longrightarrow0,\\
      \|\langle Y\rangle_t-t h\otimes e_1\|_2
                   &\lesssim |t|^3 D .
 \end{aligned}}                                                      \tag{3}
$$
特别对任意固定 $\epsilon>0$，首行在 $|t|\le D^{-3/8+\epsilon}$ 有幂小量。若 $|t|=o(D^{-1/3})$ 则第二行也允许按线性预报 $t h\otimes e_1$ 居中。

记 $A=\|R_s\|_{\rm HS}$。由 (1) 有
$$
    A^2\le\operatorname{tr}R_s J_s
      \le A\|J_s-K\|_{\rm HS}+\operatorname{tr}R_s K .
$$
$R_s$ 逐项非负且 $R_s(f,f)\le s D$。将它的密度 $(R_s)_{ij}/(h_i h_j)$ 在 $\mu^2$ 下的一次范数与平方范数插值，和 $k$ 用 Hölder，得
$$
          \operatorname{tr}R_s K
                   \lesssim (sD)^{1-2/p} A^{2/p}.
$$
这里用 $f_i/h_i$ 有正的统一上下界。故 $\alpha=(p-2)/(2p-2)$ 可用，结合 (2) 及 $T_t,C_t=J_s\pm R_s$ 给首行。

在 $t=o(D^{-1/2})$ 上，[同轴实场的体窗累积量 (1)](../continuation/response/ising.md#单层与实场)给任意固定阶有界体窗的高斯中心矩收敛。常数窗的情形同样适用，因为该处行列式证明中只用各体窗受 $C f$ 支配和 $f$ 的四阶亏损，不用特征方程。现在首行给全部颜色二点的平方和收敛。由[两份真实中心列的重叠](deep.md#高阶张量)即得次行，包括小指数矩下的求和。最后一行用[单腿根测度](../../../../phase-diagram/work/fieldpower/pole.md#窗的比较)，逐点均值误差至多 $C |t|^3 m_{e_i}$，再用上述逐点四阶费用。换中心对小指数矩的影响按[确定偏移](beyond.md#高阶及均值)处理。
