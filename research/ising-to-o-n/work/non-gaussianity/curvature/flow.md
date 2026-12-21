# 沿报告边缘律的确定性输运检测一维和二维伸长

取[厚壳梯度估计](gradient.md)的临界 XY 自由态及 $X_R,\Gamma_R,H$，并假定[单尺度增长](renyi.md)。设 $H/\Gamma_R\to\infty$，$H\le R$，$n_*=(H/\Gamma_R)^{2/3}$。令 $X$ 为观测集 $D$ 的原始自旋表除以 $\sqrt{X_R}$。记 $p_s$ 为 $\sqrt s X+Z$ 的密度，$Z$ 为独立标准实高斯，给定报告为 $x$ 时的条件均值和协方差记为 $m_s(x),C_s(x)$。

对 $a\le s\le H$，用
$$
     \frac{d x_s}{ds}=\frac{m_s(x_s)}{2\sqrt s},\qquad
      x_a\sim p_a,\qquad x_s=\Phi_{a,s}(x_a) .                       \tag{1}
$$
这是各时刻真实报告之间的一种耦合，后续时刻完全由初值决定。它与[布朗历史上的停止](../posterior/hazard.md)有相同的单时刻分布，联合律不同。令
$$
   J=D\Phi_{a,H},\qquad
   \lambda_1(s)\ge\lambda_2(s)\ge\cdots
               \quad\text{为 }s C_s(x_s)\text{ 的特征值}.
$$
$\|\bigwedge^2 J\|$ 表示最大二维面积倍率，即最大的两个奇异值之积，所有矩阵范数均为算子范数。概率和矩都取真实初值律。

## 结论

下列 $p$ 每次固定，正的常数可依赖于 $p$。

* 对固定宏观过去薄盒 $D$，取 $a>0$ 为充分小的常数。对任意 $p>1$，
  $$
    \boxed{\qquad
       \big\|\|J\|\big\|_{L^p}\ge c_p n_*,\qquad
       \big\|\|\textstyle\bigwedge^2 J\|\big\|_{L^p}
                                             \ge c_p n_*^2 .
         \qquad}                                                    \tag{2}
  $$
