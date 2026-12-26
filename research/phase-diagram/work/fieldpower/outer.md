# 把平移不变的两枚外腿移到临界零场的一个小盒

研究推导，待复核。三维最近邻铁磁单位球面，任意固定整数 $N\ge2$。用 $z=X+\mathrm i Y$，取偶周期磁化率起点 $\beta_*$ 的零场平移不变态 $\pi$。记
$$
  g_l=\pi(z_0\bar z_{l e_1}),\quad
  b_l=\sqrt{\pi(z_0^2\bar z_{l e_1}^2)},\quad
  X_r=\sum_{x\in Q_r}\pi(z_0\bar z_x).
$$
固定 $3/2<\rho<3$，令
$$
     B(r)=\max_{1\le l\le r}(l/r)^\rho b_l,\qquad
     m(r)=r^3 B(r),\qquad \theta_r=m(r)/X_r .
$$
这些量始终只在 $(\beta_*,0)$ 计算。下面控制的外腿可以来自另一温度、非零实场，或者来自整座有限周期的均匀和。只要求观测盒比温差、场及周期倒数共同允许的尺度小，不要求两份磁化率可比。

## 真实正场与真实零场

在边长 $L$ 的偶周期上取逆温 $\beta$、齐次场 $hX$，写 $M=\langle X_0\rangle_{\beta,h}$。有常数 $\kappa,c,C>0$ 使在
$$
              r\le c (|\beta-\beta_*|+h+L^{-1})^{-\kappa},
                      \qquad r\ge1,                                 \tag{1}
$$
且括号内的量充分小时，
$$
 \boxed{\begin{aligned}
    0\le\langle z_0 z_j\rangle_{\beta,h}
              &\le C\theta_r M^2
                         &&(h>0,\ |j|_1\le1),\\
    0\le\langle z_0 z_j\bar z_\Sigma^2\rangle_{\beta,0}
              &\le C\theta_r\langle z_0\bar z_\Sigma\rangle_{\beta,0}^2
                         &&(h=0,\ |j|_1\le1).
 \end{aligned}}                                                     \tag{2}
$$
$\Sigma$ 表全部格点权一。第一行左端是 $\langle X_0 X_j-Y_0Y_j\rangle$。特别在第一行先送周期至无穷，可在体极限中用 $r\le c'(|\beta-\beta_*|+h)^{-\kappa}$。无需分辨这个 $\beta$ 的发散性。

## 两次使用同一枚外腿

在 $h>0$ 时添加一个公共球面点 $o$，以强度 $h$ 接到每个原格点，整图取零场。$h=0$ 时直接用原周期。现在记该图上的
$$
    F(u,v)=\langle z_u\bar z_v\rangle,\qquad
                H_{uv}(x)=\langle z_x^2\bar z_u\bar z_v\rangle .
