# 六次有限角比较给出发散区的角流下界

研究推导，待复核。三维最近邻单位球面零场模型，任意固定有限 $N\ge2$，任意正紧逆温区间。取偶周期立方盒极限 $\pi$，写
$$
 \begin{aligned}
    &G(x)=\pi(s_0\cdot s_x),\quad g(r)=G(r e_1),
         \quad j_i(x)=\beta(s_x^1s_{x+e_i}^2-s_x^2s_{x+e_i}^1),\\
    &K_{ii}(x)=d_0\mathbf1_{x=0}-\pi(j_i(0)j_i(x)),\quad
         d_0=\tfrac{2\beta}N g(1),\qquad
      c(t)=\widehat K_{11}(0,t,0),\quad 0<t\le\pi .
 \end{aligned}
$$
没有在总动量零处选取谱值。

## 结论

每个充分大整数 $R$，不限温区，有
$$
           \boxed{\qquad
              \left(\frac{g(8R)}{g(R)}\right)^4
                         \le C R c(1/R).
                  \qquad}                                         \tag{1}
$$
特别在 $\beta\in\mathcal D_N$，一致有
$$
  \boxed{\qquad
       \sum_{j=1}^m \log_+\frac1{8^j c(8^{-j})}\le C m,
       \qquad c(t)\ge c_1 t\exp(-C\sqrt{\log(1/t)})
               \quad(0<t\le1/8).
       \qquad}                                                      \tag{2}
