# 正下密度的原格面窗与体窗有严格次二次增压

**原格定理，研究推导待复核。** 三维最近邻自由 XY 在 $\beta_\chi$。本页不假设磁场全格距极限、柱曲率界或两个临界点相等。令
$$
  G(x)=\langle z_0\bar z_x\rangle,\quad
  X_R=\sum_{Q_R}G,\qquad a_R^2=X_R/R^3,\qquad
  Y_R=\sum_{x\in Q_R}\langle z_0^2\bar z_x^2\rangle .
$$
以 $K_h$ 表非负纵场下的单分量横向核，$K_0(i,j)=G(i-j)/2$。下标为点名时 $X_i=\Re z_i$。用[整团首段的正幂下界 (2)](../endpoint/power.md)取 $0<\alpha<1/4$ 使 $Y_R\ge R^{4\alpha}$ 对充分大 $R$ 成立。考虑半径集合
$$
  \mathcal R=\{R=2^n:\ Y_R/R^{2\alpha}
                     >Y_{2^j}/2^{2\alpha j}\ \ (0\le j<n)\} .
$$
$\mathcal R$ 在二进指标中有正下密度。

## 结论

对 $R\in\mathcal R$，取 $d=2,3$，$D$ 为任一边长 $R$ 的格点坐标方窗，维数为 $d$。记 $f_D$ 为均匀概率，$F_D=a_R^{-1}\sum_i f_D(i) X_i$。存在固定 $\omega>0$ 使
$$
 \boxed{\begin{aligned}
      h\ge t f_D/a_R
        &\quad\Longrightarrow\quad
       K_h(f_D,y)\le C(1+\min(t,R^d))^{-\omega} K_0(f_D,y),\\
       \sup_y m_y(t f_D/a_R)&\le C a_R\min(t,t^{1-\omega}),\\
       \log E_0 e^{tF_D}&\le C\min(t^2,t^{2-\omega})
                       \qquad (t\ge0).
 \end{aligned}}                                                     \tag{1}
$$
第一行只对全格自由态陈述，可取任意有限支撑的 $h\ge0$。其余两行还允许任意有限自由子图、减边。$D$ 的边长改成任一预先固定的二进倍数 $2^j R$ 也成立，常数可依赖 $j$，指数保持不变。由后两行的单调性还可只用这样的若干个窗覆盖支撑。

置
$$
             \theta=\frac{1-\omega}{2-\omega},\qquad
             \delta=1-2\theta>0 .
$$
记 $W_l$ 为半径 $l$ 的立方格盒外全钉正时中心磁化，$\mathcal T_l$ 是标准固定端柱曲率。同一 $\mathcal R$ 上对固定的二进倍数 $s=2^j R$，
$$
                  \boxed{\quad W_{5s}
                       \le C_j a_R(1+\mathcal T_s)^\theta .\quad}   \tag{2}
$$
这把[次二次增压](../arm/power.md)与[一臂改进](../charge/soft.md)迁移到同一批原格半径。一次向内看任意多层都能使用正比例的折扣，未要求每层都有四阶亏损。

## 每段向内区间都可选层

写 $y_j=\log_2 Y_{2^j}$。$0\le y_j-y_{j-1}\le C$ 由[二荷位置比较](../../switch/visit/macro.md)。因而 $y_j-2\alpha j$ 的历史最大值在前 $n$ 步增加至少 $2\alpha n-O(1)$，每步增加至多固定数，证明了下密度。

叫 $s=2^i$ 可选，是指 $y_i-\alpha i$ 刷新其历史最大值。令 $M_j=\max_{0\le i\le j}(y_i-\alpha i)$。若 $2^n\in\mathcal R$，则对 $0\le k\le n$，
$$
                 M_n-M_{n-k}\ge\alpha k .
$$
事实上 $y_n-\alpha n\ge y_i-\alpha i+\alpha(n-i)$ 对每个 $i\le n$ 成立。故最后 $k$ 档有至少 $c k$ 枚可选半径，增量上界仍是同一个常数。把末端换成 $n+j$，对固定整数 $j$ 只损失 $O(1+|j|)$ 个档。再要求所选指标两两相差至少固定 $L$，仍可留 $c_L k-O_{L,j}(1)$ 个。

## 每枚可选半径的统一折扣

