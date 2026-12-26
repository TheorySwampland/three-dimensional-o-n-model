# 一根未观测轴的三角界与纵向真值的增量

取[带号纵向记录](longitudinal.md)后的有限铁磁 XY 图。允许有任意实纵场，不加横场。纵向记为 $X$，横向记为 $Y$。在固定后验中取
$$
   K_{ij}=\mathbb E[Y_iY_j],\quad C_{ij}=\operatorname{Cov}(X_i,X_j),
   \quad b=Kh,\quad A_{ij}=\operatorname{Cov}(Y_iY_h,X_j),
                        \qquad h\ge0.
$$
$h$ 不必是实际场，允许随已有记录改变。下文把[实稳定三阶不等式](../../non-gaussianity/slow/array.md#实稳定多项式的一项微分界)用于仅剩一根完整轴的情形。以下为研究推导，待复核。

## 三个混合方向

有 $K_{ij}\ge |C_{ij}|$，且
$$
 \boxed{\begin{aligned}
 |A_{ij}\pm A_{ji}|^2
       &\le4(K_{ij}\mp C_{ij}) b_i b_j,\\
 |\operatorname{Cov}(Y_fY_h,X_g)|^2
       &\le4 K(f,h) K(f,g)K(g,h)\qquad(f,g,h\ge0).
 \end{aligned}}                                                     \tag{1}
$$
所有标签容许重合。第二行中的 $X_g$ 也可换成 $X_d$，其中 $|d_i|\le g_i$。这里对一个未观测方向得到逐份后验的三点比较。若有两个未观测方向，另见[两轴旋转的四点余量](../../non-gaussianity/replica/tilt.md)。

**证明。** 对每一未固定点，把场变量写为
$$
        p_i^\pm=\mathrm i(s_i^\pm\pm l_i),
                  \qquad l_i\in\mathbb R ,
$$
即在右半平面稳定的荷变量中加入虚位移，$s_i^\pm$ 是两枚独立变量。截断逼近如[角度零点证明](longitudinal.md#角度似然的实零点)，其中单点因子及所有普通边算子和记录的二阶算子都只保留偶总次数。故代入后为实系数多项式，所有 $s$ 虚部为负时无零点，取共轭即实稳定。固定 $X_i$ 的点可保留半径 $b_i^*=\sqrt{1-X_i^2}$ 的两值 $Y_i$，其输入取 $\mathrm i(s_i^++s_i^-)/2$。对数导数中不出现固定 $X_i$ 的一次项，二阶以上累积量与保留该常数相同。

在 $s=0$，两枚方向乘二的插入为 $\mathrm iY_i\pm X_i$，允许交换符号记号。因横向反射，负对数的二阶导数为 $K_{ij}-\sigma\tau C_{ij}$，其中 $\sigma,\tau=\pm1$ 为两枚插入的纵向符号。故二阶 Rayleigh 比较给所述非负性。对
$\mathrm iY_i+\sigma X_i,\mathrm iY_j+\tau X_j,\mathrm iY_h$
这三个方向用[三阶式 (4)](../../non-gaussianity/slow/array.md#实稳定多项式的一项微分界)。最后方向是每点两种非负方向的等权组合再按 $h$ 汇总。对数三阶导数为 $-\sigma A_{ji}-\tau A_{ij}$，得第一行。对
$\mathrm iY_f,\mathrm iY_h,\mathrm iY_g+X_d$
用同一式即得第二行，因第三项的正负方向系数为 $(g\pm d)/2$。取逼近极限时常数项趋于严格正数。

## 揭示一个真实坐标

取一个未读点 $j$，加权度和该点的实场有固定上界。其余各点允许已有任意纵向记录。设 $f,h\ge0$ 在 $j$ 为零，$\|f\|_1,\|h\|_1\le R^p$，$p$ 固定，$R\ge2$。把 $K(f,j)=K(f,\mathbf1_{\{j\}})$ 等简记。则对每个 $\epsilon,M>0$，有
$$
 \boxed{\quad
  |\mathbb E[Y_fY_h\mid X_j=x]-K(f,h)|
       \le C R^\epsilon\sqrt{K(f,h)K(f,j)K(j,h)}
                      + C R^{-M},\qquad -1\le x\le1 .
 \quad}                                                             \tag{2}
$$
常数可依赖度、场上界、$p,\epsilon,M$，不依赖已读值或图大小。在已有记录上再乘任何仅依赖 $X_j$ 的非负似然，所得增量也有同一界，由混合即可。

事实上用 $\mathbb E_s$ 表按 $e^{s X_j}$ 倾斜的后验，$K_s$ 为其横向核。给定全部 $X$ 后，任意非负两横向标签的条件期望非负，故
$$
                0\le K_s(f,h)\le e^{2|s|} K(f,h).
$$
涉及 $j$ 的两项相同。由 (1)
$$
   |\partial_s K_s(f,h)|\le 2 e^{3|s|}\sqrt{K(f,h)K(f,j)K(j,h)} .
$$
积分后乘回归一化因子，得
$$
   |\mathbb E[(Y_fY_h-K(f,h))e^{sX_j}]|
                   \le C e^{5|s|}\sqrt{K(f,h)K(f,j)K(j,h)} .
$$
按[单点真值恢复 (5)–(6)](reveal.md#从实指数测试恢复单点真值)，带密度的条件均值差是整函数，在复点 $x$ 的模至多为 $C R^{2p}e^{C|x|}$。这里 $f_j=h_j=0$ 正好容许先删掉 $j$ 再用该文的 $\cosh$ 核，$R^{2p}$ 替代 $R^4$ 只改变逼近次数的常数。相对反正弦律的密度有固定正下界，得 (2)。

在同一假设下，若 $i\ne j$，则还可只用二阶式得到
$$
      |\mathbb E[X_i\mid X_j=x]-\mathbb E X_i|
                 \le C R^\epsilon K(i,j)+C R^{-M}.                 \tag{3}
$$
因为纵向倾斜对 $X_i$ 均值的导数为 $C_s(i,j)$，其模至多为 $K_s(i,j)$。这一步仅测一阶矩，不把整个条件密度当成仿射函数。
