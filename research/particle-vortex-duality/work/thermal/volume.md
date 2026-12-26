# 只在标量通道收缩的紧支温度形变

**条件推导，待复核。** 在[升温窗口](window.md)之外，寻找磁矩实际改变的热单位。方法来自 Ising 的[配对估计](https://github.com/TheorySwampland/research-atlas-cache/blob/dc8761a63bb01d48126b29ed0339e6cfc98ef2c3/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/pair.md)、[实分母](https://github.com/TheorySwampland/research-atlas-cache/blob/dc8761a63bb01d48126b29ed0339e6cfc98ef2c3/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/positive.md)与[体形变](https://github.com/TheorySwampland/research-atlas-cache/blob/dc8761a63bb01d48126b29ed0339e6cfc98ef2c3/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/volume.md)。下文只调用 XY 的零场自由态、局部 Gibbs 规格和 Ginibre 比较。特别把内部标量、向量和二荷分开。

## 尺度与输入

取格距 $R^{-1}$，临界点 $\beta_c=\beta_\chi$。沿[前页](window.md)的记号写 $v_r=\sqrt{X_r/r^3}$，$z_R\asymp1/v_R$。每条键只取正向一次，起点为 $x(e)$，$E_e=s_{e^-}\cdot s_{e^+}$，$\varepsilon_e=E_e-\mathbb E_c E_e$。以下给出三个分开的输入。

* **尺度。** 给定热单位 $\lambda_r=1/p_r>0$。存在 $1/2<\Delta_*<1$ 和 $0<d_0<2$，使 $1\le s\le l$ 时
  $$
         v_s/v_l\le C(l/s)^{\Delta_*},\qquad
         c\le p_s/p_l\le C(l/s)^{d_0}.                              \tag{1}
  $$
  另一方向 $v_l/v_s\lesssim (s/l)^{1/2}$ 已有[滑动红外](../../../ising-to-o-n/work/infrared/scale.md)。若已有[非零全格距极限](../../../ising-to-o-n/work/xy-cft/normalization.md)，可取 $\Delta_*<3/4$。这里保留 (1) 作为所有格点尺度的条件。
* **局部预测。** 标签距离用起点或格点之间最大距离加一，记为 $s$。$P_l$ 表给出以首标签为中心、半径 $l$ 的盒外全部自旋后的条件期望。要求 $l\ge C_0 s$ 时有下表的一致上界，单标取 $s=1$，坐标 $a=1,2$。

    | 临界读数 $U$ | $\|P_l U\|_\infty$ 至多为常数乘 |
    | --- | --- |
    | $\varepsilon_e$ | $p_l$ |
    | $s_x^a$ | $v_l$ |
    | $\varepsilon_e\varepsilon_f-\mathbb E_c\varepsilon_e\varepsilon_f$ | $p_s p_l$ |
    | $\varepsilon_e s_x^a$ | $p_s v_l$ |

    上表只要求标量投影达到热速率。$\cos(2\theta)$ 在反号下也偶，但它属于二荷，不能据此套标量速率。事实上给定包住两标签的外部，在互隔的半径 $cs$ 小盒内分别先作单标预测，可得
    $$
        |\mathbb E_c\varepsilon_e\varepsilon_f|\lesssim p_s^2,\qquad
        \|P_l(s_x^a s_y^b)\|_\infty\lesssim v_s^2                    \tag{2}
    $$
    以及 $\varepsilon_e s_x^a$ 的 $O(p_s v_s)$ 粗界。小 $s$ 用有界性。这一步用给出共同外部后小盒独立。故只要单标界成立，再对前述两种中心化双标的中间预测分别能多取 $p_l/p_s,v_l/v_s$，上表就够了。单磁预测等价到常数于临界全正边界磁化 $W_l\lesssim v_l$，见[同向外角比较](../../../ising-to-o-n/work/xy-cft/separated/outer.md#首次到达共同外点)。反向读取全正记录用有限边界的正连续密度。充分条件之一是[标准柱曲率一致有界](../../../ising-to-o-n/work/continuity/arm.md#结论)，在该文 (1) 中取 $r=\lfloor l/8\rfloor$ 后直接用轴点与盒平均比较。
* **分离极限。** 在一条已有全部磁矩极限 $\Phi$ 的原列上取 $Y_e=\lambda_R\varepsilon_e$。对任意两两分离的热位置 $q_i$ 和光滑紧支磁窗词 $F$，含 $F=1$，要求
  $$
       \mathbb E_c\!\left[F(\Phi_R)\prod_i Y_{e_i}\right]
          \longrightarrow J(q_1,\ldots,q_n;F),\quad x(e_i)/R\to q_i, \tag{3}
  $$
  在热位置互异的紧集上一致，极限连续且与键方向无关。不限制磁窗之间及与热位置的重叠。下文 $K(q-q')=J(q,q';1)$。若只有逐方向极限，则保留三张热表及核的方向指标，要求表逐方向弱收敛。若另证 $J$ 由磁场律确定，例如由中心化、定标后的 $\sum_{a=1}^2\Phi^a(\phi_{h,q})^2$ 在互离位置的 $h\downarrow0$ 极限给出，则以下形变只依赖原磁场和热单位。没有把 Ising 的热秩一结论当作 XY 输入。

最后一项只用于传极限。允许沿原磁列再共同选一次时，[单标预测及解析图](kernel.md)已蕴含 (3)，包括键方向无关。前两项本身会给出所有阶的一致可积性、有限强度界与小扰动界。下文可选
$$
            \max(3/2,2\Delta_*,d_0)<d<2 .
$$

## 体扰动

取一致有界、支在固定物理紧集的实表 $b_R(e)$，同一序列上
$$
 R^{-3}\sum_e b_R(e)\delta_{x(e)/R}\ \rightharpoonup\ b(q)\,d^3q.
$$
定义
$$
 B_e=\beta_c+\lambda_R R^{-3} b_R(e),\quad
 T_R=R^{-3}\sum_e b_R(e)Y_e,\quad Q_R=\mathbb E_c T_R^2 ,
 \quad D_R(b_R;F)=\mathbb E_c[e^{T_R-Q_R/2} F(\Phi_R)].
$$
注意 $Q_R$ 是此页的真空方差，不表示几何盒。真空对所有方向及距离求和，含同键。有限改动的自由极限即真实改温测度，$\lambda_R/R^3=O(R^{d_0-3})$ 保证大 $R$ 时仍铁磁。

**命题。** 在上述输入下，沿同一原列，
$$
 \begin{aligned}
  D_R(b_R;F)&\longrightarrow D(b;F)\\
   &=\sum_{n\ge0}\frac1{n!}\int
      \left[\sum_{\mathcal P}\prod_{\{i,j\}\in\mathcal P}(-K(q_i-q_j))
        J((q_i)_{i\notin\cup\mathcal P};F)\right]
                            \prod_{i=1}^n b(q_i)\,d^3q_i ,\\
  \mathbb E_B F(\Phi_R)&\longrightarrow
                \mathbb E^b F=\frac{D(b;F)}{D(b;1)},\qquad D(b;1)>0. \tag{4}
 \end{aligned}
$$
$\mathcal P$ 跑遍部分匹配，$J(\varnothing;F)=\mathbb E F(\Phi)$。积分之前先在方括号内相加。未要求 $K$ 在重合点附近可积，也未丢掉格点方差中的短程部分。结论包括整份磁场律及全部 Schwartz 矩。$D$ 对有限个热表的复线性参数整，在有界实表上分母有一致正下界。实参数附近可逐阶微分。特别
$$
            \left.\partial_t\mathbb E^{t h}F\right|_{0}
                     =\int h(q)J(q;F)\,d^3q .                       \tag{5}
$$

## 只需处理近邻的一对

给 $n$ 个热标签和 $k$ 个磁标签编号，$N=n+k$，磁标签先逐点写成 $z_R s^a_x$。把 $D_R$ 的 $n$ 阶系数写成
$$
 U=\mathbb E_c\left[\prod_{j=1}^k z_R s^{a_j}_{x_j}
       \sum_{\mathcal P}\prod_{\{i,j\}\in\mathcal P}
                  (-\mathbb E_cY_iY_j)
                      \prod_{i\notin\cup\mathcal P}Y_i\right].       \tag{6}
$$
重复位置保留标签。令 $r_i$ 为到第三近标签的距离，含自己，截在 $R$，不足三枚时取 $R$。$w(s)=\max(1,R/s)$。将 $s_{ij}<\eta\max(r_i,r_j)$ 的两枚编组，$\eta$ 固定充分小。由第三近距离的 Lipschitz 性，这些双标互不重叠。给各组取半径 $\asymp r_i$ 的两两分离外盒，双标用半径 $\max(r_i,r_j)/10$，单标用 $\eta r_i/10$。半径太小直接按有界原变量算，必要时统一缩小比例，让所有实际使用的盒留足键端的间隙。

先固定跨组热收缩，这些边各付 $Cw(s_{ij})^{2d}$，因 $s_{ij}\gtrsim\max(r_i,r_j)$ 可把一份 $d$ 次幂记给任一端的 $r_i$。未收缩部分在每组中重新求和。给出共同外部后各组独立，用 (1)、(2) 和预测表，单标付 $Cw(r_i)^d$，双标付 $Cw(s_{ij})^d w(r_i)^d$。其中磁对只用 $2\Delta_*<d$，热对则一定是减过真空配对的读数。若组中只余一枚仍可用原组的外盒。于是
$$
     |U|\le C^N\sum_{\mathcal F}
       \prod_{ij\in\mathcal F} w(s_{ij})^d
       \prod_{i\in{\rm root}(\mathcal F)}w(r_i)^d .                   \tag{7}
$$
森林只含孤点或带一个子的根。给定原分组，森林中的跨组边即已指定的收缩，没有额外阶乘。

给定森林，按父在子前排序，$D_i$ 为到所有前标的最小距离，首标取无穷。置 $L=RN^{-1/3}$、$v(s)=\max(1,L/s)$。每根至多付 $N^{d/3}v(r_i)^d$。在每一阈值 $1\le t<L$，$r_i\le t$ 的根若 $D_i\le3t$，由本根支付，否则有至少两枚后标可各付一半，且后一类根的这些后标不重复。按 $dt/t$ 积分得到
$$
       \prod_{\rm root}v(r_i)^d
       \le C^N\prod_{\rm root}v(D_i)^d\prod_i v(D_i)^{d/2}.
$$
用体元反序积分时 $\{D_i\le Lt\}$ 的质量至多 $Ct^3$，$0<t\le1$。对子标乘上父边 $w(s_{ij})^d$ 后至多 $Ct^{3-d}$，把距父 $Rt$ 内外分开即得。因 $3d/2<3$，每次积分代价有界。若 $L\le1$，所有 $v$ 因子为一。根数 $m\ge N/2$ 的森林至多 $C^N N!/m!$ 个，于是系数的绝对积分满足
$$
   \frac{\int |U|}{n!k!}\le C^N\sum_{m\ge N/2}\frac{N^{dm/3}}{m!}
             \le (C')^N N^{-(1-d/3)N/2}.                          \tag{8}
$$
每个热标签有三个方向，固定支撑下可吸入 $C$。把 $d$ 放大为 $(1+\delta)d<2$ 同证每个固定 $N$ 的 $L^{1+\delta}$ 上界。特别在热标签相距 $o(R)$ 的区域，(6) 的总质量一致消失。去掉窄对角后在热变量上用 (3) 及表的张量积弱收敛，再由 (8) 加总，证明 (4) 的分子。这里若只取热变量的 $L^{1+\delta}$ 界，可先对磁变量作 Hölder。

## 归一化和尾部

把支撑盒用坐标面二分，两侧表 $u,v$ 支撑分离到该面的两侧，可紧贴。由 (2)，
$$
          |\mathbb E_c T_R(u)T_R(v)|
                   \lesssim_D \|u\|_\infty\|v\|_\infty .
$$
确实，起点距离 $\asymp s$ 的两侧键有 $O_D(R^2 s^4)$ 对，乘体元及 $C(R/s)^{2d}$ 后按二进壳可和。故沿非负的 $u,v$，$\partial_u\partial_v\log D_R(b;1)\ge-C_D\|u\|_\infty\|v\|_\infty$，因为剩下的真实协方差非负，用的是[XY 余弦 Ginibre](../../../ising-to-o-n/work/os/cluster.md#分量不等式)。背景 $b$ 可变号。

不断二分至边长 $\ell$ 的小盒，在小盒用 $S=\ell R$ 为参考，表幅度只需乘 $(S/R)^3\lambda_R/\lambda_S\lesssim\ell^{3-d_0}$。由 (8) 分母离一不超过 $1/2$，只要固定 $\ell$ 足够小。对非正表，直接在两子盒表的张成方形上积分混合导数，即给父盒的一致正下界。对异号表，若父表 $b=b_1+b_2$ 的分母沿列趋零，考虑 $b+s_+ b_1^++s_- b_1^-+t_+ b_2^++t_- b_2^-$，正负部都定义为非负表。由 (8) 可取四变量整函数的局部一致极限 $f(s,t)$。子盒的下界使 $f((-1,1),0),f(0,(-1,1))>0$。因实域非负和解析性，可在 $(0,1)^2$ 各选 $s,t$ 使 $f(s,0)f(0,t)>0$。混合导数下界积分取极限给 $f(0,0)f(s,t)\ge e^{-C} f(s,0)f(0,t)$，矛盾。归纳证明实分母结论。配合 (8)，在有界实表的固定复邻域仍可取商。

最后，近支撑的磁窗用 (8) 即得指数矩。远处任一单位盒可在其两倍以上的无改动临界内盒先给外角，再用[全部磁词的外角估计 (1)](../../../ising-to-o-n/work/xy-cft/separated/outer.md#首次到达共同外点)。每对付临界二点，每个单标付 $W_R\lesssim v_R$，积分后固定阶矩一致受控。此处也允许变号热表。逐盒求和得 Schwartz 尾部和[场律紧性](../../../ising-to-o-n/work/os/field.md)，紧支窗指数矩保证矩确定性。

若某非负 $h$ 和一对非负同色磁窗满足 (5) 右端严格正，则 $t\mapsto\mathbb E^{t h}F$ 在整条实轴严格递增。格点 Ginibre 先给不减，实解析排除平段。这是检验热单位是否可见的一项附加条件。由[紧支减键费用 (1)](window.md#结论)或直接在改动区域使用该文 (6) 的内盒项，必要有 $\liminf_R \lambda_R A_R R^{-\epsilon}>0$。若此量沿某子列趋零，任意固定紧支减键剂量都不能改动磁律，与严格性矛盾。若 $v_R=R^{-\Delta+o(1)}$、$\lambda_R=R^{d_{\rm th}+o(1)}$，则 $d_{\rm th}\ge 2\Delta+\epsilon$。
