# 部分临界方向与分层投影

**研究推导，待复核。** 取[低维片的平方密度](radial.md)的设定。三维最近邻球面，偶周期磁化率端点的周期热力学极限，固定有限 $N\ge3$。假设 W，取可积二荷纪录。按[有号收缩](fock.md#主模以外的任意收缩)记固定 $m\ge2$ 层的主、余模式为 $M,X$，余算子为 $S$，协方差夹心的极限为 $T$。仍允许 $S$ 是任意算子范数至多为一、对角层块为零的实对称算子，空间和颜色可混合，图的子列使各固定矩阵元收敛。

## 临界空间的维数

设主模上 $C$ 是固定实对称阵，$\|C\|_{\rm op}\le1$ 且 $C_{ii}=0$。记
$$
       V=\ker(I-C),\qquad r=\dim V,\qquad J=\Pi_V,
       \qquad E_i=\pi_i V,\qquad d_i=\dim E_i,
$$
$\pi_i$ 是第 $i$ 层的坐标映射。由 $C\succeq 2J-I$，
$$
           J_{ii}\preceq \tfrac12\Pi_{E_i},\qquad
                  2r\le\sum_i d_i\le mN.                            \tag{1}
$$
当 $2r=\sum_i d_i$，有
$$
 \boxed{\quad
  \begin{aligned}
   \lim_R\,\eta^r\mathbb E e^{(M^{\mathsf T} C M+X^{\mathsf T}S X)/2}
    &=\frac{\det{}_{V^\perp}(I-C)^{-1/2}\det{}_2(I-T)^{-1/2}}
            {(2\pi)^{r/2}}
          \int_V \prod_i\mathcal L(u_i)\,du .
  \end{aligned}
 \quad}                                                            \tag{2}
$$
积分用 $V$ 的欧氏体积，$u_i=\pi_i u$。$r=0$ 时积分为一，回到[严格次临界情形](fock.md)。

特别是双层允许 $C_{12}$ 是任意固定颜色收缩。此时 $V$ 是左右奇异值一的子空间之间的等距对应的图，故 $d_1=d_2=r$，(2) 总成立。取 $\sigma_1=\cdots=\sigma_r=1>\sigma_{r+1}\ge\cdots\ge\sigma_N$ 为奇异值，答案简化为
$$
     (2\pi)^{-r/2}\det{}_2(I-T)^{-1/2}
        \prod_{i>r}(1-\sigma_i^2)^{-1/2}
                         \int_{\mathbb R^r}\mathcal L(u)^2\,du .
$$
这里把径向函数限制到任一等距的 $r$ 维子空间。余层边 $S_{12}$ 不必与主模边选相同的空间或颜色方向。

## 正交分解与积分不等式

由 (1) 的等号，$J_{ii}=\Pi_{E_i}/2$。记 $E=\bigoplus E_i$。$C-(2J-I)$ 半正定且在每个 $E_i$ 上的二次型为零，故它湮灭 $E$。因此 $C$ 在 $E$ 上等于 $2J-I$，在 $E^\perp$ 上记作 $C_0$，有 $\lambda_{\max}(C_0)<1$。

对 $E_i$ 上的非负可测函数 $g_i$ 有
$$
          \int_V\prod_i g_i(u_i)\,du
                 \le 2^{r/2}\prod_i\|g_i\|_{L^2(E_i)} .            \tag{3}
$$
确实 $B_i=\sqrt2\,\pi_i|_V$ 视为到 $E_i$ 的映射，满足 $B_iB_i^{\mathsf T}=I_{E_i}$ 且 $\sum_i B_i^{\mathsf T}B_i=2I_V$。在 $V$ 的标准实高斯上，按[高斯不等式 (2)](fock.md#一个有限维的复高斯估计)的证明，对 $B_i$ 用函数 $y\mapsto e^{|y|^2/4}g_i(y/\sqrt2)$。左边恰消掉高斯密度，整理常数即得 (3)。

## 逐层替换

令 $E_-=E\cap V^\perp$，维数也是 $r$。取 $0<\beta<1$ 使 $\beta I-C_0\succ0$。取三组独立高斯，

* $w$ 在 $E^\perp$ 上，协方差为 $\beta I$。
* $b$ 在 $E_-\oplus E^\perp$ 上，协方差为 $I_{E_-}\oplus(\beta I-C_0)$。
* $Z$ 是按[有号收缩 (2)](fock.md#一个有限维的复高斯估计)取的联合圆复边缘高斯，$\mathbb E ZZ^{\mathsf T}=S$。

写 $h=u/\eta+w$，并取[单层全纯报告](radial.md#单层全纯报告)的函数 $\Phi$。在有限图上作高斯积分，(2) 左侧未取极限的量等于
$$
  (2\pi)^{-r/2}\int_V
       \mathbb E_{w,b,Z}
            \left[e^{|w|^2/2+\mathrm i b\cdot w}
                       \prod_i\Phi_{R,h_i,b_i}(Z_i)\right]\,du .     \tag{4}
$$
事实上相位中的 $b\cdot h=b\cdot w$ 抵消，$u$ 的积分给 $\eta^r e^{|J M|^2/2}$，$b$ 的 $E_-$ 部分给 $e^{-|\Pi_{E_-}M|^2/2}$，而 $w,b$ 的其余部分给 $C_0$ 的二次权。

对 (4) 任意一项乘积，先取绝对值，对 $Z$ 的期望至多为逐层圆复高斯的二次均值范数乘积。$w_i$ 彼此独立，乘 $e^{|w|^2/2}$ 后测度是常数倍的协方差 $\beta I/(1-\beta)$ 的中心高斯乘积。故再用 (3) 和关于 $w_i$ 的 Cauchy 即得整个积分被常数乘各层
$$
                    L^2(du_i\,d\nu_{\beta/(1-\beta)}(w_i)\,d\gamma_i)
$$
范数之积控制。用[低维片极限 (4)](radial.md#单层全纯报告)逐层替换，误差趋零，且对所有 $b$ 一致有界，故可以再对 $b$ 积分。

替换后 $Z$ 的收缩如[余模式计算](fock.md#同时收缩和求导)，给 $\det{}_2(I-T)^{-1/2}$。主模的 $u$ 积分直接给 (2) 中的积分。$b$ 在 $E_-$ 上贡献 $\mathbb E e^{-|\Pi_{E_-} b|^2/2}=2^{-r/2}$。$w,b$ 在 $E^\perp$ 上给 $\det(I-C_0)^{-1/2}$，可先按 $w$ 后按 $b$ 积分。后两因子相乘即为 $\det{}_{V^\perp}(I-C)^{-1/2}$，证得 (2)。

若 $2r<\sum d_i$，上面 (3) 的两边在同时放缩时有不同的次数，不能直接用来控制乘积。连通层图上逐边旋转且有真非零共同不动子空间时，$m>2$、$r>0$ 一般正属此种情形。双层结论没有假设固定主源处的逐点二次均值收敛。
