# 旋度势的一份双余弦恒等式

**条件定理，研究推导待复核。** 沿用[球面上传播的谱和](../pairsector/wave.md)，尤其取 $B=0$。本文将开片上的等式化为两份普通余弦，保持开片方向并包括两条坐标轴。所得到的补项只含相邻两份偶自旋。没有预设正弦或余弦和在开片外为一份普通函数。

## 结论

设 $a=\cos \tau,\ c=\sin y$，$\tau,y$ 均从零附近起算。记
$$
 \begin{gathered}
   \nu_d=d-\tfrac32,\qquad k_j=j+\tfrac12,\qquad
   m_d=P_{d-2}''(1)=\frac{(d-3)(d-2)(d-1)d}8,\qquad
   p_j=P_j''(0),\\
   W_j=\sum_d w_{dj} C_d,\qquad U_j=\sum_{\ell\ge j}W_\ell .
 \end{gathered}
$$
$P_\nu$ 为 $P_\nu(1)=1$ 的正规 Legendre 解。$j,\ell$ 只取至少二的偶数。$w_{dj}=A_{dj}/N_{dj}$，$C_d$ 的归一同[轴上的 Poisson 方程](../pairsector/slope.md#满足的方程)，均为实数，$\sum_{d,j}|w_{dj}|C_d<\infty$。则在
$$
                          |\tau|+|y|<\pi/2
$$
上有分布恒等式
$$
 \boxed{\begin{aligned}
   &\sum_{d,j}w_{dj}C_d m_d p_j\,
                         \cos(\nu_d\tau)\cos(k_j y)\\
   &=\sum_{j\ge4} U_j
       \big[ m_j p_j\cos(k_{j-2}\tau)\cos(k_j y)
              -m_{j+2} p_{j-2}\cos(k_j\tau)\cos(k_{j-2}y)\big].
 \end{aligned}}                                                     \tag{1}
$$
右侧的径向频率减角频率恰为 $-2,2$。左侧则有
$\nu_d-k_j=d-j-2\ge -1+\varepsilon$，其中 $\varepsilon>0$ 由[统一余量](period.md#两个统一余量)给出。因此频差 $-2$ 的系数 $U_j$ 与左侧全部谱严格隔开。等式只在上述开菱形成立，不能据此直接比较全平面上的谱质量。

## 球面平均只留下相邻项

令 $T(c)=1-c^2$、$Y_j(c)=P_j''(c)$、$K_j^2=(j-1)j(j+1)(j+2)$。$Y_j$ 在 $T^2 dc$ 中正交，范数平方为 $2K_j^2/(2j+1)$。先化简[球面平均 (2)](../pairsector/wave.md#旋度势的实轴数据决定一片角区间上的谱和)。其中
$$
                   h(c)=4T(c)\sum_j W_j Y_j(c)
$$
在普通二阶范数中收敛，由[端点上界 (6)](../pairsector/slope.md#到轴的两个估计)得到。把 $h^{(4)}$ 向整个球面作一份分布延拓，对轴对称光滑测试 $\varphi$ 取 $\int h(T^2\varphi)^{(4)}dc$，球面测度略去共同常数。一般测试先沿稳定轴的群取平均即可。不同延拓在开片内给同一个球面平均，因为相应的测地球不遇两极。

由 Legendre 方程有 $(T^2 Y_\ell)''=K_\ell^2 P_\ell$，并且
$$
                \int_{-1}^1 T Y_j Y_\ell\,dc
                                      =\frac12 K_{\min(j,\ell)}^2 .
$$
确实在 $j\ge\ell$ 时将 $P_j''$ 的两次导数移到 $T P_\ell''$ 上，内部因剩下次数小于 $j$ 而为零，边项为 $4P_\ell''(1)$。于是 $h^{(4)}$ 的 $Y_\ell$ 系数是
$$
            (2\ell+1) M_\ell,\qquad
              M_\ell=\sum_j W_j K_{\min(j,\ell)}^2 .
$$
平均半径为 $\tau$ 的球面平均在 $Y_\ell(c)$ 上乘 $Y_\ell(a)/Y_\ell(1)$。例如将球面 Laplace 算子置于角平均内，所得径向方程在 $\tau=0$ 的取值为一且正规，故给该乘子。因 $Y_\ell(1)=K_\ell^2/8$，[传播式](../pairsector/wave.md#沿球面传播)的右端乘 $a^2-c^2$ 正是
$$
     (a^2-c^2)
       \sum_{\ell\ge2}\frac{(2\ell+1)M_\ell}{4K_\ell^2}
                                     Y_\ell(a)Y_\ell(c).
$$
上述展开在分布意义合法，光滑角测试的系数可对球面 Laplace 算子反复分部积分取得任意次衰减。

在 $c^2Y_\ell$ 中，$Y_{\ell+2}$ 的系数为
$r_\ell=\ell(\ell-1)/[(2\ell+1)(2\ell+3)]$，由最高次幂比较得到。其余只含 $Y_\ell,Y_{\ell-2}$，按正交性及次数即可。反向系数由自伴性确定。因此 $Y_{\ell+2}(a)Y_\ell(c)$ 的系数为
$$
     \frac{r_\ell(2\ell+1)}{4K_\ell^2}(M_\ell-M_{\ell+2})
                       =- U_{\ell+2} ,
$$
因为 $K_{\ell+2}^2-K_\ell^2=4(2\ell+3)(\ell+1)(\ell+2)$。对换两向给相反号，同级全消。于是对 $0<\tau<\pi/2-|y|$，
$$
 \begin{aligned}
   \sum_{d,j}w_{dj}C_d P_{d-2}''(a) Y_j(c)
        =\sum_{j\ge4} U_j
                   [Y_{j-2}(a)Y_j(c)-Y_j(a)Y_{j-2}(c)] .
 \end{aligned}                                                       \tag{2}
$$
下面的两次反解均从靠近零处使用该等式。

## 从径向角零点反解

有积分公式
$$
 P_{d-2}''(\cos\tau)
      =\frac{32\sqrt2\,m_d}{3\pi(\sin\tau)^4}
           \int_0^\tau (\cos s-\cos\tau)^{3/2}
                                      \cos(\nu_d s)\,ds .           \tag{3}
$$
给出直接核对。令 $x=1-\cos\tau,\ z=1-\cos s$。正规函数
$$
      g(z)=\frac{\cos(\nu_d\arccos(1-z))}{\sqrt{1-z/2}}
$$
在零点值为一。把 $\cos(\nu_d s)$ 的方程写到 $z$ 上，或直接微分，得到
$$
    g(z)=\sum_{n\ge0}
        \frac{(1/2-\nu_d)_n(1/2+\nu_d)_n}
                   {n!(1/2)_n}(z/2)^n .
$$
(3) 的积分为 $\int_0^x(x-z)^{3/2}z^{-1/2}g(z)dz/\sqrt2$。按 Beta 积分并用 $\sin^4\tau=4x^2(1-x/2)^2$，右端除以 $m_d$ 为
$$
     (1-x/2)^{-2}\sum_{n\ge0}
          \frac{(1/2-\nu_d)_n(1/2+\nu_d)_n}
                    {n!(3)_n}(x/2)^n .
$$
由系数比，乘上前因子后满足
$(1-a^2)Y''-6aY'+((d-2)(d-1)-6)Y=0$，$a=1-x$，在一处正规且值为一。即得 (3)。对整数角项 $Y_j(a)$ 则取 $d=j+2$。

取闭矩形 $|\tau|\le b,\ |y|\le b'$，其中 $b+b'<\pi/2$，实际测试取在其内部。将 (2) 两侧径向项先形式替为 (3) 内的 $m_d\cos(\nu_d s)$ 或 $m_{j+2}\cos(k_j s)$，作差得关于 $s$ 偶的分布 $\mathcal B(s,y)$。此分布确实存在，因光滑紧支测试的 Fourier 变换在径向角上快速下降，$Y_j$ 及所用系数只有多项式增长，$d\ge j+1$，并可用 $\sum |w_{dj}|C_d<\infty$。对 $s$ 从两侧经 $s\mapsto x=1-\cos s$ 推前并乘 $1/2$，记所得分布为 $B(x,y)$。只在 $x<1-\cos b$ 讨论，$B$ 支于 $x\ge0$。

(3) 表示将 $B$ 在第一个变量同 $x_+^{3/2}$ 卷积，结果为 (2) 的差乘 $3\pi(\sin\tau)^4/(32\sqrt2)$，并按 $x$ 作为普通函数变量。这里没有 $x=0$ 的额外项。确实逐个求和时，[径向乘子界 (4)–(5)](../pairsector/wave.md#径向因子到虚轴)给
$$
         |(\sin\tau)^4 P_{d-2}''(\cos\tau)|
                                  \lesssim (1+d |\tau|)^{3/2}.
$$
乘 $C_d|w_{dj}|$ 后，按[同一节的角二阶范数估计](../pairsector/wave.md#径向因子到虚轴)，整个左边级数在闭段 $0\le\tau\le b$ 内按角二阶范数一致收敛。另一侧按角测试后由任意次频率衰减一致收敛。故逐项公式的分布极限就是该普通 $x$ 积分，不留支于零的分布。

由 (2)，卷积结果为零。再卷积 $x_+^{-1/2}$ 得常数倍 $x_+^2*B=0$，微分三次即 $B=0$。所用卷积都支于非负方向，因而不会要求更大的矩形。任一靠近零的光滑偶测试都可写成 $\psi(1-\cos s)$，由偶函数在零点的 Taylor 展开及光滑半轴延拓得到。故 $\mathcal B=0$ 也包括 $s=0$，这一步可以排除单独在零处的接触项。

## 从赤道反解

最后将 (2) 的 $Y_j(c)$ 换成 $p_j\cos(k_j y)$。此时径向项已是余弦。为说明反解的方向，令
$$
      g_j(y)=(\cos y)^{5/2} Y_j(\sin y),\qquad
      V(y)=15/(4\cos^2 y).
$$
由角方程得 $g_j''+k_j^2 g_j=V g_j$，$g_j(0)=p_j,\ g_j'(0)=0$。存在与 $j$ 无关的核 $H$ 使
$$
        g_j(y)=p_j\left[
             \cos(k_j y)+\int_0^y H(y,t)\cos(k_j t)\,dt\right]
                                                                    \tag{4}
$$
在 $|y|\le b'$ 成立。给出构造。先在 $0\le y\le b',\ |t|\le y$ 取 $G$ 满足
$$
 G_{yy}-G_{tt}=V(y)G,\qquad
        G(y,y)=\tfrac12\int_0^y V(s)ds,\qquad G(y,-y)=0 .
$$
令 $p=(y+t)/2,\ q_0=(y-t)/2$，则只需在三角形内解
$$
  G(p+q_0,p-q_0)=
       \tfrac12\int_0^p V(s)ds+
            \int_0^p\!\!\int_0^{q_0}
                     V(v+w)G(v+w,v-w)\,dw\,dv .
$$
连续迭代的第 $n$ 项有 $C^{n+1}(p q_0)^n/(n!)^2$ 上界，由式子再逐阶微分即得光滑。取 $H(y,t)=G(y,t)+G(y,-t)$。将 $\int_{-y}^y G(y,t)\cos(k_j t)dt$ 微分两次，用上述方程并对 $t$ 分部积分，两条边合计给 $V(y)\cos(k_j y)$，故得 (4)。因 $V$ 偶，在负向三角形仍用同一积分式定义，$G(-y,-t)=-G(y,t)$，于是在 (4) 中 $H$ 对 $y$ 奇、对 $t$ 偶。

乘 $(\cos y)^{5/2}$ 后，已得的恒等式就是对所求双余弦式作用 (4) 的 Volterra 算子。可先把径向变量同任意紧支光滑测试配对，频率 $\nu_d\ge j-1/2$ 保证所余的每个角级数都按任意次导数收敛，故无需在角变量上反演分布。若连续函数 $v$ 满足 $v(y)+\int_0^y H(y,t)v(t)dt=0$，由反复代入的阶乘上界得 $v=0$，正、负半轴皆然。于是 (1) 在每个这样的矩形内成立。合并全部矩形即可。
