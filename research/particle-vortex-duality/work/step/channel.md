# 任意长方柱中的确定场与短回路

**研究推导，待复核。** 为[柱内整数点表的稀释下界](strip.md)处理确定性代价。高层真正需要有界面系数的只有切去各源点势后的一份缓变场。整张柱的长宽比无上界。

## 几何

固定原 GG 选数，$\epsilon=d5^{-N}$，$g_N=e\sqrt\epsilon$，$C=e^2/(4\pi^2)$。在一根格坐标轴周围取任意中性整数点表 $q=\sum_i b_i\delta_{p_i}$，合并同位并删去零荷，满足
$$
    \sum_i |b_i|\le K n,\quad L=\sqrt n\to\infty,\quad D/L\to\infty,
    \qquad |\epsilon p_{i,0}|\le K D,\quad
                         |\epsilon p_{i,\perp}|\le K L .
$$
$p_i$ 按对偶点记，公共平移不影响结论。无需最小物理间距或局部增长条件。轴向累计荷为 $Q(u)=\sum_{\epsilon p_{i,0}<u}b_i$。辅助参数 $T\ge 2+K$ 暂固定，$R=T L$。记 $V=R^2 D$，取长 $O(D)$、横向边长 $O(R)$ 的柱，留 $cR$ 的支撑余量，所有几何倍数与 $T$ 无关。

记 $G=G_{\mathbb Z^3}$，$u=-D_{\rm lat}Gq$，$U=2\pi\ast^{-1}u$。格步外差分为 $D_{\rm lat}$，不除格距。存在柱内紧支的真实面和键势
$$
  F=2\pi\ast^{-1}(u^{\rm in}+W)
    =D_{\rm lat} A+2\pi\ast^{-1}\mathfrak s,\qquad
     \partial\mathfrak s=q .
$$
$u^{\rm in}$ 是紧支对偶梯度，$W$ 是紧支对偶键。令 $B$ 是用物理格距 $\epsilon$ 把 $W/\epsilon^2$ 逐方向按起点分片常值延拓的场。则
$$
 \boxed{\begin{aligned}
   \|B\|_\infty&\le c_1 n/R^2,\qquad
        \|\nabla_{\rm lat} W\|_\infty\le c_1\epsilon^3 n/R^3,\\
   \int |B|&\le\int_{\mathbb R}|Q(u)|\,du+c_1 nR,\\
   \|u-u^{\rm in}\|_2^2&\le c_1\epsilon n^2/R .
 \end{aligned}}                                                       \tag{1}
$$
第一、二行的常数独立于 $T$。于是
$$
         \frac{\|F\|_2^2-\|U\|_2^2}{2g_N^2}
                  =\frac1{2C}\int|B|^2 + o_T(nD) .                 \tag{2}
$$
$o_T(nD)$ 指固定 $T$，在 $N,n,D/L\to\infty$ 任意联动下除以 $nD$ 趋零。

## 沿轴运送切口上的余荷

取 $r=\lfloor R/\epsilon\rfloor$，对每枚点单独置
$$
     \phi_i=b_iG(\cdot-p_i),\quad
     \gamma_i=-D_{\rm lat}(\chi_i\phi_i),\quad
     \chi_i(x)=\chi((x-p_i)/r).
$$
$\chi$ 固定光滑，在单位立方内为一，两倍立方外为零。令 $u^{\rm in}=\sum_i\gamma_i$。由格 Green 核的一次反比及有差分的估计，
$$
  |\gamma_i(x)|\le c_2 |b_i|(1+|x-p_i|)^{-2}
               \mathbf1_{\{|x-p_i|_\infty\le 2r+2\}},\qquad
   \|{-D_{\rm lat}\phi_i}-\gamma_i\|_2\le c_2 |b_i|/\sqrt r .
