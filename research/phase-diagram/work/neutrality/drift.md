# 保留箭净流的谱与正场刚度中的高频项

**研究推导，待复核。** 三维最近邻铁磁 $O(N)$，$N\ge3$，取 $0<h\le1$ 的齐次场 $hX$，$Y,Z$ 是另外两根正交轴。记
$$
 T(x)=\langle Y_0Y_x\rangle,\quad M=\langle X_0\rangle,\quad
 \chi=M/h,\quad \rho(h)=\tfrac12 h^2\sum_x x_1^2 T(x)=h M\xi^2 .
$$
采用[有向格林核](../thermal/laguerre.md#点时间与余圈)的图。在该页的去圈记录中，写 $a_{ij}^*$ 为从 $i$ 指向 $j$ 的箭数参数，$\tau_i$ 为点时间乘三轴投影半径，$b_i^*=2h\tau_i$。令
$$
                d_{ij}=a_{ij}^*-a_{ji}^*,\qquad
                d_\alpha(x)=d_{x,x+e_\alpha}.
$$
由于相反方向的对称重数相消，这也是求和以前实际保留箭的净流。它在每点的散度为零。

## 两个估计

在任意有限图、任意实边表 $b$ 上，
$$
    \boxed{\qquad
        \mathbb E\left|\sum_e b_e d_e\right|^2
                    \le 4 P_{ZY}(b),
    \qquad}                                                       \tag{1}
$$
其中 $P_{ZY}$ 是[完全横向的角流曲率](../disorder/slice.md#两个转动的差)，即只在 $Z,Y$ 平面扭转物理键的负对数配分二次型。$b$ 只在每条无向边的一个参考方向上求和。$d$ 的随机性来自保留图，$P_{ZY}$ 完全由真实自旋计算。

对三维齐次模型，给定 $n\ge2$，下文定义一个只用频率 $|k|>1/n$ 的配对 $\mathcal H_n$，有
$$
   \boxed{\qquad
      |\mathcal H_n-2\rho(h)|
        \ \lesssim\
       \sqrt{M\rho(h)}+
         \sqrt{\frac{\rho(h)}{h n^5}
                   \sum_x(1+|x|)^2 T(x)^2}
        \ \lesssim\
       \sqrt{M\rho(h)}+\sqrt{\frac{\rho(h)\chi^{3/2}}{h n^5}} .
   \qquad}                                                       \tag{2}
$$
可以用任一聚点定义 $\mathcal H_n$。若 $\beta\in\mathcal D_N$ 且沿一列 $h\downarrow0$ 有 $\xi=\chi^{1-o(1)}$，则对任何固定 $\epsilon>0$，取 $n=\chi^{4/5+\epsilon}$ 就有 $\mathcal H_n=(2+o(1))\rho(h)$。因为[弱场下界](../disorder/average.md)给 $M\gtrsim\chi^{-5/6}$，而 $\rho(h)=M^2\xi^2/\chi$。这将[有向调和延拓](../thermal/route.md#有序长波上的限制)中可能带来大系数的项限制到较高频率。尚未估出该配对本身。

## 闭圈的独立符号

先给定 $X,Y,Z$ 三轴以外的坐标，余下是[自旋量图](../thermal/spinor.md#两种颜色和一枚箭的记号)，三轴投影长度记为 $r_i$。对 $ZY$ 平面的转动，自旋量变换为
$\operatorname{diag}(e^{\mathrm i t b_e/2},e^{-\mathrm i t b_e/2})$，或其逆，取决于统一定向。故在每个标号边副本中，沿参考方向的箭以半角乘颜色符号，逆向箭反号。所有开迹的颜色为正，闭圈 $\ell$ 各自有独立公平符号 $\varepsilon_\ell$。写 $Q_\ell(b)$ 为沿此有向圈的线积分。于是
$$
       4P_{ZY}(b)=\mathbb E\left|\sum_e b_e d_e\right|^2
                     +\mathbb E\sum_{\ell\ {\rm 闭}}|Q_\ell(b)|^2 .
$$
真实曲率无一阶均值项，由 $Y$ 反号可见。这里没有把不同闭圈的**几何方向**看作独立。平均掉未选内轴及所有记录即得 (1)，并可分实虚两部分使用复测试。

## 不按点时间改权的终点

在活动点上令
$$
          L_{ii}=b_i^*+\sum_j a_{ij}^*,\qquad
          L_{ij}=-a_{ij}^*\quad(i\ne j),\qquad
          B=\operatorname{diag}(b_i^*),\qquad
          Q=L^{-1}B.
$$
$Q$ 是去圈记录下的有向树终点概率矩阵，非活动点补零。对有界度和有界强度有
$$
                      \mathbb E Q_{ij}\lesssim h T(i,j).            \tag{3}
$$
这是[指定终点的两点时间](../thermal/target.md#精确的指定终点公式)在此所需的上界。说明如何保留其它内轴。由[终点恒等式](../thermal/forest.md#树的根与相互作用)，对任意有界非负函数 $F$，
$$
       \mathbb E [\tau_i Q_{ij}F(\tau_i,r_i)]
          =h\left\langle Y_i Y_j
                  F((r_i+X_i)/2,r_i)\right\rangle .                \tag{4}
$$
事实上先给定三轴以外的坐标，三轴内取单位球面方向，点场为 $h r_k$，边强为 $\beta r_k r_l$。对该模型用三分量的两点时间恒等式，再把首端乘 $r_i$，即得 (4)，包括 $i=j$。

将 $F$ 单调增至第一变量的倒数，右侧可先保留除 $Y$ 符号外的坐标，符号图为铁磁 Ising，故是正测度。$i=j$ 时用 $Y_i^2\le 2(r_i+X_i)$ 及 $T(i,i)$ 的单点下界即可。$i\ne j$ 时，固定 $i$ 外各点除 $Y$ 符号外的坐标。$i$ 处不含 $Y_i$ 的场因子在两个正常数间。把含 $Y_i$ 的场因子按普通边展开，各项系数非负，$Y_j$ 的符号与余图各 $Y$ 符号的乘积平均非负。只有 $Y_i$ 的总指数为正偶数的项保留。略去有界因子后，若指数为 $2l$，则
$$
   \int\frac{2Y^{2l}}{r+X}\,d\sigma
       \le 4\int Y^{2l-2}\,d\sigma
       = 4\frac{N+2l-2}{2l-1}\int Y^{2l}\,d\sigma
       \le 4 N\int Y^{2l}\,d\sigma .
$$
用同一展开比较回未加 $F$ 的分子，便得 (3)。

## 调和延拓和频率分割

先取边长为偶数 $L_0$ 的周期立方盒，体积 $V$。取 $k=2\pi/L_0$，$s=2\sin(k/2)$，$f_x=e^{\mathrm i kx_1}$。置 $u=Q f$，非活动处改取 $u_x=f_x$，定义
$$
     w_x=\bar f_x(u_x-f_x)/s,\qquad
     v_x=\bar f_x(A f)_x/s,\qquad A=(L-L^{\mathsf T})/2 ,
$$
$A$ 在非活动点补零。以 $S_0=(L+L^{\mathsf T})/2-B$ 表示对称边能。
由 Jensen 和 (3)，
$$
      V^{-1}\mathbb E\|w\|_2^2
                  \lesssim h\sum_x |x_1|^2 T_{L_0}(x).             \tag{5}
$$
右端用最短代表。固定正场后送体积极限，得到 $C\rho(h)/h$ 上界。另一方面
$$
 \begin{aligned}
   D&=\operatorname{Re}\langle f,B(f-u)\rangle
             =\operatorname{Re}\langle f,(S_0+A)u\rangle\\
     &=\langle u,S_0u\rangle+\langle u-f,B(u-f)\rangle .
 \end{aligned}
$$
按[实际核的有向能量式 (3)](../thermal/laguerre.md#结论)，
$$
          \lim_{L_0\to\infty}\frac{\mathbb E D}{V s^2}
                       =\lim_{L_0\to\infty}
                         \frac{h^2}{s^2}\sum_x
                       |1-e^{\mathrm i kx_1}|^2 T_{L_0}(x)
                       =2\rho(h).
$$
这里在 (5) 和上式用[固定正场的周期尾](../disorder/overlap.md#正场尺度)。又 $\mathbb E\langle f,S_0 f\rangle\lesssim M_{L_0} V s^2$。确实求和之前保留箭数的均值由[单箭变换](../thermal/route.md#真场角与端点)控制，求和后的 $a_{ij}^*$ 只会更小，因为乘有向树行列式把各对称重数用非负斜率的仿射函数改权。故 Cauchy 给
$$
        \limsup_{L_0\to\infty}
          \left|\frac{\mathbb E D}{V s^2}
                         +\frac1V\mathbb E\operatorname{Re}
                                      \langle v,w\rangle\right|
                                \lesssim\sqrt{M\rho(h)} .           \tag{6}
$$
反对称项的符号来自 $\operatorname{Re}\langle f,Au\rangle
=-\operatorname{Re}\langle Af,u-f\rangle$。

因 $d$ 散度为零，
$$
         v_x=-\tfrac{\mathrm i}{2}
               [e^{\mathrm i k/2}d_1(x)+e^{-\mathrm i k/2}d_1(x-e_1)] .
$$
以 $\Pi_n$ 为频率 $|p|_2\le1/n$ 的正交投影，频率取最短代表。定义 $\mathcal H_n$ 为
$$
          -V^{-1}\mathbb E\operatorname{Re}
                      \langle (I-\Pi_n)v,w\rangle
$$
的任一体积极限聚点。聚点有界由 (5) 和局部重数矩得到。由 (1)，
$$
   \limsup_{L_0\to\infty}V^{-1}\mathbb E\|\Pi_n v\|_2^2
       \lesssim \int_{|p|\le 1/n}
                  \widehat K^{ZY}_{11}(p)\,\frac{d^3p}{(2\pi)^3}
       \lesssim n^{-5}\sum_x(1+|x|)^2T(x)^2 .                      \tag{7}
$$
这里 $\widehat K^{ZY}$ 是 $P_{ZY}$ 的乘子。说明第二步。固定正场下角流关联在分离点由[完全横向的四腿界 (4)](../disorder/stiff.md#正场下的两类路径)控制到 $T$ 的有限平移的平方和。指数尾使体谱连续、周期谱一致逼近。完全横向旋转不改变场，梯度零模遂给 $\widehat K^{ZY}(0)=0$。用偶性与二阶矩得到 (7)。再用[轴向平均 (7)](../disorder/slice.md#各窗口的总和)及[最大相关](../../../ising-to-o-n/work/continuity/density-energy.md#四三次量级的下界出现频率)给 $T(x)\lesssim\min((1+|x|)^{-1},\chi (1+|x|)^{-3})$。在 $\sqrt\chi$ 处分开求和，得 (2) 末项的幂次。以 (5)、(7) 用 Cauchy，代入 (6) 即证。
