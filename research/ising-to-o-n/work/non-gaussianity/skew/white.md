# 均值响应消失的有号磁源仍有严格的负二次项

**研究推导，待复核。** 用[负谱与频带](band.md)的三维最近邻球面模型、固定有限 $N\ge3$、偶周期磁化率端点 $\beta_*$、W、可积牛顿纪录 $R$、磁窗 $F$ 和测量窗 $\psi$。同样先送热力学极限，取 $c_R=b_R/(\sqrt2\,g_R)\to c$。不需要另一个具有相同普通磁振幅的内纪录。

## 结论

取一座固定大格盒，边长 $CR$，$C$ 为偶整数，中心在原点，包含 $\psi$ 的格点支撑。以 $J$ 个等段分割每根边，$J$ 取固定的二次幂。先沿二进 $R\to\infty$，再送 $J\to\infty$，也可令 $J=J(R)$ 足够慢地增长。记 $P_J$ 为向每个小盒内常数的正交投影，$Q_J=I-P_J$。取与自旋独立的整盒标准实高斯向量 $y$，写
$$
       U_i=\frac{\psi(i/R)(Q_J y)_i}{\sqrt{n g_R}},
       \qquad n=R^3,\qquad
       \Phi_y(t)=\left\langle e^{\,t z_U+\bar z_F}\right\rangle.
$$
$U$ 在盒外取零。与[负谱](band.md)不同，这里的 $P_J$ 是实空间的分块投影。$\Phi_y$ 只作原图自旋平均，保留 $y$。有
$$
 \boxed{\qquad
       \Phi_y(t)\longrightarrow
                e^{-\sigma^2 t^2/2},
        \qquad
      \sigma^2=(1-c)\int\psi^2p_f^2
                        \ge\frac2{N+2}\int\psi^2p_f^2>0 .
         \qquad}                                                     \tag{1}
$$
收敛在任意复紧集上一致，误差上确界可取任意固定有限阶平均范数。特别 $\langle z_U\bar z_F\rangle\to0$，但 $\langle z_U^2\bar z_F^2\rangle\to-2\sigma^2$。$U$ 的普通磁方差可以很大，这里测量的是同号两腿，未计自配对。

还有逐标签的一致结论。取任意固定 $A<\infty$，有
$$
  \boxed{\quad
     \sup_{\substack{h\ge0,\ V(h,F)>0\\ |t|\le A}}
       \left|\frac{\langle z_h e^{\,t z_U+\bar z_F}\rangle}
                       {V(h,F)\,\Phi_y(t)}-1\right|
                  \ \longrightarrow 0\quad\text{依概率},
      \qquad V(h,F)=\langle z_h\bar z_F\rangle .
     \quad}                                                         \tag{2}
$$
$h$ 可为图上任意有限支撑的非负实窗，允许给出 $y$ 后选择。在分母有零点时将上确界取为无穷。故新增的一枚正腿即使任意微弱，其相对响应也趋于不变。负二次项必从大量带不同符号的项相加而来。

## 取掉高斯变量后的两个平方