$$
指标可为具有非负权的线性和。取 $w=o$ 或 $w=\Sigma$，分别用于有场或零场。写 $f=F(x,w)$，在原格点上与 $x$ 无关。将[三角式 (1)](../../../ising-to-o-n/work/large-charge/labelexchange.md#三角不等式)用在 $H_{uv}(0)$，以 $y$ 作中间点，平方后有
$$
      F(0,y) H_{uv}(0)
           \le 2 F(0,u) H_{yv}(0)+2 F(0,v) H_{yu}(0).
$$
这正是[一访换近端 (3)](../../../ising-to-o-n/work/non-gaussianity/twoplane/average.md#从近端换到一座可平均的盒)的第一行。现在分别对 $u,v$ 按 $w$ 求和，得到
$$
       H_{ww}(0)\sum_{y\in Q_r}F(0,y)
                       \le 4 f\sum_{y\in Q_r}H_{wy}(0).             \tag{3}
$$

用下节的[弱腿一次矩](../../../ising-to-o-n/work/non-gaussianity/twoplane/weak.md#任意有限分量原图上一根弱腿的时间矩)，取 $D=Q_{2r}$。常数吸收实腿与复腿的倍数，给
$$
   |Q_r|\sum_{y\in Q_r}H_{wy}(0)
       =\sum_{x\in Q_r}\sum_{y\in x+Q_r}H_{wy}(x)
       \le\sum_{x,y\in D} H_{wy}(x)\le C |D| f\,m(r).               \tag{4}
$$
等号用到外腿平移不变。这里 $m(4r+1)\le C m(r)$ 由轴向二荷不增。又由下节，在 (1) 有 $\sum_{Q_r}F(0,y)\ge X_r/2$。合并即得 $H_{ww}(0)\le C f^2\theta_r$。

近邻处用同一图中
$$
        \langle z_i z_j\bar z_w^2\rangle
                        =8\langle X_i Y_j X_w Y_w\rangle
                        \le C H_{ww}(i) .
$$
等号由整体转动和四阶张量缩并，两个 $w$ 相同。比较用[移动单个实标签 (2)](../../../ising-to-o-n/work/non-gaussianity/twoplane/current.md#移动单个实标签)将 $Y_j$ 移到 $i$，只需 $i$ 的度及邻边强度有界，$o$ 的度不限。$w=\Sigma$ 时先对每个加数移动再求和。

取 $w=o$ 时，条件于 $s_o$ 后旋转场轴，得
$$
      f=\frac2N M,\qquad
        \langle z_i z_j\bar z_o^2\rangle
          =\frac{8}{N(N+2)}\langle z_i z_j\rangle_{\beta,h}.
$$
后式因条件二阶张量为单位阵与 $s_o s_o^{\mathsf T}$ 的线性组合，后一个系数是正场下平行和垂直二点之差，且 $\mathbb E|z_o|^4=8/(N(N+2))$。这就证明了 (2)。

## 弱腿一次矩的统一范围

说明如何使用原图的[弱腿时间矩 (1)–(3)](../../../ising-to-o-n/work/non-gaussianity/twoplane/weak.md)。该处固定临界点，先取充分大周期。本处允许 (1) 中的变动。只须下列局部事实。对任一固定常数 $C_0$、标签数上限 $n$ 和 $J<\infty$，(1) 中的常数可取到使所有在原格点中直径至多 $C_0 r$ 的**不含外腿**的平衡荷表，其期望和 $\pi$ 的期望之差至多 $\epsilon r^{-J}$，其中 $\epsilon>0$ 任意预定。

确实，记 $u=|\beta-\beta_*|+h+L^{-1}$。在边长约 $L/2$ 的内盒取有场周期边缘及 $\pi$ 边缘。逐边有界和 DLR 给每点相对熵至多 $C u$。由[整盒输运 (2)](../sampling/sparse.md#结论)，两者可耦合到平均每点失配概率不超过 $C u^\eta$，$\eta>0$ 固定。对标签图案在此盒内的平移求平均，因两律平移不变，每份期望差至多 $C n u^\eta$，只需 $C_0r\le L/8$。鬼点图中只读原格点的平衡荷表时，要对场轴作球面平均，同一估计对所有场向一致。取 $\kappa$ 足够小即得局部事实。由[普通轴值下界 (3)](../../../ising-to-o-n/work/periodic-threshold/chord.md)还有 $g_l\gtrsim l^{-2}$。这已保证 (3) 左侧分母的比较。

现取固定奇数 $k\ge3$ 使 $k(3-\rho)>3$。在弱腿时间矩的证明中，先用临界全格值选择辅助距离及胞内辅助腿。所有不含 $w$ 的比较可保留固定倍率。详列需要的量如下。

* 该文 (3) 中的 $A,D_0^2\gtrsim r^{-2}$，$V\gtrsim r^{-3}$，后者用[真二荷轴下界 (1)](../../../ising-to-o-n/work/non-gaussianity/twoplane/current.md)。相应 $U=V D_0/\sqrt A\gtrsim r^{-4}$。在所有用到的子胞中 $B(l)\gtrsim r^{-\rho}$。这些都是按临界读数选定的尺度数。
* 辅助偶极分母使用 $\gtrsim A^{(k+1)/2}$。换出 $w$ 后的第一张表只用该文两种输出的局部上界 $C A U^k$、$C D_0^2 U^{k-1}$。另一张表在抽普通配对时，用到局部二点上界 $C A$ 及局部三点上界 $C A V$。这些有界阶局部期望均可直接用上面的加性误差，取 $J>10(k+1)$ 即可，已计入重复标签。
* 含 $w$ 的表保持实际图值。交换后保留的是 $F(x,w)$ 或 $H_{wy}(x)$，没有对这两项使用加性误差。整图的标签交换和普通桥切口仍适用于附加一点的零场有限铁磁球面。$w=o$ 在分格时不在任何格胞内，所以标记无须避开胞内的这个位置。$w=\Sigma$ 时先逐外端使用，允许外端在胞内。

故该文 (2) 以同一 $B(l)$ 及统一常数成立，余下按该文的[分格自洽](../../../ising-to-o-n/work/non-gaussianity/twoplane/weak.md#分格自洽)得到 (4)。这一步只用一次矩的结论，较高奇数阶用于分格吸收。特别没有用带 $o$ 的两点在外场撤去时的相对收敛。
