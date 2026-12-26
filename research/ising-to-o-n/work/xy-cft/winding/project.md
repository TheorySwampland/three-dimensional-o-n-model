# 用总信号方差低于二荷幂的磁窗逼近真整面预测

**条件原格定理，研究推导待复核。** 三维最近邻 $\beta_\chi$ 全格零场自由 XY，假设 W、H。用[稀疏平面](bank.md)及[逐尺度删尾](wavelet.md)。$M$ 是第一坐标为零的**整个**真格面。以 $R$ 为尺度，$v_R^2=R^3\chi_R$，$\chi_R=\sum_{Q_R}G(0,x)$，$G$ 是点积二点。令
$$
             q=2\Delta,\qquad d=D_2,\qquad 1<q<d<3/2 .
$$
$p>4$ 是[条件互信息 (1)](wavelet.md#先给普通窗再加消矩窗)的固定指数。取
$$
            0<\eta<\eta_*=
                  \frac{p(2-d)-2}{p(2-q)-2}<1 .                    \tag{1}
$$
$\eta_*>0$ 只需 $d<3/2$。在[稀疏平面 (1)](bank.md#位置与结论)中每点的强度 $R^{-1/2}$ 可改为
$$
                    \lambda=R^{d-2+\omega},\qquad
                       0<\omega<3/2-d                              \tag{2}
$$
因为该文的采样只用 $\lambda\Gamma_R/R\to\infty$。$\omega$ 和采样数的指数 $\rho$ 下文可以任意小。

## 结论

固定 $C_0,c_0>0$。令 $F$ 为 $Q_{C_0R}\cap\{x_1\le-c_0R\}$ 中真角的任意实读数，$|F|\le1$，改变单点时的代价不超过 $A |s_x-s'_x|/v_R$。特别是固定有界 Lipschitz 磁柱函数的原格实现。对任意小的固定 $\zeta>0$，有一张**确定**的线性表，加独立标准高斯得到 $Y^*$，使得
$$
         \boxed{\quad
           \|E[F\mid M]-E[F\mid Y^*]\|_2^2
                            \le C(1+A^2)R^{-\delta}
                   \quad}                                         \tag{3}
$$
对全部这些 $F$ 同时成立，$\delta>0$。所有信号都是薄板内边长 $\asymp R^\eta$ 格的面胞上的固定次多项式加权磁和。对某个很小的 $\tau>0$，测量只放在
$$
         \tfrac12\lfloor R^{1-\tau}\rfloor\le x_1
              \le \tfrac32\lfloor R^{1-\tau}\rfloor ,
                 \qquad |x_\perp|_\infty\le 2R^{1+\tau}.
$$
记 $\Gamma$ 为去掉噪声后的真信号协方差。则可取
$$
 \boxed{\quad
        \dim Y^*\le C R^{2(1-\eta)+\zeta},\qquad
        \operatorname{Tr}\Gamma\le C R^{d-q\eta+\zeta},\qquad
        \max_i\Gamma_{ii}\le C R^{d-2+(2-q)\eta+\zeta}.
                  \quad}                                          \tag{4}
$$
最后一项在所构造的逐胞坐标上计。$\zeta$ 充分小时，测量总方差严格低于 $R^{D_2}$，每个信号方差均以严格幂趋零。格距越细，所用横向物理宽度越大；(3) 不支付随横宽指数增长的迹范数常数。

还可给出正侧包括 $M$ 在内的任意真记录 $B$，并允许私有随机化。则
$$
           \|E[F\mid Y^*,B]-E[F\mid Y^*]\|_2^2
                                  \le C(1+A^2)R^{-\delta}.           \tag{5}
$$
这里 $B$ 不读取 $Y^*$ 的私有噪声，也可给出整个正半空间。结论并没有把 $Y^*$ 的秩或总方差界定为固定常数。

## 直接夹在两张镜面之间

记 $h=\lfloor R^{1-\tau}\rfloor$，$\vartheta_h$ 为关于时间 $h$ 的反射。取[稀疏平面](bank.md#位置与结论)计划及其镜像，先在这些面上各自读原始整片
$$
                          Y_x=\sqrt\lambda S_x+N_x .
$$
将[桥的指数平均 (1)](bank.md#位置与结论)在上述负端点集和其关于 $h$ 的镜像间求和。$G(x,y)\le C\chi_R/R^3$，故和的平均至多 $C R^{-\delta}v_R^2$。选择任一不超过此上界的计划。这个选择与 $F$ 无关，报告位置表本身关于 $h$ 对称。

按[逐点弦长极值 (4)](../pin/window.md#真表与后验选择)，保留每个报告的真实桥时间衰减，实色开迹与普通复桥的固定归一差吸入常数，得
$$
           E|\operatorname{Cov}(F,\vartheta_h F\mid Y)|
                                     \le C A^2 R^{-\delta}.
$$
若用 $S_x=\sqrt2\,s_x$，真实消元中的指数为 $-\lambda T_{\mathcal S}$，与采样所用的 $c>0$ 固定倍数相容。因此按[向内平移镜面 (4)](../marked/slab.md#向内平移镜面)及整份报告的反射同律，
$$
             E[F\,\vartheta_h F]
                       \le C A^2 R^{-\delta}+\|E[F\mid Y]\|_2^2 .    \tag{6}
$$
$\vartheta_h$ 与 $\vartheta_0$ 的配对差还至多 $C h/R$。确实 $F$ 与零面之间有至少 $c_0 R$ 间隔，[整层转移](../../ising-ii/plane.md)把差写成单位球向量对 $P^{2m}(1-P^{2h})$ 的二次式，$m=\lfloor c_0R/2\rfloor$，$0\preceq P\preceq1$，其谱上界至多 $C h/R$。这一步不需要读数随自身平移连续。

所有报告均在零面正侧。给定 $M$ 后 $F$ 与它们独立，故
$$
 \begin{split}
       \|E[F\mid M]-E[F\mid Y]\|_2^2
           &=E[F\,\vartheta_0 F]-\|E[F\mid Y]\|_2^2\\
           &\le C A^2 R^{-\delta}+C h/R .
 \end{split}                                                       \tag{7}
$$
这已经给出一端对整张真面的预测，横宽只在[平面的命中计数](bank.md#保留横向逃逸的总费用)中付小幂。

## 同时压缩全部平面

逐面按[正交尺度分解](wavelet.md#实际面表中的正交分解)保留每胞的多项式平均，最后一档的胞宽 $m\asymp R^\eta$。以各胞的正交规范坐标读出 $Y^*$。各层单边长记为 $s\le m$，真实强度至多
$$
                  \mu_s=C\lambda B_s,\qquad
              c s^{2-q_+}\le B_s\le C s^{2-q_-} ,
$$
其中 $1<q_-<q<q_+<3/2$ 可任取足够接近 $q$。此处 $B_s$ 是[面内谱权](wavelet.md#实际面表中的正交分解)。

说明[逐层条件信息 (1)](wavelet.md#先给普通窗再加消矩窗)为何可在**全部其它面也已观测**时使用。每个根只用半径至多 $C s\mu_s^{-b}$ 的原格小盒，$b<1$ 为[三次展开](jet.md#结论)的常数。由下界，
$$
             s\mu_s^{-b}
                \le C R^{b(2-d-\omega)}m^{\,1-b(2-q_+)} .
$$
取 $q_+<d$。即使把 $m$ 增至 $R$，右侧至多 $C R^{1-b(d-q_++\omega)}$。因此只须取 $3\rho+\tau<b(d-q_+)$ 就能保证各小盒不碰其它所选面，也不碰负端。按当前面单独使用三次展开时，其余面的全部报告属于该小盒的外部私有通道。给定外部再投影的论证不变，且无需在估计中把面数作为几何常数。单面内部只须[根盒位置](array.md)的条件，整片横宽也不作常数。

每一档的根数至多 $C R^{\rho+2+2\tau}/s^2$。以 $X$ 表整个负端真角表，按链式法则逐层删去最细一档、各层中逐面删除。于是
$$
  I(X:Y\mid Y^*)\le
         C R^{\rho+2+2\tau}\lambda^p
                   \sum_{s\le m} s^{p(2-q_-)-2}
     \le C R^{\rho+2+2\tau-p(2-d-\omega)+\eta[p(2-q_-)-2]}.         \tag{8}
$$
这里为二进求和。由 (1)，先选 $q_-$ 充分靠近 $q$，再选 $\omega,\rho$ 足够小，$\tau$ 按[采样](bank.md#采样)选取，则指数严格为负，且 $\mu_m$ 以负幂趋零。由条件 Pinsker 和 $|F|\le1$，
$$
                   \|E[F\mid Y]-E[F\mid Y^*]\|_2^2
                                          \le 2 I(X:Y\mid Y^*).
$$
合用 (7) 即得 (3)，减小 $\delta$。由零面分隔和条件收缩立即得到 (5)。

方向数至多 $C R^{\rho+2+2\tau}/m^2$，每个方向的真方差至多 $C \lambda B_m$。再使 $\rho+2\tau+\omega+(q-q_-)\eta<\zeta$ 即得 (4)。这里给出了原格对真面预测的逼近；直接把增长维数的整列 $Y^*$ 换成连续场读数仍需误差控制。
