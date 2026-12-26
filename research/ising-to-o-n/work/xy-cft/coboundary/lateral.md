# 横向移一格物理单位的欧氏点

**研究推导，待复核。** 在三维最近邻自由 XY 的 $\beta_\chi$ 取[两端严格指数](../../non-gaussianity/recurrence/strict.md)的非高斯复返磁场。只用无接触项、质量累计的两端指数相同且在 $(0,1)$，不预设二点纯幂、高阶尺度律或有序阈值。下面把[正时间点的平均比较](signed.md)改成一个固定位置、一个固定截锥上的**一次实投影**。所需的标量上界仍须由模型给出。

## 只用二点定义基准

固定 $u=t+x_1,\ v=t-x_1,\ y=x_2$。取
$$
        F=\{0<u<1,\ v<-y^2/(1-u)\},\qquad
        \xi=e^{-H}\phi^1(t=0,x_1=0,y=1)\Omega .
$$
不将 $\xi$ 归一。$p_F$ 为全体支在 $F$ 的形式自伴局域磁词真空向量的实闭包上的正交投影。沿用[截锥质量谱](bessel.md#共同谱)的归一，即 $p>0,\ q=(m^2+k^2)/(4p)$，正频测度为 $dp\,dk\,d\rho(m)/p$，点场向量对应系数一乘正频指数。以下所有 $\mathcal K=L^2(d\rho)$ 范数只用该二点谱。

取[外函数边界及逆变换](trajectory.md#保留整条边界)中的 $g_\beta,h_\beta$。对 $r>0,y\in\mathbb R$ 写
$$
  \begin{aligned}
     z_r(y)&=1+(y-1)^2-i(r+y^2),\qquad \beta(p)=1/(4p),\\
     X(r,y)&=\sqrt{2/\pi}\Re\left[e^{-i\pi/4}\int_0^\infty
                      e^{-z_r(y)p}\, g_{\beta(p)}\,dp\right],\\
     Y(r,y)&=\sqrt{2/\pi}\Re\left[e^{-i\pi/4}\int_0^\infty
                      e^{-z_r(y)p}\, h_{\beta(p)}(rp)\,dp\right],\\
     L_\rho&=\int_{\mathbb R}dy\int_0^\infty
                     \big(\|X(r,y)\|^2-\|Y(r,y)\|^2\big)\,dr .
  \end{aligned}                                                       \tag{1}
$$
则
$$
       \boxed{\quad \|p_F\xi\|^2\ \ge\ L_\rho,\qquad
               \|p_F\xi\|^2\ \le\ L_\rho
                        \ \Longrightarrow\ \text{全场共形} .\quad}      \tag{2}
$$
因此该单点上界还迫使原二点为精确纯幂。整个读数按场的归一共同乘相同平方。左边只需上盖
$$
       2\Re\langle P\Omega,\xi\rangle-\|P\Omega\|^2
$$
对每个 $F$ 内有限自伴多项式词 $P$ 成立，不含任何对数模算子。

## 精确的非负差

在一次谱上 $\xi(p,k,m)=\exp[-p-(m^2+k^2)/(4p)+ik]$。对 $k$ 做高斯积分即得
$$
                   X(r,y)=\mathscr R\xi(r+y^2,y,\cdot) ,
$$
其中 $\mathscr R$ 为[实半轴变换](real.md)。因此 $X$ 平方可积。$Y$ 亦平方可积，确实由[余量范数 (2)](trajectory.md#保留整条边界)和 Minkowski 积分不等式，
$$
        \|Y\|_{L^2(dr\,dy;\mathcal K)}
             \ \lesssim\ \int_0^\infty e^{-p}p^{-3/4}
                                            U_{\beta(p)}^{1/2}\,dp
             \ <\infty .
$$
这里对 $r$ 换元给 $p^{-1/2}$，对 $y$ 的高斯给 $p^{-1/4}$。同一估计去掉 $p^{-1/4}$ 并将 $e^{-p}$ 换成 $e^{-cp}$，得几乎处处固定 $r$ 时，$p\mapsto h_{\beta(p)}(rp)$ 对每个 $c>0$ 都在该指数权下绝对可积。可先对正有理 $c$ 取共同零测例外。

记 $M_r=M([0,r])$。由[截锥谱窗 (1)](trajectory.md#保留整条边界)，
$$
            g_{\beta(p)}-h_{\beta(p)}(rp)\in\ker(1-M_r)
$$
对几乎处处 $(p,r)$ 成立，因为 $4\beta(p)rp=r$。故 $X-Y$ 落在同一核中。$\rho$ 不必有密度，由[实投影公式的普遍形式](bessel.md#支撑结论)，
$$
 \begin{aligned}
       \|p_F\xi\|^2
            &=\int dy\,dr\,\langle X,M_r X\rangle\\
            &= L_\rho+\int dy\,dr\,\langle Y,M_rY\rangle .             \tag{3}
 \end{aligned}
$$
两式都只积 $r>0$。第二式用 $1-M_r$ 作用在 $X$ 和 $Y$ 上相同，最后一项非负。

## 为什么选横向位置一

假定 (3) 最后一项为零。固定一个好 $r>0$，定义右半平面全纯函数
$$
        A(z)=\int_0^\infty e^{-zp} M_r^{1/2} h_{\beta(p)}(rp)\,dp .
$$
$M_r$ 保持实值，故 (3) 的取等给
$$
           \Re[e^{-i\pi/4}A(z_r(y))]=0
$$
对几乎每个 $y$ 成立，再由连续性得所有 $y$。曲线 $z_r(y)$ 是真正的抛物线。具体地，写 $z=x+iw$，则
$$
             x+w=2-r-2y,\qquad x=1+(x+w+r)^2/4.
$$
它围出开集 $x>1+(x+w+r)^2/4$，整个开集在 $x>1$，在其中趋于无穷远必有 $x\to\infty$。由绝对可积性，$A(z)$ 在此端一致趋于零。对每个实测试向量的配对，取乘 $e^{-i\pi/4}$ 后的实部，在 $x<L$ 内用调和最大值原理再送 $L\to\infty$，知该实部在整个开集恒零。故全纯配对为常数，仍由远端极限得常数为零。于是 $A$ 在右半平面恒零。

由 Laplace 唯一性，
$$
          M_r^{1/2}h_{\beta(p)}(rp)=0
                    \qquad\text{几乎处处 }(r,p).
$$
对几乎每个固定 $p$ 换 $r$ 的变量为 $rp$，得到[幺正轨道式 (3)](trajectory.md#精确余量)在该 $\beta(p)$ 上取等。由[单一高斯的取等结论](trajectory.md#为什么一枚高斯取等就足够)先得纯幂二点，再得共形。这证明 (2)。

若源在 $y=0$，这里只有一条射线，不围出上述开集。在二点已是纯幂时可用[割平面上的四次旋转](single.md#单个实部张满质量空间)；对当前一般质量谱，横向移开一点便可只用右半平面内的最大值原理。