$$
最后一式逐点使用[截势的自尾 (6)](residue.md#截去每一枚势的内部)，不要求支撑不交。求和给 (1) 末行。$\alpha_i=b_i\delta_{p_i}-\partial\gamma_i$ 的和为 $b_i$，支在切口带，且
$$
        \|\alpha_i\|_\infty\le c_3|b_i| r^{-3},\qquad
        \|\nabla_{\rm lat}\alpha_i\|_\infty\le c_3|b_i| r^{-4}.
$$
这是二阶乘积公式在 $\phi_i$ 调和处的估计，另一次差分用同一[格核差分界](../gauge/chart.md#紧支弦的极限)。

将对偶点坐标写成 $(j,y_1,y_2)$。选用非负的横向剖面 $\eta(y)=\eta_1(y_1)\eta_2(y_2)$，每个一维表取固定光滑概率密度按 $r$ 缩放采样再归一，总和为一，支在 $[-3r,3r]$。记 $a_i(j)=\sum_y\alpha_i(j,y)$，$a_i'(j,y_2)=\sum_{y_1}\alpha_i(j,y)$，撇号在此表示边际。取
$$
 \begin{aligned}
    W_0(j,y)&=\eta(y)\sum_i\sum_{l\le j}a_i(l),\\
    W_1(j,y)&=\sum_i\sum_{l\le y_1}
           [\alpha_i(j,l,y_2)-\eta_1(l)a_i'(j,y_2)],\\
    W_2(j,y)&=\eta_1(y_1)\sum_i\sum_{l\le y_2}
           [a_i'(j,l)-\eta_2(l)a_i(j)] .
 \end{aligned}
$$
散度按流出为正，故 $\partial W=\sum_i\alpha_i$。三份表紧支，第一份使用总荷为零，后两份用各横向括号总和为零。由上面各界立刻有 $\|W\|_\infty\le c_4 n/r^2$、$\|\nabla_{\rm lat}W\|_\infty\le c_4 n/r^3$。第一份改为 $\eta(y)Q((j+1/2)\epsilon)$ 时，各点的累计值只在轴向 $O(r)$ 格步内改变 $O(|b_i|)$。后两份也只按每点 $O(r^3)$ 个站、每站 $O(|b_i|/r^2)$ 累加。乘 $\epsilon$ 后总计至多 $c_5 nR$。$\eta$ 非负归一，故第一份主项的绝对积分正是 $\int|Q|$，给 (1)。

在稍大的柱内用整数路径连到固定基点，得 $\mathfrak s$。$u^{\rm in}+W-\mathfrak s$ 是有限支撑闭的一链，在该长方盒内可填以实二链。转回原格即得 $A$，未控制它本身的大小。$F-U$ 是平方可和闭面，与 $U$ 正交。由 (1)，$\|W\|_2^2/\epsilon\le c_6 n(D+R)/T^2$，$\|u-u^{\rm in}\|_2^2/\epsilon\le c_7 n^2/R=o_T(nD)$。展开 $\|F-U\|_2^2$ 并用 Cauchy 即得 (2)。


## 各层的支撑和场量

$h$ 是任意充分大且固定的停止高度，$h\le j\le N$，$a_j=d5^{-j}$、$s_j=a_j/\epsilon$、$g_j=e\sqrt{a_j}$、$\ell_j=-\log g_j$。取 $u_{j,x}$ 为[正常球的场量](field.md#例外行和确定核)。在定义它的半径 $O(\ell_j)$ 粗格球中，仅对 $2\pi\ast^{-1}u^{\rm in}$ 取同一读数，记为 $\gamma_{j,x}$，有荷时取一。则
$$
 \begin{aligned}
     u_{j,x}&\le \gamma_{j,x}+c_8 a_j^2/T^2,\\
     \#\{\gamma_{j,x}\ge v\}
          &\le c_9(n^{3/2}v^{-3/2}+n\ell_j^3)\qquad(0<v\le1),\\
     \sum_x\gamma_{j,x}
          &\le c_{10}n(\ell_j^3+R/a_j).
 \end{aligned}                                                       \tag{3}
$$
上界第一行的第二项只用在支撑的固定倍扩大内。对每枚点距 $O(\ell_j)$ 个粗站内直接按一计，其余处 $\gamma_{j,x}$ 由各点的粗格平方反比核之和控制，且每点只累加到粗格距离 $O(R/a_j)$。应用[集合上的一次界 (2)](measure.md#弱三半次计数)得第二行，对各点直接按壳求和得第三行。因此扩大后例外站数至多 $c_{11}n^{3/2}\ell_j^k$，且
$$
                    \sum_x u_{j,x}^2
                   \le c_{12}(n^{3/2}\ell_j^k+a_j V/T^4).
                                                                    \tag{4}
$$
这里 $k$ 固定。每层活跃几何只需体积 $O(V)$ 的柱，没有 $D^3$。

## 细层复标量行列式

记 $d_{>h}(F)$ 为[确定复行列式](../determinant/local.md#结论)在给定紧支表上的层和，先取热力学极限。按[强磁树规则](../determinant/pin.md#允许较强磁场的树规范)定相。令 $a=a_h,\ell=\ell_h,s=a/\epsilon$，则
$$
    \boxed{\quad d_{>h}(F)-\mathcal D(q)
                    \le c_{13}\, a\ell^k V+o_{T,h}(nD) .\quad}      \tag{5}
$$
$k$ 可取充分大的固定数。此处只须上界，$\mathcal D(q)$ 为真实无限格 Coulomb 面的完整无质量行列式。$o_{T,h}$ 固定 $T,h$ 后按 (2) 的内极限读取。

确实按[软钉分解 (8)](../determinant/pin.md#软钉修正的局部极限)，
$$
         d_{>h}(F)
           =\sum_{l\ge1}\frac{w_s(l)}{l}A_l(F)+\sum_E p_s^F(E),
                 \quad 0\le w_s(l)\le\min(1,c_{14}e^{-cl/s^2}).
$$
$A_l$ 是实际格桥的根点和。$F-U$ 的实原始势可取紧支 $A$ 和同一有限弦的 Coulomb 势之差，在每张表都平方可和。由[桥的面积界](../gauge/coulomb.md#闭游走的充分条件)和 (2)，
$$
          A_l(F-U)\le c_{15}\sqrt l\,\epsilon nD,\qquad
          A_l(U)\le c_{16} n^{3/2}.
$$
后式只用[总变差的任意长度界](../localcost/long.md#任意长度的真实格桥)，不用支撑半径。故两份加权短时和之差的绝对值至多
$$
          c_{17}\left[a nD+\sqrt{a nD\, n^{3/2}}\right].
$$
这是先在每个长度用相位平方和的 Cauchy 再按 $w_s(l)/l$ 求和。$U$ 的加权和至多 $\mathcal D(q)$。

每块 $p_s^F$ 一致有界。在正常球留足余量时，按[软钉密度的二阶估计](../determinant/pin.md#远区的软钉密度)的证明，截在 $O(\ell)$ 块内取真面小势，给出 $c_{18}\ell^k u_{h,x}^2+O(g_h^J)$。事实上树投影和磁差分的缩放改动至多 $c_{19}\ell u_{h,x}$，迹在零处为偶。用 (4) 和 $O(Va^{-3})$ 的总站数求和。在支撑扩大柱之外按[带隙截断](../determinant/pin.md#软钉修正的局部极限)用至支撑的指数尾，累计为 $O(Va^{-3}e^{-cR/a})$。$J$ 可预留充分大，故得到 (5)。


## 完整乘子与逐点乘子

只在本节再假设
$$
                   E_{\rm abs}
                     =\sum_{i\ne j}\frac{|b_i b_j|}
                                     {|\epsilon p_i-\epsilon p_j|}
                                    <\infty .
$$
以下估计保留此量，因此在紧挨的格点并不自动给小余项。用[逐点读数](atom.md#真实配分的逐点乘子)，有
$$
 \begin{aligned}
     \left|\log\frac{\Xi^\#(1)}{\Xi^{\rm pt}(1)}\right|
       &\le c_{20}
                 \left[E_{\rm abs}+n^{3/2}(1+\log(2+D/L))\right].
 \end{aligned}                                                       \tag{6}
$$
Maxwell 交叉由 $G(p)\le c_{21}/(1+|p|)$。标量部分先作[时长一的单点截止 (9)](atom.md#时间积分和空间扣除)，在 $t_l=l\epsilon^2/3\le1$ 时直接用[逐对上界 (5)](atom.md#一对相位的两种界)，平方反比卷积给 $O(E_{\rm abs})$。在 $1<t_l\le (D/L)^2$ 用 $A_l(U)\le c_{16} n^{3/2}$。余下按[中性长时界](../determinant/field.md#两端的时间界)，物理时长在该界中改成 $t_l/(D/L)^2$。确实将物理格距改读为 $\epsilon L/D$，就有物理支撑直径 $O(L)$，无量纲格步 Coulomb 相位不变，全部连接串带重数格长至多 $c_{22} nD/\epsilon$，这正是该引理需要的上界。得 $A_l(U)\le c_{23}n^{3/2}D/(L\sqrt{t_l})$，累加即可。

因此 $E_{\rm abs}=o(nD)$ 足以省去两种定标间的差。特别地，若各点保持固定正物理间距，且每物理球半径 $r$ 的总绝对荷至多 $c_{24}(1+r^2)$，则 $E_{\rm abs}=O(n^{3/2})$，因为到每点的距离倒数加权和在 $L$ 内按壳算至多 $O(L)$，在 $L$ 外按所有点也至多 $O(n/L)$。在 $D/L\to\infty$ 的任意速度上，(6) 除以 $nD$ 都趋零。


另有不使用 $E_{\rm abs}$ 的有符号版本。记
$$
      \tau=\frac1{\epsilon nD}\sum_i\frac{b_i^2}{d_i},
        \qquad
      \Gamma=\frac1{2c_N nD}\sum_{i\ne j}b_i b_j G(p_i-p_j),
$$
$d_i$ 为最近邻的最大范数格步距离。则
$$
 \boxed{\quad
      \left|\log\frac{\Xi^\#(1)}{\Xi^{\rm pt}(1)}
                            -nD\,\Gamma\right|
          \le c_{25} n^{3/2}
               \left[1+\log(2+D/L)+\log(1+\tau+\Gamma^+)\right] .
 \quad}                                                              \tag{7}
$$
只要在小时间用[有符号短回路 (9)](residue.md#把短回路限制在闭面盒)。该式的 $L$ 取此处的 $\sqrt n$，故其 $B$ 取 $1+(D/L)(\tau+\Gamma^+)$。该页 (6)–(9) 的证明只用局部格步盒及总变差上界，不要求全部位置在 $O(L)$ 物理盒内。积分到时长一得 $O(n^{3/2}(1+\log B))$。上端仍用 (6) 的长时界。故最近邻费用 $\tau$ 有界时，$nD$ 归一后的两种定标差等于 $\Gamma+o(1+\Gamma^+)$，不须控制无符号交叉能。