$$
这给任意分量数的结论，在 XY 也省去[先控法向点值](../../../ising-to-o-n/work/ward/lower.md#两个推论)所得横向谱下界的双对数损失。若另有轴向倍增，直接有 $c(t)\ge c_1t$。下面不假设倍增、热单调或发散集连通。

## 一单位开流的六块面片

先在 $L\ge64R$ 的偶环面做计算，临时以 $G,g$ 表示其二点。写 $z_x=s_x^1+\mathrm i s_x^2=r_x e^{\mathrm i\theta_x}$。取非负偶光滑函数 $h$ 在 $[-1,1]$ 上为一，在正半轴不增，支于 $[-2,2]$，令
$$
             F(x)=\prod_{i=1}^3 h(x_i/R),\qquad
                   y=(4R,4R,0).
$$
把每条边定向为沿坐标正向，置 $a_e=F(u)-F(v)$ 对 $e=(u,v)$。按边方向 $i$ 及中点的第 $i$ 坐标正负分成六片 $S$，仅保留权非零的边。各片的所有端点满足 $R\le |x_i|\le2R$ 且另两坐标绝对值至多 $2R$。写 $a^S$ 为其上的权，其余边填零。

给定投影半径和其他分量，展开每条边的平面角权
$$
  e^{\beta r_u r_v\cos(\theta_u-\theta_v)}
     =\sum_{m\in\mathbb Z} I_{|m|}(\beta r_u r_v)
                                  e^{\mathrm i m(\theta_u-\theta_v)} .
$$
积分得到无源正整数流律 $\mathbb P$，带入 $\bar z_0 z_y$ 再归一得到正权开流律 $\mathbb P_{0y}$。这里整数流可有正负，正性指权重。开流归一量是无源配分函数乘 $2G(y)/N$，流 $I$ 的散度为 $\delta_0-\delta_y$。定义 $Q_S=\sum_e a_e^S I_e$。对每一个开流都有
$$
                   \sum_S Q_S=F(0)-F(y)=1.
$$
所以有一片在开流律下 $\mathbb P_{0y}(|Q_S|\ge1/6)\ge1/6$。对 $0\le t\le12$ 平均 $1-\cos(tQ_S)$ 可知某个 $t$ 使 $1-\operatorname{Re}\mathbb E_{0y}\exp(\mathrm i t Q_S)\ge1/12$。

取**实**局部权
$$
  \Phi_S=\exp\!\left\{\beta\sum_{e=(u,v)\in S} r_ur_v
       [\cos(\theta_u-\theta_v+t a_e)-\cos(\theta_u-\theta_v)]\right\},
                  \qquad H=\Phi_S-1 .
$$
展开后 $\langle\bar z_0 z_y H\rangle$ 等于 $(2G(y)/N)(\mathbb E_{0y}e^{\mathrm i tQ_S}-1)$。因此
$$
           G(y)\le C_N|\langle\bar z_0 z_y H\rangle| .               \tag{3}
$$
有限角使得下文无源流只需一次二阶矩。直接微分再作两次反射会出现四阶矩。

## 分离磁点和四片

对已选面片，取 $j\in\{1,2\}$ 异于 $i$。在 $x_j=3R$ 反射为 $\Theta$，它把 $y$ 与 $0,S$ 分开。在 $x_i=\pm R/2$ 反射为 $\Theta'$，符号同面片，它把 $0,\Theta0$ 与 $S,\Theta S$ 分开。可在整数或半整数面反射。四个像面片两两边不交，四个像磁点两两至少有一个坐标相隔 $R$，且所有反射都在坐标面。用实部分量展开 (3)，每一项有
$$
 \begin{aligned}
 |\langle s_0^a s_y^b H\rangle|^2
       &\le \frac{g(2R)}{N}\,
              \langle s_0^a s_{\Theta0}^a H\,\Theta H\rangle,\\
 \langle s_0^a s_{\Theta0}^a H\,\Theta H\rangle^2
       &\le C_N g(R)^2\,
          \langle H\,\Theta H\,\Theta'H\,\Theta'\Theta H\rangle .
 \end{aligned}
$$
第二步的磁点因子用[任意分量的四腿比较](../../../ising-to-o-n/work/continuity/cut.md#两个交叉配对)，各对点积至多 $g(R)$，由坐标转移的[轴向压缩](exchange.md#五个实际位移)即得。最后的四片因子由边不交精确等于
$$
          \mathbb E\prod_{\sigma\in\{1,\Theta,\Theta',\Theta'\Theta\}}
                         (e^{\mathrm i t Q_{\sigma S}}-1),
$$
像片的权随边定向一起搬运。两个因子用绝对值至多二，另两个用 $|t Q_{\sigma S}|$ 再用 Cauchy 不等式，得绝对值至多 $4t^2\mathbb E Q_S^2$。综上
$$
            \left(\frac{G(y)}{g(R)}\right)^4
                 \le C_N\max_S\mathbb E Q_S^2 .                    \tag{4}
$$
右端各方差等于 $a^S$ 在对应的整数流协方差核 $K_{ii}$ 上的二次型，对含相位的配分函数求二次导数即得，包括同边接触项。

## 只取一条频率轴

固定 $R$ 送 $L\to\infty$。在无限格对 $x_1+x_2=4R$ 作反射，Cauchy 不等式给 $g(8R)\le G(y)$。此处才用面对角反射，其无限格依据同[格点谱锥](../erosion/cone.md)。以下取 $i=1$，写 $x_p=2-2\cos p$。由[法向与切向转移](../../../ising-to-o-n/work/continuity/thermal-limit.md#三联合场及零刚度处的白噪声)，有
$$
  \widehat K_{11}(\omega,p,q)\le\widehat K_{11}(0,p,q).
$$
右端分别关于 $x_p,x_q$ 不减且凹。确实，实角流的切向转移给非负 Poisson 核混合，每项形如 $\text{常数}/(a+x_p)$，从 $d_0$ 扣去即可。因曲率非负，取 $b=1/R$ 得
$$
 \widehat K_{11}(0,p,q)
      \le (1+x_p/x_b)(1+x_q/x_b)\widehat K_{11}(0,b,b)
      \le 2(1+x_p/x_b)(1+x_q/x_b)c(b).
$$
最后一步用[固定格点拉普拉斯的方向比较](../neutrality/balance.md#结论)把 $(b,b)$ 换成 $(b',0)$，其中 $x_{b'}=2x_b$，再用一次凹性。上述各式只须在总动量非零时使用，积分可忽略零测集。

由于 $a^S$ 是法向一次差分与两个切向光滑窗的乘积，$\|a^S\|_2^2\le CR$，每多作一轴的切向差分，平方和上界多 $R^{-2}$。由 Parseval 便得
$$
                  \mathbb E Q_S^2\le C R c(1/R),
$$
与 (4) 给 (1)。

在 $\mathcal D_N$，[切面收缩条件 (8)](../../../ising-to-o-n/work/continuity/cut.md#切面)及轴向压缩给每个半径 $g(r)\ge c r^{-2}$。事实上任何严格收缩都传到充分大周期盒，因[周期极限的唯一性](../../../ising-to-o-n/work/continuity/sphere.md)，与磁化率无界矛盾。由 (1) 和 $g$ 不增，
$$
 \log_+(1/(8^j c(8^{-j})))
     \le C+4\log(g(8^j)/g(8^{j+1})).
$$
求和即得 (2) 首式。对 $m\le j\le m+\lfloor\sqrt m\rfloor$ 中的某个 $j$，左端至多 $C\sqrt m$。由 $c$ 不减，$8^m c(8^{-m})\ge8^{m-j}8^jc(8^{-j})$，再在相邻尺度间比较即得次式。

(2) 允许 $c(t)\to0$，故仍容许零磁化且磁化率发散。还需随温度的严格增长机制来把此估计用于排除重入或中间无序区。
