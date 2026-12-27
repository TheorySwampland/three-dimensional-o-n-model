# 有号磁窗按实际方差归一后的矩界，只付支集大小的幂

**研究推导，待复核。** 有限零场铁磁单位球面图，整数 $d\ge2$，不用度数、耦合强度和体积上界。用[两端角核递增且对数凹](../../../ising-to-o-n/work/longitudinal-zero/terminal.md)及给定绝对值后的 Ising 簇号分解。最后接[单列平方公式](column.md)和[平方窗](ridge.md)。单点的确定半径可吸收到耦合和窗系数。

## 矩界

写 $F_v=\sum_i v_i s_i$，其中 $v$ 是任意实列，支在 $m\ge1$ 个位置。则
$$
   \boxed{\qquad
      \|\,|F_v|\,\|_{L^p}
          \le C_d m^3\sqrt p\,\|\,|F_v|\,\|_{L^2}
                      \qquad(2\le p<\infty).
        \qquad}                                                    \tag{1}
$$
右端仍是原有号窗的实际二阶矩。特别在耦合任意大、同一窗内多种尺度的抵消同时发生时也适用。下面还给出沿两点差分解该窗的代价。这个证明未把 $m$ 换成一种符号的点数。

## 两点尺度

设 $\delta_{ij}^2=E|s_i-s_j|^2$。对 $i\ne j$，令 $x=s_i\cdot s_j,\ t=(1-x)/2,\ \alpha=(d-1)/2$。则 $t$ 的密度正比于
$$
                    t^{\alpha-1}(1-t)^{\alpha-1}K(1-2t),
$$
其中 $K$ 是正的对数凹递增角核。取 $b$ 为 $K(1-2b)=K(1)/2$ 的首点，不存在则取一。在 $0\le t\le b$ 上，角核至少是峰值的一半，在全区间上至多是 $2e^{-(\log2)t/b}$ 乘峰值。由此配分除以峰值后与 $b^\alpha$ 可比，$Et\asymp_d b$。确实下界只需 $[b/4,b/2]$，上界在 $[0,1/2]$ 用指数积分，在 $[1/2,1]$ 直接提出 $2e^{-(\log2)/(2b)}$。同理 $E e^{ct/b}\le C_d$ 对充分小的绝对常数 $c>0$ 成立。对 $0<u<1$ 还有
$$
       \Pr(t<u^2 b)+\Pr(1-t<u^2)\le C_d u^{d-1}.
$$
首项直接积分，第二项用角核单调而与先验比较。因此
$$
 \begin{aligned}
      \|\,|s_i-s_j|\,\|_{L^p}&\le C_d\sqrt p\,\delta_{ij},\\
      \Pr\left\{\frac{\delta_{ij}+|s_i-s_j|}{\sqrt{1-x^2}}>R\right\}
                                  &\le C_d R^{-(d-1)}\qquad (R\ge1).
 \end{aligned}                                                       \tag{2}
$$
第二行在 $t\le1/2$ 与 $t>1/2$ 分别用前述两个端点界。

## 同一张平面图上的各根垂线

独立取 Haar 正交二标架，投影坐标写作 $z_i=r_i e^{\mathrm i\theta_i}$，其模非零几乎处处。对每对点定义
$$
        R_{ij}=\frac{\delta_{ij}+|s_i-s_j|}
                     {r_i r_j|\sin(\theta_i-\theta_j)|}.
$$
则 $\Pr(R_{ij}>R)\le C_d/R$。在 $d=2$ 时正是 (2)。$d\ge3$ 时，分母为 $\sqrt{1-x^2}$ 乘两个平面间面积投影比 $D$。给定所有自旋，$D$ 分布不依赖它们，且 $\Pr(D<u)\le C_d u$。事实上先将第一根随机轴投到两自旋所张平面，长度 $a$ 满足 $E a^{-1}<\infty$，因为 $a^2$ 服从 $\operatorname{Beta}(1,(d-2)/2)$。在该平面上与这一投影正交的方向仍垂直于第一根随机轴，第二根轴在这个方向上坐标的绝对值小于 $v$ 的概率至多 $C_d v$。该坐标的绝对值乘 $a$ 即 $D$。结合 (2) 中比值的一阶矩得证。

令 $E_*$ 是所有 $R_{ij}\le C_d' m^2$ 的事件，固定足够大 $C_d'$，则
$$
          \Pr(E_*)\ge1/2,\qquad E[\mathbf1_{E_*}\sum_{i<j}R_{ij}^2]
                                                \le C_d m^4.       \tag{3}
$$
取随机平面内垂直于第 $o$ 点投影的单位向量 $\xi_o$，符号任取。置
$$
         B_o=\sum_i v_i |s_i\cdot\xi_o|
                    =\sum_i v_i r_i|\sin(\theta_i-\theta_o)|.
