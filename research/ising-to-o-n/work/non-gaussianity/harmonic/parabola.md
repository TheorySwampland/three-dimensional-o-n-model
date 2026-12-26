# 非共线位移下的一根公共热流

**研究推导，待复核。** 此处处理[树形热流](../nullcone/heat.md#对逆阵作热流)中单一公共方向的源项，允许每一行另有任意实位移，彼此不要求共线。证明先升两个实维度，再把配分写成凸域上若干仿射函数的乘积。边界通量产生一个梯度项，正好可用在逆阵微分中。

## 一个带边界值的加权方差式

取 $y_i\in\mathbb R^N,\ c_i>0$，$1\le i\le l$。在
$$
        \Omega=\{(s,x)\in\mathbb R\times\mathbb R^N:
                              r=s-|x|^2/2>0\}
$$
令
$$
       q_i=s+y_i\cdot x+|y_i|^2/2+c_i=r+|x+y_i|^2/2+c_i,
          \qquad d\nu=e^{-V}ds\,dx\propto e^{-s}\prod_i q_i\,ds\,dx .
$$
$\nu$ 是概率。用 $\sigma$ 为表面积测度，取**不再归一**的边界测度
$$
      d\mu=e^{-V}\,d\sigma/|\nabla r|,\quad
            a=\mu(1),\qquad b=\mu(x)/a .
$$
因边界是 $s=|x|^2/2$，这里 $d\sigma/|\nabla r|=dx$。对任意实 $t_i$，写 $m=\sum_i t_i/q_i$。用 $\mathbb E$ 表 $\nu$ 下期望，有
$$
     \boxed{\quad
       \mathbb E\left[r\left(m^2-\sum_i\frac{t_i^2}{q_i^2}\right)\right]
             +\big|\mathbb E[(x-b)m]\big|^2
                         \le\frac{(\mathbb E m)^2}{a}.
      \quad}                                                        \tag{1}
$$
第二项是向量长度平方，首项的交叉项可有任意符号。

### 椭球上的通量

以 $r_L=r-s^2/L$、$\Omega_L=\{r_L>0\}$ 代替 $r,\Omega$。$\Omega_L$ 是开椭球，边界光滑且 $\nabla r_L$ 不为零。将 $\nu$ 限制并重新归一，以同一常数定义 $d\mu_L$，分母改为 $|\nabla r_L|$。本段暂略 $L$ 下标，唯独 $r_L$ 仍写下标。置 $\gamma=(\mathbb E m)/a$，解
$$
      \mathscr L u=m,\qquad
      \mathscr L=-\Delta+\nabla V\cdot\nabla,\qquad
        \nabla r_L\cdot\nabla u=\gamma
                                     \quad\text{在边界上}.
$$
外法向为 $-\nabla r_L/|\nabla r_L|$，故兼容条件正是 $\mathbb E m=\gamma a$。按常数取商，在光滑有界域上用 Poincaré 不等式及迹定理，泛函 $f\mapsto\mathbb E(fm)-\gamma\mu(f)$ 对梯度范数连续，以 $\mathbb E|\nabla u|^2$ 为能量得到解。椭圆正则性给光滑性。特别地，
$$
     \mathbb E(fm)=\mathbb E(\nabla f\cdot\nabla u)+\gamma\mu(f),
     \qquad
     \mathbb E\nabla_x u=\mathbb E[(x-b)m].
                                                                    \tag{2}
$$
令
$$
    I=\mathbb E(r_L m^2),\quad J=\mathbb E(r_L\nabla m\cdot\nabla u),
    \quad H=\mathbb E\big[r_L\big(\|\nabla^2 u\|_{\rm F}^2+
                                     V''[\nabla u,\nabla u]\big)\big].
$$
取 $f=r_L m$ 得 $I=J+\mathbb E(m\nabla r_L\cdot\nabla u)$。由
$\nabla m=\mathscr L\nabla u+V''\nabla u$ 分部，因 $r_L=0$ 在边界上，
$$
       J=H+\mathbb E\nabla^2u[\nabla r_L,\nabla u].
$$
再取 $f=\nabla r_L\cdot\nabla u$ 于 (2)，三式消元给
$$
       2J=I+H-\mathbb E\,r_L''[\nabla u,\nabla u]-\gamma^2 a .
$$
因为 $q_i$ 仿射，
$$
       V''=\sum_i\frac{\nabla q_i\otimes\nabla q_i}{q_i^2},
       \qquad
       \nabla m=-\sum_i\frac{t_i\nabla q_i}{q_i^2}.
$$
故 $2J\le H+\mathbb E[r_L\sum_i t_i^2/q_i^2]$。又
$-r_L''[\nabla u,\nabla u]\ge|\nabla_x u|^2$。用 (2) 及 Jensen 即得 (1) 的椭球版本。

### 撤去椭球

体积分由支配收敛。边界可沿 $s$ 的两根积分，
$$
      s_\pm=\tfrac L2\left(1\pm\sqrt{1-2|x|^2/L}\right),\qquad
                         |x|\le\sqrt{L/2}.
$$
每份表面积除梯度模后都是 $dx/\sqrt{1-2|x|^2/L}$。上根及下根中 $|x|>\sqrt L/2$ 部分有指数小量乘固定多项式，分母的倒数在整个球上积分为 $O_N(L^{N/2})$。余下下根趋向 $|x|^2/2$，用 $|x|^2/2\le s_-\le |x|^2$ 得支配。因此 $a,b$ 都趋于原值，完成 (1)。

## 任意位移的源项

令 $P_N(J)$ 为标准 $N$ 维高斯 $x$ 下的
$$
                \mathbb E_x\prod_{i\in J}(c_i+|x+y_i|^2/2).
$$
加维时 $y_i$ 在新坐标补零。无集标表示全体，$-i,-ij$ 表删去指定位置。按[开路路径和](../onset/slot.md#两种开路权)保留真空中的位移，但对开路本身只用公共方差一步。严格地，令 $Z$ 为形式对角变量阵，$\mathbf1$ 是全一列，$A=\mathbf1\mathbf1^{\mathsf T}$，
$$
 \begin{aligned}
      \Gamma&=Z(I-AZ)^{-1},\\
      \langle B\rangle&=\frac1{P_N}
        \left[\prod_i Z_{ii}\right]\!
         \det(I-AZ)^{-N/2}
            \exp\left\{\sum_i c_i Z_{ii}
                         +\tfrac12\operatorname{tr}(Y^{\mathsf T}\Gamma Y)
                  \right\}B,\qquad R=\langle\Gamma\rangle .
 \end{aligned}
$$
$Y$ 各行是 $y_i$。括号里的提取是形式级数的平方自由系数，并非取正概率平均。由高斯积分配方 $\langle 1\rangle=1$。置
$$
    K=\frac{A}{1+\mathbf1^\top R\mathbf1},\quad
         H=R A R-\langle\Gamma A\Gamma\rangle,\qquad
    B=\sum_{\alpha=1}^N (\partial_\alpha R)K(\partial_\alpha R),
$$
这里 $\partial_\alpha$ 为所有 $y_i$ 同时沿第 $\alpha$ 轴的平移导数。则
$$
                      \boxed{\qquad H\succeq B .\qquad}             \tag{3}
$$
这正是以 $A$ 为方差、沿同一 $A$ 增加热流时，逆阵比较所需的源项。

事实上 $\Gamma\mathbf1=Z\mathbf1/(1-\operatorname{tr}Z)$，故
$$
 \begin{aligned}
          g_i=(R\mathbf1)_i &=P_{N+2}(-i)/P_N,\qquad
       1+\mathbf1^\top R\mathbf1=P_{N+2}/P_N,\\
       \langle\Gamma A\Gamma\rangle_{ij}
                        &=\mathbf1_{i\ne j}P_{N+4}(-ij)/P_N.
 \end{aligned}
$$
升两个颜色恰好把每个因子中 $|x+y_i|^2/2$ 加上同一个标准指数变量 $r$。升四个颜色则加上密度为 $re^{-r}$ 的同一变量。因此 $a=P_N/P_{N+2}$，$t^\top g=\mathbb E m/a$，且
$$
      t^\top \langle\Gamma A\Gamma\rangle t
            = a^{-1}\mathbb E\left[r\left(m^2-\sum_i t_i^2/q_i^2\right)\right].
$$

对 $P_{N+2}(-i)/P_N$ 的共同平移求导时，分子分母都可把位移放到原来 $N$ 维的高斯密度上。因此
$$
                  \partial_\alpha(t^\top g)
                        =a^{-1}\mathbb E[(x_\alpha-b_\alpha)m] .
$$
代回 $t^\top(H-B)t$，恰为 (1) 的右边减左边再除以 $a$，得到 (3)。对非单位的共同方差 $h>0$，把 $x,y_i$ 和 $c_i$ 的单位同时缩放至方差一即可。$A=w w^{\mathsf T}$ 为任一秩一时，取不为零的各行除以 $w_i$ 后相同，零行用连续性。这里允许有号 $w$。各 $c_i$ 也可以在相应方差正时用连续性放至零。

## 与多方向的区别

式 (3) 在所有位移上成立，因而处理尚未加入的方向所带来的非共线平移。但当已有方差含多份方向时，继续添一根方向的热流并不自动保持同一源项。下一步把同一矩阵的所有方向同时加热，见[总热流](simultaneous.md)。
