# 在单轴二荷判别式中加入两枚纵向磁腿

**研究推导，待复核。** 采用[单轴 Walsh 变换](walsh.md)的三维零场最近邻球面、偶周期磁化率端点 $\beta_*$、原温度周期热力学极限、W、固定有限整数 $N\ge3$ 与 $3/2<\rho<2$ 宽二荷纪录上的共同分离子列。对[零面偶指标](even.md)取极限。这里不用整核饱和。

## 记号

令 $e$ 是纵轴，$j$ 是任一正交横轴。$X=\sqrt{2/g_R}\,s^e,\ Y=\sqrt{2/g_R}\,s^j$。固定严格正侧一点 $x$，记
$$
 D=\frac{(s_x^e)^2-(s_x^j)^2}{b_R},\qquad
 T=\frac{2s_x^e s_x^j}{b_R},\qquad
        m=\nu Y_x,\quad d=\nu D,\quad Q=d+\tfrac\alpha2m^2 .
$$
$f,g$ 为非负光滑磁窗。可在零层用 $R^{-2}$ 倍计数，也可在开正侧用 $R^{-3}$ 倍计数，支撑与 $x$ 有正间隙。写
$$
 \begin{aligned}
  L_f&=\nu X_f X_x,\qquad \Delta_f=\nu X_f T-\alpha m L_f,\\
  A&=\nu X_f X_g,\qquad
                 U=\nu X_f X_g D+\tfrac\alpha2 m^2 A .
 \end{aligned}
