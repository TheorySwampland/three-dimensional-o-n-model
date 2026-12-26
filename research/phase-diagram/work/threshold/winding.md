# 真实变温时的绕圈计数与一根正交轴

研究推导，待复核。三维最近邻球面铁磁，固定有限 $N\ge3$。单平面化学势 $\mu>0$，沿第一格轴加在内平面 $P$ 上，实场为零。横向偶周期 $L,L$，时间偶周期 $H$，$V=L^2H$，取 $\beta=e^x$。写
$$
  g_V(x,\mu)=V^{-1}\log (Z_\mu/Z_0),\qquad
  g'_V=\partial_\mu g_V .
$$
体增压 $g_x(\mu)$ 用[定荷与化学势](../../../ising-to-o-n/work/continuity/density-energy.md#结论)的顺序，先 $H\to\infty$ 再 $L\to\infty$。分解中只付一根固定正交坐标 $U\perp P$ 的普通最近邻能量。对这根坐标，$\langle\cdot\rangle_\mu$ 是[真实偏移边缘](../rootwave/equator.md#一张真实的记录表)的期望。

## 完整圈

在[无色配对图](../center/loop.md#分量次数与配对图)中，每圈 $C$ 沿任一方向取时间正步减负步 $w_C\in H\mathbb Z$。零偏移的圈权 $N$ 变为
$$
        a_C=N-2+2\cosh(\mu w_C).
$$
写 $\mathbb E_\mu$ 为此配对律的期望，$|C|$ 计重复经过的步数。置
$$
 \begin{aligned}
       c_C&=\frac{2(\cosh(\mu w_C)-1)}{a_C},\qquad
       \Omega=V^{-1}\mathbb E_\mu\sum_C c_C |C|,\\
       D&=\frac{\beta}V\sum_{\{i,j\}}
                   \big(\langle U_i U_j\rangle_0-\langle U_i U_j\rangle_\mu\big).
 \end{aligned}
$$
有
$$
 \boxed{\qquad
        \partial_x g_V=\Omega-ND,\qquad
        \Omega\ge\tanh(\mu H/2)\, g'_V>0 .
       \qquad}                                                      \tag{1}
$$
这里 $\Omega$ 推广了[两平面的绕圈计数 (2)](../center/winding.md#区分两个因子的导数)。三分量同样适用。给定全部正交坐标的绝对值，$U$ 的号为普通零场 Ising，故 $D$ 也只须读这根轴的绝对值表，用两端实际绝对值乘积为键乘数。这一改写不确定 $D$ 的正负。

确实，按球面偶矩在每点配对，各圈收缩给相应旋转矩阵乘积的迹，即 $a_C$。同一展开先分配到各轴或活动平面，给定圈后选中 $U$ 的概率为 $1/a_C$。于是
$$
   \frac{\beta}V\sum_{\{i,j\}}\langle U_i U_j\rangle_\mu
             =V^{-1}\mathbb E_\mu\sum_C |C|/a_C .
$$
对 $x$ 微分计全部边副本，用 $1-N/a_C=c_C$ 即得 (1) 首式。对 $\mu$ 微分给出 $\sum_C 2w_C\sinh(\mu w_C)/a_C$ 的每点均值。非零 $w_C$ 满足 $|w_C|\ge H$ 且 $|C|\ge |w_C|$，得到第二式。单独一个直绕圈有严格正权。有限图上的这些展开与微分可把所有边幂级数按绝对值求和。

## 每次只拆一个点

令 $\alpha=N/2$。每次固定一点 $i$，除该点以外全部作球面配对。留下 $k_i$ 条从 $i$ 回到 $i$ 的段，$2k_i$ 是该点度数。每段 $\gamma$ 仍有 $w_\gamma\in H\mathbb Z$，收缩给
$$
            1+(\cosh(\mu w_\gamma)-1)|P s_i|^2 .
$$
$P$ 在此也指平面投影。把各段上式展开，取第二项的段称为有标记，写 $t_i$ 为其数目。其余圈按上一节。最后积分 $s_i$，得到这张单点拆开图的正概率。写 $\overline t=V^{-1}\sum_i\mathbb E_\mu t_i$，每个期望用自己的一张图。则有
$$
 \boxed{\quad
    \Omega=V^{-1}\sum_i \mathbb E_\mu
                   \frac{(\alpha+k_i)t_i}{\alpha+t_i}
         \ \ge\ \overline t
         \ \ge\ \tanh(\mu H/2)\,g'_V .
       \quad}                                                       \tag{2}
$$
并且单点的真实读数满足
$$
       \frac1N-\langle U_i^2\rangle_\mu
                    =\frac1N\,\mathbb E_\mu\frac{t_i}{\alpha+t_i}.
                                                                    \tag{3}
$$
特别地，(2) 的末项无须截断大度数。只按 (3) 控制度数时会有回访损失。

证明 (3) 时，在拆开图上给定段和标记，$X=|P s_i|^2$ 是 $\mathrm{Beta}(1+t_i,\alpha-1)$。另一种算法是先作完整圈的分色，给定 $k_i$ 及分色后，点平方长度为[Dirichlet 记录](../centerstep/slope.md#访问数和小半径)，所以
$$
       \langle U_i^2\rangle_\mu
        =\mathbb E_\mu \frac{1/2+\sum_C k_i(C)/a_C}{\alpha+k_i},
$$
$k_i(C)$ 是在 $i$ 处的到访数。两种算法对 $U_i^2$ 和常数一插入都能逐个 $k_i$ 成立，因为它只读该点的入射边副本数。因此在 (3) 的两种算法中先乘 $\alpha+k_i$ 再平均、求和，得 (2) 首式。

对末项，临时把每条时间正边 $ij$ 上的参数写为 $(\mu_i+\mu_j)/2$，在常表处对 $\mu_i$ 微分。拆开点 $i$ 时，只有上述回段参与。每条回段的总参数关于 $\mu_i$ 的导数 $d_\gamma$ 只计首尾两步，各计带号的一半，故 $|d_\gamma|\le1$。$w_\gamma=0$ 时导数为零，无需对零因子取对数。其余段对对数配分的贡献是
$$
     \mathbb E_\mu\sum_{\gamma\ \mathrm{有标记}}
                           d_\gamma\coth(\mu w_\gamma/2).
$$
逐点取绝对值上界再相加即可。

## 至少四分量时的另一个减项

若 $N\ge4$，另取 $P^\perp$ 中的二维平面 $Q$，记 $r_i=|Q s_i|^2$。用[实场的垂直圆周公式](../neutrality/thermal.md#一个固定平面的余项)中普通零偏移的
$$
          B_i(r)=\partial_{r_i}\log Z_2(r),\qquad
          D_2=V^{-1}\sum_i(\langle B_i(r)\rangle_0-\langle B_i(r)\rangle_\mu).
$$
此时
$$
                \boxed{\quad\partial_x g_V=\overline t-D_2 .\quad}  \tag{4}
$$
给定单点拆开图和标记，$a_i=1-r_i$ 服从 $\mathrm{Beta}(\alpha-1+t_i,1)$。故其在一处的端点密度是 $\alpha-1+\mathbb E_\mu t_i$。可用非负项逐项计算，或由有限作用的连续性取极限。用 $a_i$ 乘整表密度并在该坐标上分部，球面先验的幂给 $\alpha-1$，$Q$ 之外的块给该点入射副本数的一半，只计对应块。圆周项为 $-a_i B_i$，拆成 $r_i B_i-B_i$，首项补回另一块的入射数。最后减去 $\mu=0$ 的式子即得 (4)。在此无需比较两份半径律的随机序。

## 沿等增压曲线的实际温度限制

给定 $u>0$，令 $s_V(x,u)>0$ 为 $g_V(x,s_V)=u$ 的唯一解，$s(x,u)$ 是体压强的对应解。有限图的 $g'_V>0$，体压强偶凸、超线性，故在正水平的逆函数均无歧义。对每个固定 $x,u$ 有 $s_V\to s$，由压强逐点收敛及严格夹逼。用
$$
       R_V(x,\mu)=\frac{\Omega-ND}{g'_V}
$$
或 (4) 的等价分子。在任何固定对数温区 $[a,b]$ 上，
$$
 \boxed{\begin{aligned}
       \lim_V \int_a^b R_V(x,s_V)\,dx
                    &=s(a,u)-s(b,u),\\
       \lim_V \int_a^b R_V(x,s_V)\,\frac{dx}{s_V}
                    &=\log\frac{s(a,u)}{s(b,u)}.
       \end{aligned}}                                               \tag{5}
$$
有限图由隐微分直接成立。两式只对端点取极限，不要求体极限偏导处处存在。由[化学势的二次上界 (4)](../../../ising-to-o-n/work/continuity/density-energy.md#一扇区和横截面的拼接)，正紧温区上小 $u$ 均有 $s_V\gtrsim\sqrt u$。在有限图直接对配分积分取绝对值即得同一上界，故 $u$ 固定后，(2) 中 $\mu=s_V$ 时的双曲正切一致趋一。

* 取 $a=\log\beta_*$，若 $\beta_*<\beta_c$，可取任一 $b\in(a,\log\beta_c)$。由[三次对数下界](../neutrality/tile.md)，(5) 首行右端至多为 $C u^{1/3}\log^{2/3}(2/u)$。因此在每个这样的温带内、每个充分小的 $u$ 上，充分大周期中总有温度使
  $$
      ND\ \ge\ (1-C_{a,b}\,u^{1/3}\log^{2/3}(2/u))\Omega
                       \qquad(\mu=s_V(x,u)).
  $$
  (4) 中可同时要求 $D_2$ 与 $\overline t$ 满足同一式。只需取被积函数不大的同一点，再用 (1)、(2)。没有要求 $e^b\in\mathcal D_N$。
* 若 $e^a$ 有序而 $e^b$ 无磁化，按[全分量刚度判别](../../../ising-to-o-n/work/uniform-phase-diagram/ordering/stiffness.md#结论)，$s(a,u)\asymp\sqrt u$ 且 $s(b,u)/\sqrt u\to\infty$，故 (5) 第二行的极限在 $u\downarrow0$ 时趋于负无穷。因此若能沿所有足够小正水平证明 $ND\le\Omega+C(x)s_V g'_V$ 且 $C$ 在所取区间可积，就能排除这一重入。该条件也可仅在正的有序分支内取固定闭子区间，但此时须在整个分支至候选右端共用同一个可积函数，再用[分支端点的刚度](../thermal/euler.md#定向的核)趋零。

还可以在首行改取 $\int ds/\eta(s)$ 为原函数。若在假设无磁化的温区 $[\beta_*,e^b]$、一切小 $\mu$ 有
$$
                    ND\le (1-\eta(\mu))\Omega
$$
且正连续的 $\eta$ 满足 $\int_0^c ds/\eta(s)<\infty$，则已矛盾。这里要求固定小水平后所有充分大周期均适用。因为起点 $s_V(a,u)$ 随 $u$ 趋零且在适用区内严格下降，故沿整个温区都在适用区内，原函数下降至少 $(b-a)/2$，矛盾。可取 $\eta(\mu)=c_0\mu\log^{1+\epsilon}(2/\mu)$。用 (4) 时同样适用。仍缺这两种真实能量损失的反向估计。
