# 用第三根实轴控制横向报告下的混合三阶矩

**研究推导，待复核。** 任意有限零场铁磁球面图，固定有限 $N\ge3$。以下各轴允许同乘一个正数，令 $X,Y,Z$ 为三根不同实轴。给定若干实坐标的报告，$X,Z$ 始终不读，允许读 $Y$。要求后验只比原律多出各点的实线性项和非正的二次项，均仅作用在允许读的坐标。这包括独立噪声的逐点高斯报告、[可预测速率](../symmetric/adaptive.md)下的任一停止历史以及若干读数的无噪声极限。无噪声时先用精度趋于无穷的高斯报告，条件矩的二阶收敛由逐步加细的布朗报告得到。

## 左右两端分别转动

以帽表示报告后的均值和协方差。任取实窗 $h$，允许带号，记
$$
 \begin{gathered}
     G_{ij}=\widehat{X_i X_j}=\widehat{Z_i Z_j},\qquad
     H_{ij}=\widehat{\operatorname{Cov}}(Y_i,Y_j),\qquad
     B_i^h=(G h)_i,\\
     Q^h_{ij}=\widehat{X_i Z_j X_h Z_h},\qquad
     C^h_{ij}=B_i^h B_j^h-Q^h_{ij},\qquad
     A^h_{ij}=\widehat{\operatorname{Cov}}(X_i X_h,Y_j).
 \end{gathered}
$$
则 $G_{ij}\ge |H_{ij}|$，且
$$
 \boxed{\qquad
    \frac{(A^h_{ij}+A^h_{ji})^2}{4(G_{ij}-H_{ij})}
      +\frac{(A^h_{ij}-A^h_{ji})^2}{4(G_{ij}+H_{ij})}
                        \le C^h_{ij}.
       \qquad}                                                       \tag{1}
$$
分母零时对应分子也为零，该项取零。特别有
$$
             (A^h_{ij})^2\le 2G_{ij} C^h_{ij}.
                                                                    \tag{2}
$$
在 (2) 的右侧还可将 $G_{ij}>0$ 换成 $G_{ij}-H_{ij}^2/G_{ij}$。对于 $h\ge0$ 还有 $C^h_{ij}\le B_i^h B_j^h$。这几式逐份成立，可看完报告再选 $h$。

在后验上再加实源 $tX_h$。由[实向量协方差 (1)](../../continuity/real-wick.md#被标记的一条路)，位置 $i,j$ 的自旋协方差的算子范数至多为同一源下的 $Z$ 二点，因 $Z$ 仍是空轴。$t=0$ 即得第一项比较。记新增源下的矩为下标 $t$，则
$$
 \begin{aligned}
  \langle Z_i Z_j\rangle_t-\operatorname{Cov}_t(X_i,X_j)
                         &=t^2 C^h_{ij}+O(t^4),\\
           \operatorname{Cov}_t(X_i,Y_j)
                         &= t A^h_{ij}+O(t^3).
 \end{aligned}
$$
第一式用了 $X,Z$ 平面转动给出的
$\widehat{(X_iX_j-Z_iZ_j)X_h^2}=2 Q^h_{ij}$。将两端的单位向量分别取为 $X$ 轴向 $Y$ 转 $ta,tb$，与 $Z$ 二点比较，保留二次项得到
$$
         b A^h_{ij}+a A^h_{ji}
                 -\tfrac12 G_{ij}(a^2+b^2)+H_{ij}ab\le C^h_{ij}.
$$
对 $a+b,a-b$ 分别取上确界即得 (1)。若只固定 $b$，沿 $a$ 先消去 $A^h_{ji}$ 不如直接在 (1) 作 Cauchy，后一方法给出 (2) 的改进。$h\ge0$ 时 $Q^h_{ij}\ge0$，只须再给定全部非 $X,Z$ 坐标，剩余为零场半径圆周图，实轴偶词的非负性由边展开得到。

还有两条有用的后果。首先对于任一非负窗 $f$ 及 $|h|\le f$，
$$
 \boxed{\qquad
   0\le C^h_{ij}\le 4 B_i^f B_j^f,\qquad
        f^{\mathsf T} C^h f=h^{\mathsf T} C^f h
             \le f^{\mathsf T} C^f f
              =(f^{\mathsf T}G f)^2-\widehat{X_f^4}/3 .
       \qquad}                                                       \tag{3}
$$
事实上固定 $i,j$ 时 $C^h_{ij}$ 是 $h$ 的非负二次型，按 $h$ 的正负部拆开即得首项上界。两对位置交换给出中间等号，$C^f$ 逐项非负即可比较。这里没有要求对带号 $h$ 的 $Q^h$ 逐项非负，也没有把 $C^h$ 作为位置矩阵要求半正定。

## 一根标记腿下的同点预测

令 $h\ge0$，$B_i^h>0$。在报告之后按 $X_i X_h$ 标记一条未读颜色的普通腿。给这根腿下的 $Y_i$ 预测，有
$$
 \boxed{\quad
 \left|\frac{\widehat{X_i X_h Y_i}}{B_i^h}-\widehat Y_i\right|^2
   \le \left(1-\frac{Q^h_{ii}}{(B_i^h)^2}\right)
       \left(\widehat{Z_i^2-Y_i^2}+\widehat Y_i^{\,2}\right).
       \quad}                                                       \tag{4}
$$
这是 (1) 取 $i=j$。右侧第一括号在 $[0,1]$，第二括号非负，均为条件结论。虽然分子用带号的真实坐标，标记对所有报告及 $Y_i$ 的边缘均是正测度，因可再给定全部 $Y$ 及其它已读轴，用 $X$ 的非负二点。

例如在三维周期磁化率端点 $\beta_*$ 的全格态，取不带额外尺度因子的实轴，所有已读位置在一个坐标半空间内，距 $i$ 至少 $l\ge1$。用真实自旋过去的[单点预测](../../large-charge/pointprediction.md#结论)和 Jensen，对任意固定 $p\ge2$ 有
$$
    \left\|\frac{\widehat{X_i X_h Y_i}}{B_i^h}\right\|_p
       \lesssim_p
              \left(\frac{1}{|Q_l|}\sum_{x\in Q_l} G_0(x)\right)^{1/2}
             +\left(\frac{1}{|Q_l|}\sum_{x\in Q_l} G_0(x)^2
                                                        \right)^{1/4},
                                                                    \tag{5}
$$
其中 $G_0$ 为原图点积，$Q_l=[-l,l]^3$。在 $B_i^h=0$ 时把比值定义为 $\widehat Y_i$。左侧的范数是原报告律下的范数。对 $h$ 的支撑及其是否依赖报告没有额外限制，取有限支撑即可。可以先对固定半空间内的有限报告作热力学极限，再以鞅收敛取全过去。特别在可积二荷纪录 $1<\rho<3/2$ 上，若 $1\le l\le R$，由[普通增长的可积版本](../discovery/tilt/leg.md#普通点的高阶预测和差分)，右侧至多 $C_p\sqrt{g_R}(R/l)^{\rho/2}$。无需给 $B_i^h$ 的负矩估计。