$$
以下各式在这些读数的任一共同分布聚点上成立，仍用同一记号。可以同时取可数多组窗。一次项 $L_f$ 和 $A$ 非负，$Q\ge0$ 见[单组卫星](../blocktilt/reservoir.md#只放一组卫星)。$U$ 保留两枚纵磁腿，未除以可能为零的 $A$。

## 两个实参数

对任意实数 $s,t$，有
$$
 \boxed{\qquad
 (1-st A)(Q-st U-s\Delta_f-t\Delta_g)
                  +\frac{\alpha}2(sL_f+tL_g)^2\ge0 .
 \qquad}                                                           \tag{1}
$$
特别地，
$$
 \boxed{\begin{aligned}
     &|\Delta_f|\le \sqrt{2\alpha Q}\ L_f,\qquad U\ge0,\\
     & A\Delta_f^2\le 2\alpha L_f^2 U,\\
     &\left|\sqrt U-\sqrt{A Q}\right|\le\sqrt{2\alpha L_fL_g},\\
     &|\Delta_f L_g-\Delta_g L_f|
                      \le 2\sqrt{Q U L_f L_g}.
 \end{aligned}}                                                     \tag{2}
$$
下面也处理 $A=0$。第一行给任意纵向磁窗和单点混色二荷的有号响应一个正测度上界，右边的系数与窗无关。第二行则允许另选任意非负窗 $g$，只改变右边相对于 $A$ 的价格。

### 反射预测

先说明在共同聚点中可以使用
$$
                          \nu X_f X_g Y_x=A m .                     \tag{3}
$$
对 $Y_x$ 换成正侧小概率窗时，这是[带纵向腿的横向预测 (2)](even.md#横向条件律)。其中的证明对零层纵向窗同样适用。事实上 $X_f X_g$ 在零层对应两次非负 Walsh 翻转，任意非负横向读数的插入仍有非负投影。左右两份都乘这一项的反射矩允许零层碰撞，纯磁窗计算中按普通实磁配对逐边求和，面内奇性至多 $|u-v|^{-\rho}$，$\rho<2$。所以两份插入后横向样本的高斯极限仍由纵横独立给出。把 $Y_x$ 换回点值只用反射平方，两半边的 $x$ 与磁窗保持正距。固定磁窗的二阶上界可先取光滑体积窗逼近零层，或直接用上述配对界。因而 (3) 在依概率的逼近下成立。

含 $D,T$ 的各读数也有一致二阶界。所需反射矩每侧至多一枚二荷，磁窗与两处二荷均有正距。按[逐腿权的归纳](../../large-charge/tensorhardy.md#从标签交换到逐腿权)和[初图的分离估计](../twoplane/envelope.md#分离多点)，或对磁窗内碰撞先作下述处理。将实轴磁腿在 $e,j$ 平面写成正负复腿，$D,T$ 写成正负双荷。二荷各付 $C b_R$，普通腿的最近距代价在磁单位至多 $C(r\vee R^{-1})^{-\rho/2}$，由[普通增长 (1)](../twoplane/regular.md#结论)与[短表逐腿式](../../../../phase-diagram/work/targetclock/chart.md#由短表到长表)得到。最近邻有向图逐叶求和，二圈至多 $r^{-\rho}$，连零层内也可积。去掉碰撞后即为分离磁链。这也证明本页读数紧，乘 $m$ 或 $m^2$ 时至少保持依概率紧性。

### 保留两个相位

写 $P=(X+\mathrm iY)/\sqrt2$，$B=D+\mathrm i T$。在 $x$ 周围距离 $\epsilon$ 的球面放 $n$ 枚互异的反号卫星，取
$$
       \nu\left[
          B\prod_{l=1}^n
             \left(1+\frac{\mathrm i u\bar P(x_l)}{nG(\epsilon)}\right)
               (1+\mathrm i s X_f)(1+\mathrm i t X_g)\right].
$$
对每个实 $s,t$，关于 $u$ 为实根实多项式或零。两枚额外因子由[单轴实锥](walsh.md#每个偶指标上的实根性)的两次独立一次截取产生，再退到纯虚参数。即使 $s,t$ 异号也可使用。纵向反号给实系数。

依次取柱宽、格距、$\epsilon\downarrow0$、$n\to\infty$。按[同一单组的反射平方](../blocktilt/reservoir.md#只放一组卫星)，卫星乘原二荷可逐系数替换成
$$
                         B+2\mathrm i\alpha uP(x)-\alpha u^2 .
$$
多出的普通腿离本组有正距，不抵消卫星的 $G(\epsilon)$，窗内碰撞已由上一节处理。故对聚点仍有实根性。先取有理 $s,t$，最后用连续性。由于纵向奇项为零，记 $l=sL_f+tL_g$，用 (3) 得二次式的三项为
$$
 -\alpha(1-stA)u^2
     -\sqrt2\alpha[(1-stA)m+l]u
       +d-st\,\nu X_fX_g D-s\,\nu X_fT-t\,\nu X_gT .
$$
判别式非负。代入 $Q,U,\Delta$ 后，含 $m$ 的项全部抵消，得到 (1)。最高项消失时仍然成立。

### 导出分项式

先取 $t=0$，即得第一行的绝对值界。固定 $t$，取 $s$ 的二次项系数，得到 $A U t^2+A\Delta_f t+\alpha L_f^2/2\ge0$，故 $A>0$ 时有 $U\ge0$ 和第二行。将 $s,t$ 同时变号的两式平均，在 $st=u>0$ 固定时取 $(sL_f+tL_g)^2$ 的下确界 $4uL_fL_g$，得
$$
         Q+u^2 A U-u(U+A Q-2\alpha L_fL_g)\ge0 .
$$
比较中项与两端项，正给第三行。若 $A=0$，此式仍给 $U\le2\alpha L_fL_g$，取 $st<0$ 并把平方压到零得 $U\ge0$。最后当 $L_f,L_g>0$ 时，取 $s=r L_g,t=-r L_f$，(1) 中的平方为零，余下二次式对实 $r$ 非负给末行。任一 $L$ 为零时用首行即可。

## 窗的共同支配

以零层为例。$L_f$ 对非负窗是非负线性的，均值在极限为 $\int f(z)G(x-(0,z))\,dz$。取固定紧集及一张在其上大于一的罩窗，在包含罩窗的可数稠密窗族上同时取限，由正性和首行把 $L$ 与 $\Delta$ 延成局部有限测度。于是逐份有
$$
                         |d\Delta|\le\sqrt{2\alpha Q}\ dL .
$$
选横向单位向量的可数稠密集也可同时使用。$Q$ 关于横向方向按[留轴矩阵](../blocktilt/reservoir.md#结论)延成二次型，$\Delta$ 对方向线性，故有相应的矩阵界。没有由共同支配推出 $d\Delta=0$。