* 对[收缩观测壳](threshold.md)的 $H,v$ 及其中的增长条件，可选相同形状的壳 $D$，用 $a=c_p/(v\log^{1/3}(3/v))$。对任意 $p>2$ 有
  $$
        \boxed{\qquad
             \big\|\|J\|\big\|_{L^p}\ge c_p'\sqrt v\, n_* .
             \qquad}                                                \tag{3}
  $$
  此处只需壳上的二阶梯度矩。$D$ 按[薄壳梯度](gradient.md#只留一段)选取。

不用磁场高斯极限。两式左端分别可放大为
$$
   \left\|\exp\left(\tfrac12\int_a^H\lambda_1(s)\frac{ds}{s}\right)
   \right\|_{L^p},\qquad
   \left\|\exp\left(\tfrac12\int_a^H
                 (\lambda_1(s)+\lambda_2(s))\frac{ds}{s}\right)
   \right\|_{L^p}.                                                   \tag{4}
$$
例如固定观测盒、$\log\Gamma_R=o(\log H)$ 时，(2) 要求面积倍率的 $p$ 次矩至少为 $H^{4p/3-o(1)}$。若把每个 $\lambda_i$ 均截在一，(4) 的第二个指数至多 $H/a$。这些结论约束指数矩，不能由此断言大伸长发生于典型轨道。

## 流及其微分

对任意光滑紧支 $g$，直接对 $\mathbb E g(\sqrt s X+Z)$ 求导，可得 $p_s$ 满足速度为 (1) 的连续性方程。每个固定 $R$ 有 $X$ 有界，$a>0$ 时速度光滑有界且
$$
         D_x \frac{m_s(x)}{2\sqrt s}=\tfrac12 C_s(x)\succeq0 .
$$
由常微分方程及其逆流，解唯一且恰为 $p_s=(\Phi_{a,s})_\#p_a$，也可把终点测试沿特征线反向代入连续性方程。微分矩阵满足 $J_s'=C_s J_s/2$，$J_a=I$。对任意向量求长度的对数导数，至多 $\lambda_1/(2s)$。对两向量张成的平行四边形求面积的对数导数，恰为 $C_s/2$ 压到当前二维平面后的迹，至多 $(\lambda_1+\lambda_2)/(2s)$。这就给出 (4)。由于原态的共同角旋转不变，(1) 与旋转可交换。

## 低端的参考高斯

写 $A=\mathbb E XX^\top$，$\gamma_a=\mathcal N(0,I+aA)$，$r_a=p_a/\gamma_a$ 表示密度比。$a$ 如结论取充分小的常数倍时，对任意预定的 $q<\infty$ 同时有
$$
       \|I+aA\|\le C,\qquad
       \int r_a^{-q}\,d\gamma_a\le C_q,\qquad
                     \|p_a-\gamma_a\|_{\rm TV}\le\varepsilon .
                                                                    \tag{5}
$$
$\varepsilon$ 可取任意小的固定数。事实上，对固定盒，在某个小固定精度 $a_0$ 下，[整盒 Hermite 公式](../mirror/noise.md#正交展开)及其[系数界](../mirror/pair.md)保证 $\|r_{a_0}-1\|_2\le\varepsilon$，不需极限高斯。对薄壳取 $a_0=c/(v\log^{1/3}(3/v))$，用[薄区高次范数界](depth.md#求和及两种应用)即可。两种情形 $a_0\|A\|\le C$。将 $a$ 取成 $a_0$ 的充分小固定倍数。用[换分母的反向超收缩](../transport/density.md#把分母从匹配高斯换成真报告)，白化后两端的相关矩阵范数至多 $C\sqrt{a/a_0}$，得到负次矩界，因 $\int\sqrt{r_{a_0}}\,d\gamma_{a_0}$ 有正下界。总变差由数据处理即可。

## 拉回读数

取[厚壳梯度](gradient.md)中的旋转等变有界复函数 $h$。由于[整面投影有正范数](strip.md#取条件预测变化较少的一段)，固定充分小的 $\eta$ 后 $\mathbb E_{p_H}|h|^2\ge c$。置 $g=h\circ\Phi_{a,H}$。在 $p_a$ 下也有此下界。由有界性和 (5)，可选 $\varepsilon$ 使 $\mathbb E_{\gamma_a}|g|^2\ge c/2$。等变性保证 $\mathbb E_{\gamma_a}g=0$，故
$$
           1\lesssim \int\|Dg\|_{\rm HS}\,d\gamma_a
             \le\mathbb E_{p_a}
                 \big[r_a^{-1}\|J\|\|Dh(x_H)\|_{\rm HS}\big].
                                                                    \tag{6}
$$
第一步用有界性从二阶矩得到一阶矩下界，再用高斯 $L^1$ Poincaré 不等式。其直接证明是取两份独立的 $\gamma_a$ 向量 $x,y$，沿 $x\cos\theta+y\sin\theta$ 积分 $g$ 的导数，$0\le\theta\le\pi/2$。位置与速度始终独立同律，条件于位置时导数长度的一阶矩至多 $C\|Dg\|_{\rm HS}$，再用 Jensen 即可。

对 (6) 的三个因子用 Hölder，$J$ 用 $p$ 次矩。固定盒由 (1) 所引[所有固定阶梯度矩](gradient.md)可取任意大的有限指数给 $Dh$，配以 (5) 的负次矩，即得 (2) 第一式。薄壳用 $Dh$ 的二次矩，取 $p>2$，由该文 (3) 得到 (3)。

最后写 $g=u+\mathrm i w$，$\Omega$ 是各点同时转正直角的实反对称矩阵。因 $\gamma_a$ 的协方差 $B=I+aA$ 与 $\Omega$ 可交换，$\Omega B$ 反对称。由 $Dg\,\Omega x=\mathrm i g$ 和高斯分部积分，
$$
       \int |g|^2\,d\gamma_a
               =2\int\nabla w^\top\Omega B\nabla u\,d\gamma_a .
$$
将位置坐标移到导数时，二阶项与反对称矩阵收缩为零。右端绝对值至多 $2\|B\|\int|\nabla u\wedge\nabla w|\,d\gamma_a$。链式法则再给
$$
       1\lesssim\mathbb E_{p_a}
        \left[r_a^{-1}\|\textstyle\bigwedge^2 J\|
                                    \|Dh(x_H)\|_{\rm HS}^2\right].
$$
仍用所有固定阶梯度矩和 (5)，得到 (2) 第二式。
