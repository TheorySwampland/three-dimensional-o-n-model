# 单源与真空在全部有噪边记录上等价

取三维最近邻单位圆铁磁的自由盒极限。假定
$$
     \beta_\chi<a_-<a<b<b+\eta<b_+<\beta_m.
$$
用[截停的径向观测](observation.md#截停的径向观测)，$\epsilon>0$ 固定且充分小，满足[温度移位](stopping.md#比较的两套参数)所需的夹逼。所有普通边都有记录。固定源点 $x$，以 $\mu_h$ 记齐次纵场 $h$ 下的记录律，$\mu=\mu_0$。记 $\nu_h$ 为 $h>0$ 时由 $X_x/M_\beta(h)$ 给出的记录律，$\nu_{xy}$ 为零场时由 $C_{x-y}/G_\beta(x-y)$ 给出的记录律，见[源记录的定义](observation.md#结果)。

## 结果

$\nu_h$ 在 $h\downarrow0$ 及 $\nu_{xy}$ 在 $|x-y|\to\infty$ 时均有有限窗全变差极限，且给出同一单源记录律 $\nu_x$。若 $I(r)$ 是距 $x$ 至少 $r$ 的全部普通边，$D(r)$ 是其余边，则对充分大 $r$ 有
$$
 \boxed{\quad
 \int_a^b \Big\|\nu_x-(\nu_x)_{D(r)}\,\mu(dI(r)\mid D(r))\Big\|_{\rm TV}
             \,d\beta \le C(\log r)^{-3/5}.
 \quad}                                                              \tag{1}
$$
还可将左端两律同时只投影到 $I(r)$ 并把第二律替换成 $\mu_{I(r)}$，仍有同一上界。特别是几乎每个 $\beta\in[a,b]$ 上，
$$
 \boxed{\qquad
        \nu_x\sim\mu,\qquad
        \lim_{r\to\infty}\|(\nu_x)_{I(r)}-\mu_{I(r)}\|_{\rm TV}=0.
 \qquad}                                                            \tag{2}
$$
等价指在无穷多记录的联合空间上互相绝对连续。固定 $\epsilon$ 后，满测度集可对全部格点 $x$ 共用。本文为研究推导，待复核。

## 有限窗的单源律

在有限边集 $D$ 上给定记录 $\omega$。设 $B_\omega$ 为[逐边观测密度](observation.md#截停的径向观测)的乘积，$m_i^\omega(h)$ 为观测后图的纵向磁化。记
$$
                   L^\omega(h)=m_x^\omega(h)/M_\beta(h).
$$
它就是 $\nu_h$ 在 $D$ 上相对于 $\mu_h$ 的密度。用[一荷渐近秩一](../separation.md#结论)对 $z_x B_\omega$ 作 Fourier 展开，有
$$
 L^\omega(0+):=\lim_{h\downarrow0}L^\omega(h)
 =\lim_{|x-y|\to\infty}
       \frac{\langle C_{x-y}B_\omega\rangle_0}
            {G_\beta(x-y)\langle B_\omega\rangle_0}.                 \tag{3}
$$
事实上各项总荷是一，支撑固定，系数绝对值乘腿数仍可和，且可对该窗的记录一致取界。这由有界参数的指数及 $I_0$ 级数直接得出。对正场用共同鬼点作远端，[单次跨组配对](../separation.md#固定局部更改下的短程项)给归一化后的每项至多为腿数，零场至多为腿数乘固定支撑的平移比上界。真空分母一致离零且由零场唯一性收敛。于是密度给出有限窗全变差极限，相容性给整份 $\nu_x$。每个有限窗上密度有严格正的上下界，可用直接键减弱与增强及[有界移荷](../../embedding/energy.md#有界电荷的局部换位)逐键比较。

## 小场替换的规模

下面证明，取 $R\ge2$，令 $D$ 为任意端点在 $Q_R(x)$ 内的普通边集，$h_*=R^{-360}$。有
$$
 \boxed{\quad
 \int_a^b\big[\|(\nu_x)_D-(\nu_{h_*})_D\|_{\rm TV}
             +\|\mu_D-(\mu_{h_*})_D\|_{\rm TV}\big]\,d\beta
                           \le C R^{-2}.
 \quad}                                                             \tag{4}
$$
此处下标 $h_*$ 在正场律中表示场强。幂次选择为简化各处的距离估计。

### 外点的基准

暂写 $M=M_\beta(h)$。在给定 $\omega$ 的改图上，把每处改动连续插值到原图，直接键和两段旁路分别作线性插值。对一切中间图 $J$ 和 $0<h\le h_*$ 有
$$
      m_i^J(h)\le C R^3 M                                           \tag{5}
$$
对所有原点位和旁路中间点成立。事实上对原点位 $i$，从鬼点出发，取含鬼点、删去 $Q_R(x)$、所有旁路点及 $i$ 的外部图，用[首次越界](../../infrared/scale.md)至 $i$。普通切边外端在删后的图上磁化不超过 $M$，切边数为 $O(R^2)$，鬼点直接向内的边至多 $C R^3$ 条，强度为 $h\le CM$。进入内侧后的余段点积至多一。旁路点再用单点首次越界。

取 $w=x+\lceil R^{20}\rceil e_1$。对改动边的任一端点 $i$，从 $w$ 出发对相同外部图作首次越界，其中 $i$ 已经随盒子或旁路删去。普通切边外端与 $w$ 的点积至多 $C(R^{-20}+M^2)$，利用删后的图由齐次图控制以及[正场截断上界](../../lee/response.md#正场与分离源)。鬼点切边的贡献至多 $C R^3 h M$。因此
$$
            F^J_h(w,i)\le C R^3(R^{-20}+M^2).
$$
沿插值直接用[能量协方差上界](../../embedding/energy.md#精确比较)及四腿配对，$m_w$ 的每项导数至多为
$\tfrac12(F^J_h(w,i)m_j^J+F^J_h(w,j)m_i^J)$。由 (5)，对于全部记录，
$$
       |m_w^\omega(h)/M-1|
                    \le C R^9(R^{-20}+M^2)\le C R^{-11}.             \tag{6}
$$
最后用 $M\le C h^{1/5}$，见[五次方界](../field.md#结论)。故从 $x$ 到 $w$ 的直格路上，每个点由三角乘积与[倒数和下界](../../infrared/inverse.md#结论)有
$$
                      m_i^\omega(h)\ge c R^{-30} M .                \tag{7}
$$

另有记录本身的真空换场界
$$
       \left|\log\frac{d(\mu_h)_D}{d\mu_D}\right|
                  \le C R^9 M^2.                                   \tag{8}
$$
沿同一插值微分两个场下改图的对数配分比之差，记录的常数补偿相消。每项的能量增量介于 $0$ 与 $m_i^J(h)m_j^J(h)$ 之间，由 Ginibre 和[两分量响应](../../lee/response.md#正场与分离源)得到。用 (5) 积分，先在有限盒使用再取极限即可。也可先对每个固定插值参数取自由极限，再用有限项有界收敛。

### 在真空记录律下平均场增量

对任意原近邻 $e=ij$，写
$$
 \Delta_e^\omega(h)=
    \langle C_e\rangle_{\omega,h}-\langle C_e\rangle_{\omega,0},
 \qquad
 \Delta_\beta(h)=F_{\beta,h}(e_1)-G_\beta(e_1).
$$
这里 $F_{\beta,h}$ 为齐次正场点积。关键比较为
$$
                 \mathbb E_{\mu_D}\Delta_e^\omega(h)
                                  \le\Delta_\beta(h).                \tag{9}
$$
确实，$(\mu_h)_D$ 相对于 $\mu_D$ 的密度对记录逐个递增。改变一处记录，对数密度差等于对变化的直接键或旁路强度积分对应的场增量，后者非负。由[真空记录正关联](observation.md#截停的径向观测)，$(\mu_h)_D$ 随机支配 $\mu_D$。又 $\langle C_e\rangle_{\omega,h}$ 是递增函数，在 $(\mu_h)_D$ 下平均恰好回到齐次正场期望。减去零场平均即得 (9)。这里没有对任意指定的改图要求逐图场增量上界。

### 用沿路比值消去整片记录

在同一改图上取 $h/2\le k\le h\le h_*$。由[两组场的 Gram 行列式](../donor.md#保留供体差的-gram-矩阵)，对上述格路的每条边有
$$
 \big|m_i^\omega(h)m_j^\omega(k)-m_j^\omega(h)m_i^\omega(k)\big|^2
 \le \Delta_e^\omega(h)\,c_h^\omega(i+j)
 \le C R^6 M_\beta(h)^2\Delta_e^\omega(h).
$$
最后一个同号双荷由鬼点配对和 (5) 控制。齐次磁化 $M_\beta(k)\ge M_\beta(h)/2$，故由 (7)
$$
 \left|\log\frac{m_i^\omega(h)}{m_j^\omega(h)}
            -\log\frac{m_i^\omega(k)}{m_j^\omega(k)}\right|
 \le C R^{63}\,\frac{\sqrt{\Delta_e^\omega(h)}}{M_\beta(h)}.         \tag{10}
$$
用 (9)、Cauchy–Schwarz 和[增压预算](../../lee/pressure.md#压强预算)，
$$
 \begin{aligned}
 \int_a^b \mathbb E_{\mu_D}
      \frac{\sqrt{\Delta_e^\omega(h)}}{M_\beta(h)}\,d\beta
 &\le
  \left(\int_a^b\frac{\Delta_\beta(h)}{hM_\beta(h)}\,d\beta\right)^{1/2}
  \left(\int_a^b\frac h{M_\beta(h)}\,d\beta\right)^{1/2}\\
 &\le C h^{1/3}\sqrt{\log(2/h)}.
 \end{aligned}
$$
这里用 $M_\beta(h)\ge c h^{1/3}$。把 (10) 沿路及 $h=h_*2^{-n},k=h/2$ 求和。整条路只有两个端点留下，在 $w$ 处只比较最初与最终场强，用 (6) 控制。由 (3) 和 Fatou，
$$
 \int_a^b\mathbb E_{\mu_D}
              |\log L^\omega(h_*)-\log L^\omega(0+)|\,d\beta
 \le C\big[R^{-11}+ R^{83} h_*^{1/3}\sqrt{\log(2/h_*)}\big].
$$
由 (5) 两密度均至多 $CR^3$。乘上此上界把对数差换成密度差，再用 (8) 的真空换场界，即得 (4)。常数与 $D$ 内实际读取的边数无关。

## 从递增的记录块到全部边

依次取 $r_0=r$，$r_{n+1}=r_n^2$，令
$$
            H_n=D(r_n),\qquad B_n=D(r_{n+1})\setminus D(r_n).
$$
先固定 $n$，取 $R=2\lceil r_{n+1}\rceil$。对 $H_n\cup B_n$ 用 (4) 替换成场强 $h_*=R^{-360}$。真空条件核在这个替换下也一致接近，因为 (8) 在整个窗和 $H_n$ 上同时成立，条件密度比是两者的商。故用[条件全变差估计](stopping.md#结论)，其中 $T=\log(2/h_*)\asymp\log r_n$，得到
$$
 \int_a^b
 \big\|(\nu_x)_{H_n\cup B_n}
      -(\nu_x)_{H_n}\,\mu(dB_n\mid H_n)\big\|_{\rm TV}\,d\beta
                     \le C(\log r_n)^{-3/5}.                       \tag{11}
$$
起始的有限内窗 $D(r)$ 若不读取，也可把所有 $H_n$ 同时换成 $H_n\setminus D(r)$，同一证明成立。每一步的条件核按实际保留的过去定义。

从固定内窗开始，逐块把源条件律替换成真空条件律。有限个块时两律差至多为每步在真实源过去下所付全变差之和，直接用三角不等式及后续同一概率核不增大全变差即可。令块数趋无穷，利用 $\log r_n=2^n\log r$ 求和得 (1)。省去整个内窗重新作同一证明，得外部边缘估计。后者随 $r$ 单调不增，温度积分趋零，故几乎处处外部边缘全变差趋零。

## 双向绝对连续

固定外部边缘全变差趋零的温度。对每个有限边集 $D$，两律给定其余记录后，$D$ 内的条件分布均与停止记录基准乘积律等价。真空律由观测密度及倒数有界即得。源律可先给定任意有限组外部记录，新增 $D$ 后源均值的比值逐键有严格正的上下界，常数只随 $|D|$ 增长，见 (3) 后的比较。这些界给出联合律与外部边缘乘基准律的双向测度界，扩张到整个外部仍成立。

若某事件 $E$ 在 $\nu_x$ 下概率为零，对每个 $r$，考察 $I(r)$ 上的事件，其定义为 $E$ 在 $D(r)$ 内的截面具有严格正的基准概率。此事件在 $(\nu_x)_{I(r)}$ 下概率为零，在 $\mu_{I(r)}$ 下概率至少 $\mu(E)$。令 $r\to\infty$ 即得 $\mu(E)=0$。交换两律同理，证明 (2)。

特别地，有限窗上非负的单源密度沿穷竭在 $L^1(\mu)$ 收敛，极限严格正且有限。本结论涉及一种每边有噪声的固定观测。它不代表单源有向流与真空流等价，也没有把[普通单臂给出的削弱](../../embedding/association/arm-square.md)改写成对这些记录的有界再加权。因此还不能据此与[融合系数为零](../zero.md)推出矛盾。