$$
则
$$
                       E B_o^2\le m\, E|F_v|^2 .                     \tag{4}
$$
为证，给定 $s_o$，该垂线在 $s_o^\perp$ 中均匀且独立于其余自旋。固定这根轴，给定其余各点对轴的正交投影，轴坐标的符号构成零场铁磁 Ising 图，钉住的 $s_o$ 不给符号场。再给定开边簇，簇号独立公平。$B_o$ 是各簇内 $v_i|s_i\cdot\xi_o|$ 的和再求和，至多有 $m$ 个非零项。其平方不超过 $m$ 乘簇内和的平方和，后者就是 $|\xi_o\cdot F_v|^2$ 的簇号平均。取回全部期望即证。截断事件 (3) 没有放进这一条件号平均。

## 圆上的有号插值

先有 $m\ge2$ 个支点。给定任意实表 $|f_i|\le1,\ |f_i-f_j|\le\delta_{ij}$。以下在同一个样本与平面上将这个表写为一根线性轴和上述各垂线的绝对值之和。

把 $\theta_i$ 按模 $\pi$ 排在周长 $\pi$ 的圆上。若有间隙长于 $\pi/2$，取它的一个端点 $a$，否则任选一点 $a$。置
$$
        c=f_a s_a,\qquad \phi_i=(f_i-c\cdot s_i)/r_i .
$$
有 $\phi_a=0$，且
$$
            |\phi_i-\phi_j|\le 3R_{ij}|\sin(\theta_i-\theta_j)| .
$$
确实分子差至多 $\delta_{ij}+|s_i-s_j|$，分子绝对值至多二，而 $|r_i-r_j|\le |s_i-s_j|$。

在相邻两点 $i,j$ 的间隙上取满足 $\phi''+\phi=0$ 的插值。间隙长为 $l$ 时左导数为 $(\phi_j-\phi_i\cos l)/\sin l$，右导数同理。若 $l\le\pi/2$，两端导数绝对值至多 $3 R_{ij}+|\phi_i|+|\phi_j|$。若 $l>\pi/2$，一端为零，两端导数绝对值都不超过 $3R_{ij}$。记每个节点处导数跳量的一半为 $\beta_i$。由 $|\phi_i|\le3R_{ia}$（$i\ne a$）及每个点只接两个间隙，
$$
     \sum_i\beta_i^2\le C\sum_{i<j}R_{ij}^2,\qquad
        \phi(\theta)=\sum_i\beta_i|\sin(\theta-\theta_i)|.
$$
第二式因两侧有相同的导数跳量，差是处处解 $\phi''+\phi=0$ 的 $\pi$ 周期函数，只能为零。代回原表得
$$
                 \sum_i v_i f_i=c\cdot F_v+\sum_o \beta_o B_o .
$$
该等式逐样本成立，系数允许读全图。取绝对值乘 $\mathbf1_{E_*}$，对两组系数用 Cauchy，再由 (3)、(4) 得到
$$
       \boxed{\qquad
         \sup_{f}\left|\sum_i v_i f_i\right|
                         \le C_d m^3 (E|F_v|^2)^{1/2}.
        \qquad}                                                     \tag{5}
$$
$m=1$ 时直接成立。

## 两点差及单列

(5) 左端是将 $v$ 分成单点及两点差的最小代价。确实单位球是 $\pm e_i$ 及 $\pm(e_i-e_j)/\delta_{ij}$ 的凸包，其极集恰是所列的 $f$。各生成元相应磁读数的 $L^p$ 范数由 (2) 至多为 $C_d\sqrt p$。按此凸分解和三角式即证 (1)。

取[单列的隐藏块](column.md)及 $A=vv^{\mathsf T}$，$K=E TT^{\mathsf T}$ 为该块的一列协方差。旋转对称给
$$
       V=3W-(v^{\mathsf T}Kv)^2,\qquad
           W=\frac{E|F_v|^4}{d(d+2)}\le C_d m^{12}(v^{\mathsf T}Kv)^2 .
$$
故 $V\le(3-c_d m^{-12})W$，逐张条件图成立，列可以读可见表。对[平方窗](ridge.md)也可以把 $t=\sum a_i z_i^2$ 的系数换成至多 $m$ 个非零的任意实数。在该文 (2) 中逐表用 $v_i=a_i z_i$ 和上式，得
$$
                 \|\widetilde L H(t)\|_2^2
                         \le C_d m^{12}\|L H(t)\|_2^2 .
$$
若 $m=n^{o(1)}$，两处代价均次幂小。这里只处理指定窗及秩一项，未得到任意有号 Hessian 的比较。
