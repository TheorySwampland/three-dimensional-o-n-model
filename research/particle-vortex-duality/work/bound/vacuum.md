# 只需磁窗和平面费用相等的真空大偏差

**条件定理，研究推导待复核。** 三维零场最近邻自由 XY 在 $\beta_\chi$。假设[临界标准柱界和非零全格距磁极限](couple.md)，沿任一共同的磁流连续列，另假设
$$
                     I_{\rm mag}=I=G^*.                            \tag{1}
$$
$G$ 从[真空净流](../insertion/recover.md)恢复，$I_{\rm mag}$ 由[普通磁窗的两排大方阵](../thermal/planar.md)定义。若已知 $G$ 齐次，只需一非零面密度处的相等。可用[一次流在磁场内的投影取等及其磁场输入](../thermal/wall.md#结论与全格输入)经[荷扇区可见](../thermal/ladder.md)得到 (1)。**不需要单盒预测 (P)**、真实高荷点核、自由区域旋转或热形变。没有由裸标准柱界推出 (1)。

取有实际接触项的净流 $X$，$Y_L(F)=L^{-3}X(F(\cdot/L))$，$F$ 为任意实光滑紧支一形式。每次先取格距，再送 $L\to\infty$。有
$$
 \boxed{\begin{aligned}
   \lim_L L^{-3}\log\mathbb E\exp\{L^3Y_L(F)\}
      &=\inf_{\phi\in C_c^\infty}c_*\int|F+\nabla\phi|^3\\
      &=\max_{\substack{V\in L^{3/2}\\ \operatorname{div}V=0}}
           \left\{\int F\cdot V-\int I(V)\right\}.
 \end{aligned}}                                                     \tag{2}
$$
这里 $G(s)=c_*|s|^3$，$I(v)=\frac{2}{3\sqrt{3c_*}}|v|^{3/2}$，由 (1) 及磁场尺度协变可知。$Y_L$ 在弱及强缓增分布空间有速度 $L^3$ 的好大偏差原理，率为无散 $L^{3/2}$ 上的 $\int I(V)$，其余为无穷。以下处理真空，不对指定外荷表断言同样的收缩。

## 真空下盖只需一类测试

用 $Z_L(F),H(F)=\int G(|F|)$ 的[宏观单位](couple.md#宏观单位)。给定任一紧支、有限相容凸胞剖分上的分片常向量 $V$，要求分布散度为零，包括外边界。置 $A=\nabla I(V)$。证明存在光滑紧支 $F_h$ 使
$$
      F_h\longrightarrow A\ \text{于 }L^3,\qquad
      \liminf_{h\downarrow0}\liminf_L L^{-3}\log Z_L(F_h)\ge H(A).
                                                                    \tag{3}
$$
确实有了 (3)，对固定 $0<\theta<1$ 用对数凸性及[各向同性上界](../insertion/vector.md)，得
$$
 \theta\liminf_L L^{-3}\log Z_L(F)
      \ge H(A)-(1-\theta)H\big((A-\theta F)/(1-\theta)\big).
$$
在此取上界时略去梯度优化。除以 $\theta$ 送零，$H'(A)=V$，右端给 $\int F\cdot V-\int I(V)$。按[旋度稠密性和分片仿射插值](../thermal/finiteplate.md#多面体逼近)可达全部无散 $L^{3/2}$。与真空梯度上界合并，由[对偶和全大偏差](../thermal/flow.md#对偶和全大偏差)得 (2) 及所述拓扑的结论。该段只用压力公式、严格凸性和真空的指数紧性，不再用其文构造下盖的输入。

## 预留一份连通薄层

记所有胞面的并为 $\Sigma$，可加有限条线段使其连通，记扩大的紧集为 $S$。取 $0<h<1$，$K=\{\operatorname{dist}(x,S)\le h\}$，$U=\{\operatorname{dist}(x,S)<2h\}$。在胞内按固定等边长 $h$ 的坐标立方网格切去所有距 $S$ 小于 $4h$ 的网胞，在余下的非零网胞内将 $A$ 乘平滑截断，紧支于开胞，在距壁 $h^2$ 以上恒一。所得 $F_h$ 与 $U$ 满足[体窗消端 (2)](couple.md#宏观单位)的分离，且 $\|F_h-A\|_3\to0$，因为所有去掉部分总体积趋零。取 $\rho<h/30$，使用[对数权估计](coercive.md)的共同平移律 $\psi_L(t)\,dt$。

在该消端不等式中，只须证明
$$
          \liminf_{h\downarrow0}\liminf_L
                       L^{-3}\log B_L(F_h,U)\ge H(A).
                                                                    \tag{4}
$$
固定 $h$。取任意有限阶梯权 $a=e^{v+u},b=e^{v-u}$，可限于
$\log[R_{F_h}(a,b)R_0(a^{-1},b^{-1})]\le C_0L^3$，以 $C_0$ 足够大，用 $a=b=1$ 即可。第二因子至少一。

## 全部柱端只作同一次平移

给 $\eta<h/4$，按[开柱构造 (2)–(3)](calibrate.md#要得到的端点表)选 $\widehat A,\Pi_L$，有 $2k_L\le CL^2$ 个标签。记
$$
                 M=\int Z_L(P;\widehat A)\,d\Pi_L(P),\qquad
                 d\pi(P)=M^{-1} Z_L(P;\widehat A)\,d\Pi_L(P).
$$
这是端点位置上的概率。另记
$$
 \ell(P+t)=\sum_{p\in P}\big(v(p+t)+\operatorname{sgn}(p)u(p+t)\big),
 \qquad \widehat A_t(x)=\widehat A(x-t).
$$
当 $|t|\le\rho$ 时，所有标签及平移点都在 $K$ 内。在 $R_{F_h}(a,b)$ 中保留相应次数，按窗密度上界，有
$$
     R_{F_h}(a,b)\ge e^{-O_\eta(L^2\log L)}
          \int e^{\ell(P+t)} Z_L(P+t;F_h)\,d\Pi_L(P).
$$
这里不能按每个位置各自选择有利的平移。对同一 $t$，用普通带源净流的 Cauchy，第一份偏置 $F_h$ 并带权 $e^\ell$，第二份偏置 $2\widehat A_t-F_h$ 不带权。中间偏置由全格平移恰给 $M\,\pi$。再用 Jensen 即得
$$
 \begin{aligned}
  \log R_{F_h}(a,b)\ \ge\
     &2\log M-\log\int Z_L(P+t;2\widehat A_t-F_h)\,d\Pi_L(P)\\
     &+\int\ell(P+t)\,d\pi(P)-O_\eta(L^2\log L).                     \tag{5}
 \end{aligned}
$$
这些步骤可在原格正流上作，固定阶梯权先用有界连续权逼近，按磁位置的绝对连续性传递。

中间减掉的对数除以 $L^3$ 至多
$H(2\widehat A_t-F_h)+o(1)$，一致于 $|t|\le\rho$。确实用[不共享标签的上界 (4)](calibrate.md#不共享标签的合并)，所需[小正场](../current/adaptive.md#一份可任意复制的估计)可在包含全部支撑的固定立方内用，先固定 $h,\eta$，有共同 $C^2$ 界。又
$$
   \sup_{|t|\le\rho}\|2\widehat A_t-F_h-A\|_3
       \le 2\eta+2\sup_{|t|\le\rho}\|A(\cdot-t)-A\|_3+\|F_h-A\|_3 .
$$
所以该上盖随 $\eta,h$ 送零趋于 $H(A)$。

最后对 (5) 按同一 $\psi_L$ 平均。$v$ 的项由[对数权 (2)](coercive.md)至多损失 $C_hL^2\log L$。对反号变号的 $u$ 项，**每个**允许位置表满足
$$
       \partial P(K)=0,\qquad \|\partial P\|_{\mathrm{BL}^*}\le\eta
$$
因为 (2) 的端点几何中 $\operatorname{div}V=0$。所以
$$
   L^{-3}\left|\int \psi_L(t)\sum_{p\in P}
                           \operatorname{sgn}(p)u(p+t)\,dt\right|
                    = L^{-1}|\partial P(\psi_L*u)|\le C_h\eta.
$$
这就对取下确界的**所有**有限分割控制了误差，不需要从弱收敛推出点密度重合。用 $\liminf L^{-3}\log M\ge H(A)-\eta$，先送 $L$，再在固定 $h$ 下送 $\eta\downarrow0$，最后送 $h\downarrow0$，得到 (4)。由[体窗消端](couple.md)即得 (3)。
