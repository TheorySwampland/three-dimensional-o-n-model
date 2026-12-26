# 一次线性预测的噪声方差占比与二点唯一性

三维最近邻 $\beta_\chi$ 全格零场自由 XY。记 $G(x)=\mathbb E(s_0\cdot s_x)$，$X_R=\sum_{Q_R}G$。本页不设柱曲率、伸缩律或全格距极限。以下为研究推导，待复核。

## 同一自旋重新加噪

取同一全格真表 $s$，分别加两份独立的逐点高斯噪声，
$$
                   Y=\sqrt\lambda\,s+W,\qquad
                   Y'=\sqrt\lambda\,s+W'.
$$
在各自所有报告分量的实闭线性张成中，取原点第一分量的最佳线性预测 $P_\lambda,P'_\lambda$。只看位于 $[0,1]$ 的数
$$
               \rho(\lambda)=
                   \frac{\mathbb E(P_\lambda-P'_\lambda)^2}
                                {2\mathbb E P_\lambda^2}.
$$
以下三个条件等价。

1. $\lim_{\lambda\downarrow0}\rho(\lambda)$ 存在。
2. 欧氏球和 $B_R=\sum_{|x|_2\le R}G(x)$ 正规变化，即存在 $p$ 使 $B_{rR}/B_R\to r^p$ 对每个 $r>0$ 成立。
3. 所有按 $X_R$ 归一的磁场聚点具有相同的二点。

任一条件下，
$$
 \boxed{\quad
        \tfrac32<p<2,\qquad X_{\lfloor rR\rfloor}/X_R\to r^p,\qquad
        \lim_{\lambda\downarrow0}\rho(\lambda)=3/p-1,\qquad
        X_R^{-1}\sum_xG(x)\delta_{x/R}\longrightarrow
                \frac{|y|^{p-3}dy}{\int_{Q_1}|z|^{p-3}dz}.
       \quad}                                                       \tag{1}
$$
与[一侧线性预测](../axis/prediction.md)的充分前提不同，这里只要一个无穷报告表上标量比值的定性极限，但仍未证明此极限存在。一次预测不能判定全部高阶磁矩的唯一性。

## 以谱值作随机变量

记 $U(k)=\widehat G(k)/2$，$\mu(dk)=dk/(2\pi)^3$，积分区间取 $[-\pi,\pi]^3$。[线性投影公式](wiener.md#投影与额外增益)给出
$$
 \begin{aligned}
       V(\lambda)&=\lambda\mathbb E P_\lambda^2
                =\int f(\lambda U)d\mu,\qquad f(x)=\frac{x^2}{1+x},\\
       \rho(\lambda)&=\frac{\displaystyle
                  \int\frac{(\lambda U)^2}{(1+\lambda U)^2}\,d\mu}
                   {V(\lambda)}
                        = \frac{d\log V(\lambda)}{d\log\lambda}-1 .
 \end{aligned}                                                     \tag{2}
$$
分子只保留线性预测乘子的噪声方差。导数在任意精度紧区间由 $U$ 可积得到。

假定第一条，写 $\alpha=1+\lim\rho$。则 $V(t\lambda)/V(\lambda)\to t^\alpha$，直接积分 (2)。由[严格三半下界](../axis/strict.md)、[严格上幂](../../large-charge/magneticpower.md)及[频率比较](../../infrared/scale.md#频率比较)，有
$$
                c |k|^{-p_-}\le U(k)\le C |k|^{-p_+}
                           \quad(0<|k|\le1),\qquad
                        3/2<p_-<p_+<2 .
$$
故 $\lambda^{3/p_-}\lesssim V(\lambda)\lesssim\lambda^{3/p_+}$，用径向积分及 $f(x)\asymp\min(x,x^2)$。因此 $3/2<\alpha<2$，特别 $1<\alpha<2$。

在 $[0,\infty]$ 上，以 $f(\lambda U)d\mu/V(\lambda)$ 为概率，记 $x=\lambda U$ 的律为 $\nu_\lambda$。有
$$
      \int\frac{1+x}{1+t x}d\nu_\lambda(x)
           =\frac{V(t\lambda)}{t^2 V(\lambda)}\longrightarrow t^{\alpha-2}.
$$
这些测试确定紧空间上的概率。事实上写 $y=x/(1+x)$，被积函数为 $1/(1+(t-1)y)$，在 $t=1$ 处展开即得全部 $y$ 矩。由于
$$
           d\nu(x)=c_\alpha\,\frac{x^{1-\alpha}}{1+x}dx
$$
归一后满足上式，便有 $\nu_\lambda\Rightarrow\nu$。对每个 $s>0$，用有界函数 $\mathbf1_{\{x>s\}}/f(x)$ 得
$$
            \frac{\mu\{U>s/\lambda\}}{V(\lambda)}
                     \longrightarrow (c_\alpha/\alpha)s^{-\alpha}.
                                                                    \tag{3}
$$

## 从谱值回到位置

取 $\lambda=1/X_L$。频率比较给 $U(k)\ge c X_L$ 于 $|k|\le 1/L$，且 $U(k)\le C X_L$ 于 $|k|\ge 1/L$。分别以 $c/2,2C$ 代入 (3) 得
$$
                          V(1/X_L)\asymp L^{-3}.                    \tag{4}
$$
再对固定 $s>0$，若 $U(\xi/L)>sX_L$，则对 $|k|\le|\xi|/(2L)$ 也有 $U(k)\ge c' s X_L$，由频率与相应盒和的双边比较即可。因此 (3)、(4) 给 $|\xi|\le C_s$。这里及下文频谱上界都允许去零测集。

沿任一 $L\to\infty$ 可取子列，使 $L^3 V(1/X_L)\to d\in(0,\infty)$，且盒归一磁场有极限，见[欧氏紧性](../../os/field.md)。相应的
$$
                       U_L(\xi)=U(\xi/L)/X_L
$$
以分布意义收敛到径向谱，理由同[线性预测的频谱 (3)](wiener.md#频谱)，这里只用欧氏不变性，不用伸缩律。由 $U_L\lesssim 1+|\xi|^{-2}$，极限为局部可积函数 $U_*$。$U_L$ 在每个正交象限随三坐标绝对值各自递减，此性质可在谱测度极限中保持。因而 $U_*$ 是半径的不增函数，且在其连续半径上的非坐标面点有 $U_L(\xi)\to U_*(\xi)$，用两侧小盒平均夹住即可。径向单调性也可先将极限在象限内部用小径向光滑核卷积，沿固定射线作比较后撤去卷积。

对使 $\{U_*=s\}$ 为零测的 $s>0$，上述支撑界及支配收敛给
$$
     \int_{\mathbb R^3}\mathbf1_{\{U_*>s\}}\frac{d\xi}{(2\pi)^3}
                                = d(c_\alpha/\alpha)s^{-\alpha}.
$$
这种 $s$ 稠密，由右连续性等式对全部 $s>0$ 成立。径向单调性即得
$U_*(\xi)=C_*|\xi|^{-3/\alpha}$。逆 Fourier 变换为常数乘 $|x|^{3/\alpha-3}$。单位立方体的点积二点质量为一，因此常数唯一。所有子列相同，得到 (1) 的二点结论，且 $p=3/\alpha$。

## 反向与离散取值

若第二条成立，以欧氏球和为单位取任一聚点。与 $X_L$ 可比保证紧性。由欧氏对称性，二点位移测度径向，原点外有密度。在半径 $r>0$ 内质量为 $r^p$，由球面零质量即得。严格幂界保证 $3/2<p<2$，故无原点质量，径向积分确定二点。换成 $X_L$ 单位即为第三条。若第三条成立，记共同的点积位移测度为 $\mu_*$。单位立方体内质量一，且任意半径 $r>0$ 的立方体质量 $a(r)$ 是 $X_{\lfloor rL\rfloor}/X_L$ 的极限，连续且严格正。对原列和 $rL$ 列作换元得 $\mu_*(r\,\cdot)=a(r)\mu_*$，因而 $a$ 乘法，等于 $r^p$。同理球和也正规变化。

由 (1) 的二点结论回到 (2) 时，[频谱收敛及支配上界](wiener.md#频谱)原样适用。$\lambda=1/X_L$ 下两积分换元 $k=\xi/L$，或直接用 $V(t/X_L)/V(1/X_L)\to t^{3/p}$ 及凸性夹住 $t=1$ 的导数，得到 $\rho(1/X_L)\to3/p-1$。最后各 $X_{L+1}/X_L=1+O(1/L)$，按[轴向点值上界](../../infrared/scale.md#自由态与两个方向的反射)给新增格层估计即可。$\rho$ 在对数精度上有一致 Lipschitz 界，因为 (2) 中的分子、分母各自的对数导数均在 $[0,2]$。故有整个第一条。

因此第一条只在 $\lambda=1/X_L$ 上要求，或只在任一趋零且相邻比趋一的精度表上要求，都不改变等价性。