取 $p=(3-\alpha)/2<3/2$。对每个充分大的可选 $s$，由[普通纪录传递及四阶下界 (4)](record.md#同一列的两个性质)，
$$
    X_l/X_s\lesssim(l/s)^{3-p}\qquad(1\le l\le s),\qquad
    -\kappa_4\!\left(\frac{1}{|Q_s|}\sum_{Q_s}X_i\right)
                                                  \gtrsim a_s^4 .    \tag{3}
$$
确实二进内半径满足 $Y_l/Y_s\le(l/s)^\alpha$，其余只改常数。由位置比较及轴值的对数凸性，
$$
       c\le G(x)/a_s^2\le C(s/(1+|x|_\infty))^p
                                \qquad(|x|_\infty\le C_1s) .       \tag{4}
$$
下界先用 (3) 使一个固定小比例内盒的质量不超过 $X_s/2$，故在该比例的轴距上有下界。半个轴距的上界与之相除有界，轴值对数凸即可推到固定倍数。$C_1$ 任意固定。

(3) 的第二项同样适用于每个边长正好 $s$ 的方窗，含平面窗。对体窗先将 $Q_s$ 用固定多个边长 $s$ 的立方窗覆盖。因同色负四阶累积量逐项非负，可放大到这些窗平均的固定倍数之和。逐项用[四个不同磁窗的亏损乘积界 (2)](../virial/four.md#不同方向可以各自付费)，四次型由单个边长 $s$ 的体窗负四阶累积量乘常数控制。再将该体窗写成 $s$ 个平面窗的均匀平均，同一乘积界给平面窗的下界，平均恰抵消四重层数。

因此对这两种方窗 $D_s$，$K_0/a_s^2$ 加权于 $f_{D_s}$ 的行和一致有界，四次迹也一致有界。后者只用 $p<3d/4$，固定根后作四步卷积即可，见[小窗输入](../arm/power.md#每个小窗上的输入)。统一缩小振幅常数，用[任意正场的局部折扣 (2)](../arm/fold.md#结论)，有固定 $e,\lambda,\epsilon>0$ 使
$$
      \max_{i\in D_s}m_i(h)\le e a_s
    \quad\Longrightarrow\quad
    K_{h+\lambda f_{D_s}/a_s}(f_{D_s},y)
                   \le(1-\epsilon)K_h(f_{D_s},y)
                                                   \qquad(\forall y). \tag{5}
$$

## 只在选中层上加场

在边长 $r=2^j R$ 的方窗 $D$ 中逐次二等分各坐标。取前 $k$ 个内档中的可选半径，舍掉有界尺度，保留上述间距 $L$ 的子列。只在保留的层中操作。对于包含给定 $x$ 的每个选中小窗 $D_s$，令 $H_{D_s}$ 是其全部已选严格祖先的场 $\lambda f_{D_b}/a_b$ 之和。由正场横核上界和 Ward，再用[滑动红外 (1)](../../infrared/scale.md#结论与临界点)，
$$
        \max_{i\in D_s}m_i(H_{D_s})
                \le C\lambda\sum_{b>s}^{\rm 选中} a_b
                \le C'\lambda a_s\sum_{l\ge1}2^{-Ll/2}.
$$
第一步的行和只在可选祖先窗内读取。先固定 $L$ 足够大，便能逐层作 (5)。同层小窗可按体积加权求和，因为从母窗到所有选中子窗之间不加任何其它场。在每点 $x$ 只取经过它的支链，设末场为 $H_x$，反复得到
$$
      \sum_{x\in D}K_{H_x}(x,y)
          \le C_{L,j}(1-\epsilon)^{c_L k}
                               \sum_{x\in D} K_0(x,y).
$$
每张 $H_x$ 逐点都不超过 $C_j 2^{d k} f_D/a_R$，因每个祖先 $a_R/a_b\lesssim_j 1$，窗体积比按几何数列求和。选最大 $k$ 使 $2^{dk}\le c_j\min(t,r^d)$，小 $t$ 时直接撤场。由横核沿非负场逐点不增，得到 (1) 第一项。

对 $2^n\in\mathcal R$ 自身也有 (4)。故对任意 $y$，$K_0(f_D,y)\le C_j a_R^2$，在窗外用相同距离分档，远点只需轴值单调。对 $t\le r^d$ 由 Ward 得 (1) 第二行。更大 $t$ 用 $m\le1$，因 $a_R\gtrsim R^{-p/2}$，可缩小 $\omega$ 使 $d(1-\omega)>p/2$。积分得第三行。后两式用 Ginibre 传到有限自由子图。方窗内任意有号向量测试的压强也受同权绝对值的同向测试支配，可逐项按正负角荷展开。

为证 (2)，按[内外环的混合曲率](../charge/soft.md#一臂与软场)，在 $Q_{4s}$ 外固定正，内盒 $Q_s$ 用均匀场 $u=(t/a_R) f_{Q_s}$。若 $v$ 是外钉诱导的场，则
$$
        (t/a_R) W_{5s}\le u\cdot m(u+v)
                        \le u\cdot m(u)+6\mathcal T_s
                        \le C_j t^{2-\omega}+6\mathcal T_s .
$$
末步只需将 $Q_s$ 放进一张边长 $4s$ 的窗。取 $t=(1+\mathcal T_s)^{1/(2-\omega)}$ 即得。

## 增长精度与磁张量

仍取 $R\in\mathcal R$。沿用[增长精度报告](fisher.md#同一精度费用用于面和体)的有限自由子图、周期图、指定距离 $cR$、$\lambda_i=t f_i/a_R^2$、远端真角记录 $V$ 和报告 $\mathcal Y$。这里对观测表只取如下两种情形。

* $d=3$，$0\le f_i\le C_0 R^{-3}$。
* $d=2$，$0\le f_i\le C_0 R^{-2}$ 且支撑在固定多张坐标平面。

两种情形都要求总质量至多一。取固定充分小的二进数 $b=2^{-m}$，只须依赖 $c$，置
$$
                     T=1+\mathcal T_{bR}.
$$
可将 $\omega$ 缩小到使 $\delta<1-p/2$ 且 $\delta<1/2$。则
$$
  \boxed{\quad
   I(\mathcal Y:V)+I_J(\mathcal Y,V)
                 \le C(t T^{1-\delta}+t^{1/\delta}) .
      \quad}                                                       \tag{6}
$$
对双层标准柱另有[同页 (3)](fisher.md#同一精度费用用于面和体)的差核上界，周期立方体有[两道消边 (7)](fisher.md#周期热迹还须控制的部分)，两式均用这里的 $T$。只在额外有 $\mathcal T_R\gtrsim T$ 时，才可用 $t=c_\eta T^\delta$ 保留至少 $(1-\eta)\mathcal T_R$ 的直接贯穿。

对每个固定 $c$，确实可以在 $\mathcal R$ 中再取正下密度子集，使 $T\lesssim\mathcal T_R$。取 $m$ 为三的倍数，由[曲率下跌的总量 (3)](../../continuity/charge-frequency.md#曲率的下跌)及[有限尺度下界](../../lee/series.md#有限尺度判据)，
$$
      \mathcal T_R\ge c_*>0,\qquad
      \sum_{m\le n\le N}
          \left[\log\frac{1+\mathcal T_{2^{n-m}}}
                            {1+\mathcal T_{2^n}}\right]_+
                      \le C_m N .
$$
所以删去对数比超过充分大固定值的指标，只须损失原有下密度的一半。在此子集上 (6) 及上述两项推论均可用同半径的 $\mathcal T_R$。

为核对 (6)，在每个观测点周围取半径 $5bR$ 的盒，$b$ 足够小使盒及邻点不触及原场或 $B$，并能展开为普通格盒。以 (2) 控制盒外钉正的中心读数，以 (1) 放大盒内场至固定多个整窗。因
$$
                  1-\omega=\theta/(1-\theta),
$$
[辅助场 (4)](fisher.md#在原尺度选择辅助纵场)原样成立。对[四步迹的估计](fisher.md#四步迹只在最长边上支付距离)，以 (4) 代替正规变化。周期图上近对放在一座有固定倍数余量的盒内，远对用两座不交的盒，余量均可取至少 $5bR$，再用 (2)。$3d>4p$ 及 $\delta<1-p/d$ 保证原有对数档求和给 (6)。这里 $T$ 只取一个较短的柱。

$d=3$ 时 $2p<3$，故[同文 (8)](fisher.md#体积磁张量的阶乘指数)同样给出
$$
      \left\|E[S^{\otimes n}\mid V]\right\|_{\rm HS}
                        \le C^n(T+n)^{\theta n},\qquad
                  S_i=\sqrt{f_i}\,s_i/a_R .
$$
特别在全格零场不另给记录时，$T$ 可换成一。于是每个固定有界区域内的两色格胞常值磁场满足
$$
        \boxed{\qquad \|E\phi_R^{\otimes n}\|_{L^2}
                     \le C^n(n!)^\theta,\qquad\theta<1/2 .\qquad}    \tag{7}
$$
$\phi_R$ 的格胞边长为 $1/R$，数值为 $s_i/a_R$。确实只需在包含该区域的盒上取均匀 $f$，差一个常数的 $n$ 次方。沿任一磁场收敛子列，每固定阶的张量在本地强 $L^2$ 收敛。由 (4) 和逐色 Wick，有限个配对的积分别有统一 $L^{2+\epsilon}$ 界，故从分离点收敛即可得到。这样[固定噪声的紧化](../../ising-iii/compact.md#固定噪声的紧化)中用到的格点张量紧性和严格阶乘增益均有原格实现。该文通向外壳强预测还用分离与先验等输入，本页没有由有限精度推到真角精度。