用 $a_i=\psi_i V(i,F)/\sqrt{n g_R}$、$D^0$ 和 $L=\int\psi^2p_f^2$ 如[秩一主项和正的余量](band.md#秩一主项和正的余量)。对原图自旋样本令 $v_i=\psi_i z_i/\sqrt{n g_R}$，并用 $v'$ 表独立原图样本，$\mathsf T$ 一律只转置。置
$$
       B=v^{\mathsf T}Q_J v,\qquad
       D=v^{\mathsf T}Q_J\bar v'.
$$
对于所有固定阶矩，按所列双重极限，$B$ 连同原图磁窗有联合极限
$$
             B\longrightarrow(c-1)\int\psi^2\,\mathfrak z^2,
                            \qquad D\longrightarrow0 .               \tag{3}
$$
这里 $\mathfrak z=(\mathfrak X+\mathrm i\mathfrak Y)/\sqrt2$，两个实场是协方差 $G(x)=|x|^{-1}$ 的独立高斯。右边的平方按二次 Wick 积分读，因同号收缩为零，无需写减项。

确实，$\sum v_i^2$ 是 $b_R/g_R$ 乘以二荷窗，故由[纯二荷极限](../frequency/residual.md#等式)趋于 $c\int\psi^2\mathfrak z^2$。对 $v^{\mathsf T}P_J v$，先固定小盒 $B_l$ 的连续坐标，得
$$
                   \sum_l |B_l|^{-1}
                        \mathfrak z(\psi\mathbf1_{B_l})^2 .
$$
指示可由固定光滑窗按磁二阶范数逼近，普通磁高矩再给其它固定阶。送 $J\to\infty$ 得 $\int\psi^2\mathfrak z^2$。例如把核 $\psi(x)G(x-y)\psi(y)$ 作单边、双边的盒平均，在二阶空间收敛，三份核的平方积分恰给上述二次式的二阶内积，差便趋零。高阶收敛可由二次高斯混沌的矩比较取得。

另一份平方中两图独立，故
$$
                 \mathbb E|D|^2
                    =\operatorname{tr}(Q_J K Q_J K),
        \qquad K_{ij}=\frac{\psi_i\psi_j}{n g_R}\langle z_i\bar z_j\rangle.
$$
$K$ 按格元标准正交嵌入后在 Hilbert--Schmidt 范数下趋于同一核，见[全迹比较](../plateau/white.md#负次密度矩)的穿孔收敛与可积包络证明。这里仅用二荷纪录及普通牛顿极限。故二阶趋零。高阶可先对 $I$ 及 $P_J$ 两项分别作估计，再插值。具体说，$K$ 逐项非负，展开 $2k$ 阶矩，在各图分别用[普通同号配对上界](../plateau/planar.md#每条腿的对数费用)，得到至多 $(k!)^2$ 项。各项按两图的配对圈分解成 $\prod_l\operatorname{tr} (P K P K)^{j_l}$，这里 $P$ 分别为 $I,P_J$，且 $\sum_l j_l=k$。用 $K^{1/2}P K^{1/2}$ 半正定及 $P$ 为正交投影，上界只需 $\|K\|_{\rm HS}^{2k}$。这就证明 (3)。

## 系数集中与根

只取任意固定的 Taylor 系数，先按 $y$ 作高斯积分，得到
$$
 \begin{aligned}
        \mathbb E_y\Phi_y(t)
             &=\left\langle e^{\bar z_F+t^2 B/2}\right\rangle,\\
        \mathbb E_y\Phi_y(t)\overline{\Phi_y(\bar u)}
             &=\left\langle
                    e^{\,\bar z_F+z'_F+t^2 B/2+
                                  u^2\bar B'/2+tu D}\right\rangle .
 \end{aligned}                                                       \tag{4}
$$
两图均值也用括号表示。各固定 $t,u$ 次数只取 $e^{\bar z_F}$ 和 $e^{z'_F}$ 的有限阶，因各图分别要求总荷平衡。故可用 (3) 逐系数取限，无需对带号磁二次型先证指数矩。第一式的极限按复高斯收缩，把同号平方的每根腿接回 $\bar z_F$，得到 (1) 右边。第二式的极限完全分解，故 $\Phi_y$ 的每个系数在二阶均方下收敛到相应常数。

对实 $U$，$\Phi_y(t)$ 在零点的两个对数导数是
$$
                d_1=a^{\mathsf T}Q_J y,\qquad
          -d_2=-y^{\mathsf T}Q_JD^0Q_J y .
$$
由[有号方向的实根](../plateau/power.md#带一枚多余正荷的级数)，
$$
               |\Phi_y(t)|\le
                     \exp\{ |t|\,|d_1|+ |t|^2 d_2/2\} .             \tag{5}
$$
确实有限逼近在这一条线上是实一次因子的乘积，每一项用 $|1+z|\le e^{\operatorname{Re} z+|z|^2/2}$ 即可。$\|a\|^2$ 和 $\operatorname{tr} D^0$ 一致有界、$\|D^0\|_{\rm op}\to0$，见[负谱 (5) 前后](band.md#秩一主项和正的余量)。因此对任意固定常数，在充分大的 $R$ 上，$|d_1|,d_2$ 的相应正指数矩一致有界。由 (5) 在双倍复盘上作 Cauchy 级数尾估计即可将 (4) 的结论提升至 (1) 的一致收敛。任意固定有限阶平均范数由一致可积性得到。

最后用[同号三阶符号证明中的实极点](../traceaxis/pole.md#一个带任意纵向背景的三阶符号)。在稳定多项式逼近中，
$$
           \frac{\partial_h\log \langle e^{z_p+\bar z_F}\rangle
                                       |_{p=t U}}{V(h,F)}
                       =\int\frac{d\nu_h(\lambda)}{1+t\lambda}
$$
以相应逼近式自己的 $V(h,F)$ 作分母，$\nu_h$ 是概率测度，支撑只含零及同一枚多项式 $\Phi_y$ 的零点的负倒数。分子中 $\partial_h$ 只作用于正源。必要时先给背景加任意小正源再取限。故若 $\Phi_y$ 在 $|t|\le 2B_*$ 上无零点，则右侧与一的差在 $|t|\le A<B_*$ 上至多为 $A/(B_*-A)$。这个界对全部 $h$ 一致。过有限图逼近和热力学极限时，先对固定的 $h,U$ 用紧集一致收敛保证近似式在半径 $B_*$ 内无零，再按同一无零半径得全部 $h$ 的结论。由 (1) 的极限处处非零，最后令 $B_*\to\infty$ 即得 (2)。

## 只有很小的普通势

若令 $\ell_i(U)=V(i,U)$，则在任意固定紧盒 $K$ 上
$$
        \mathbb E_y\frac1{n g_R}
                     \sum_{i\in RK} |\ell_i(U)|^2\ \longrightarrow0 .
$$
确实左端是从测量盒到 $K$、按 $1/(n g_R)$ 定标的普通核在右端乘 $\psi Q_J$ 后的 Hilbert--Schmidt 范数平方。由同一平方可积包络即得。这给出 (1) 的另一种区别。普通势在整体均方下消失，带号源的同号两腿对一枚固定的远窗仍有常数级响应。

还可将这里的整体均方换成一致范数。令 $d=|i-j|_\infty\le R$，则
$$
   \frac{\mathbb E_y|\ell_i(U)-\ell_j(U)|^2}{g_R}
    \lesssim\frac1{n g_R^2}\sum_{k\in\operatorname{supp}\psi}
               |V(i,k)-V(j,k)|^2
          \lesssim (d/R)^{3-2\rho},
        \qquad 1<\rho<3/2.                                         \tag{6}
$$
第一步只用 $Q_J$ 是收缩。对 $k$ 到两点中较近一者的距离 $a$，在 $a\le 2d$ 时仅用普通核的可积包络；在 $a>2d$ 时由[跨空带微分](../../continuity/prediction.md#跨空带的微分)，一阶差分至多为常数乘 $g_R(R/a)^\rho/a$，沿路求和再按壳计费即可。$a$ 大于 $R$ 时在固定紧盒上改变常数。将格点数据在格胞内作多线性插值，(6) 在连续尺度保持，因为小于一格的距离可用插值梯度，指数 $3-2\rho$ 小于二。由高斯增量的任意固定阶矩和 Kolmogorov 连续性定理，$\ell(U)/\sqrt{g_R}$ 的某个正阶 Hölder 范数有任意固定有限阶矩上界。结合稍大盒上的整体均方收敛，得到
$$
          \sup_{i\in R K}\frac{|V(i,U)|}{\sqrt{g_R}}
                     \ \longrightarrow 0
                \quad\text{于任意固定有限阶平均范数}.
$$
