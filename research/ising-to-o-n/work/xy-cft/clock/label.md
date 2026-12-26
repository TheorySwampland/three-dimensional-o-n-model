# 用一份白表识别小孔时的标签相关

**条件有限图定理，研究推导待复核。** 在[局部事件](local.md#迭代后的支撑)中，较粗层只须防较细层在它的有限自由图内留下若干小孔。下面把外部似然问题缩为**单时刻、两个图的二值标签**与磁场读数的后验相关。不需假设真外角有反向密度矩。这个标签检验的所需尾尚未证明。多时刻的用法见[逐层留孔](nest.md)。

## 两张图和同一强度的报告

沿用三维 $\beta_\chi$ 自由 XY 的 W、U，得[标准柱曲率 H](../surface/warm.md)。记 $\beta=3-2\Delta$，$1/2<\Delta<3/4$，$l=\log(e+n)$。$n$ 为充分大的二进整数。考虑以下单次试验。

* 在[第一图上的球面表](../isolation/full.md#原格检验)取终时刻 $t$，自然长度 $s=t^{-1/\beta}\le cH$。$H$ 在长度表达式中表示球面半径。原格取足够大外截断、足够小格距。$P$ 是一个有限自由子图，$Q$ 是在 $P$ 中再删若干边的自由图。
* 给定 $D$ 为一组报告位置，它落在 $k\le\sqrt n$ 个半径 $C u$ 的球内，$u=C_*n^6 b s$。$b,C_*$ 取[局部检验](local.md#从一个档转到一次局部检验)中的固定值。$P,Q$ 不同的边端点位于 $h\le n^{3/4}$ 个半径 $\epsilon s$ 的小球内，$D$ 到这些球心至少有 $s$。可取 $\epsilon=n^{-J}$，$J$ 预选充分大的固定值。
* 取位置乘子 $a(x)\in[1,5/4]$，用实际终时刻的 $T_t(x)/t$，其[设计](../isolation/mark.md#设计)记为 $U$。把报告用的球面信号乘上 $\sqrt a$ 并限制在 $D$，记所得原格向量为 $X$，包括两色及白噪声等距单位。以下各个辅助时刻**保持这个乘子**，无需为中间时刻重做空间设计。

对 $0<\tau\le t$，取 $Y_\tau=\tau X+B_\tau$。记 $p_\tau,q_\tau$ 为给定设计后分别按 $P,Q$ 取真场的端点密度，$\mu_{P,\tau},\mu_{Q,\tau}$ 为相应后验。令
$$
   H_\tau=\log(q_\tau/p_\tau)(Y_\tau),\qquad
   r_\tau=\tau^{-1/\beta},\qquad
   \tau_0=\min(u,cH)^{-\beta}.
$$
于是 $0\le\log(t/\tau_0)\le C_b l$。只在 $[\tau_0,t]$ 用下列分片。把 $D$ 分为直径至多 $C r_\tau$ 的块，按球面间距 $r_\tau$ 的分离网取最近点即可，只留非空块。块数至多 $C_b n^{19}$。记 $T_i=\sqrt\tau X|_i$，取
$$
   d_i=\mu_{Q,\tau}T_i-\mu_{P,\tau}T_i,\qquad
   e_i=d_i/\|d_i\|,\qquad K=\sqrt l .
$$
零块取 $e_i=0$。对两份后验以各半权混合，令 $Z=+1$ 表 $Q$，$Z=-1$ 表 $P$。取 $\phi_K(x)=(-K)\vee(x\wedge K)$，定义
$$
   A_\tau=\sum_i\left|\operatorname{Cov}_{\rm mix}
          \left(Z,\frac{\phi_K(e_i\cdot T_i)}K\right)\right|^2 .
$$
这里的权是**报告给定后的**权。协方差恰好等于两份截断均值的差除以 $2K$。若要先混合两个先验，把 $H_\tau\in [j,j+1]$ 的档用先验赔率 $Q:P=e^{-j}:1$，两个后验权均有固定正下界，故协方差的绝对值与上式相差固定倍数。这是单个时刻上的真实二值标签试验。

## 剩下的单时刻条件

给定足够小的固定 $\eta>0$，检验是否有 $c_1>0$ 和 $\gamma\ge0$ 满足
$$
 \boxed{\qquad
   \int_{\tau_0}^t
       Q\left\{ n/2\le H_\tau\le n,\quad A_\tau\ge\eta n/l^2\right\}
                   \frac{d\tau}{\tau}
            \le C\exp(-c_1 n/l^\gamma).
       \qquad}                                                     \tag{1}
$$
$Q$ 中包括设计平均和该图下的真实报告。只需检验[逐层留孔](nest.md)实际给出的图和位置。也可在每个 $\tau$ 取同一上界。若逐个先验混合检验，只需在 $j=\lfloor n/2\rfloor,\ldots,n$ 的每档给相应事件在混合律下以 $C e^{-j}\exp(-c_1 n/l^\gamma)$ 上界，改动 $\eta,c_1$ 即回到 (1)。这是因为该档的混合密度与 $e^{-j}q_\tau$ 可比。

**结论。** 若 (1) 成立，则对任意只读 $U,Y_t$ 的事件 $E$，
$$
 \boxed{\qquad
 Q\{H_t\ge n\}\le C e^{-c_2 n/l^\gamma},\qquad
 Q(E)\le e^n P(E)+C e^{-c_2 n/l^\gamma}.
       \qquad}                                                     \tag{2}
$$
这里没有对真外角的任意指定赋值作假设。下面先给出无条件已有的精度，再证明 (2)。

## 不用标签时的精度

即使把 $A_\tau$ 的限制去掉，(1) 左端也有 $C_b l h\,\epsilon^{\gamma_0}$ 型的上界，其中幂是某个固定 $\gamma_0>0$。准确地说，
$$
               Q\{\sup_{0<\tau\le t} H_\tau\ge1\}
                            \le C h\,\epsilon^{\gamma_0}.           \tag{3}
$$
先对每个小球依次删边。若球心距反极点至多 $\sqrt\epsilon s$，改动都在反极点 $2\sqrt\epsilon s$ 邻域中，报告距反极点至少 $s/2$。按[球面分壳](../isolation/pilot.md#反极点附近)，第一图中这是远端改动，内外半径比至多 $C\sqrt\epsilon$。若球心距反极点 $d\ge\sqrt\epsilon s$，在第一图以该球心像为中心，小球半径至多 $C\epsilon s H^2/d^2$，至报告距离至少 $c s H^2/(d(d+s))$，由立体投影距离式直接得到。比值仍至多 $C\sqrt\epsilon$。故[自由外图的比较 (1)](../risk/affinity.md)或[小洞到远壳](../stress/hole.md)给每步在 $D$ 上真角的总变差至多 $C\epsilon^{\gamma_0}$。可先固定几何使格距充分小。白表降级后同样成立。给定设计，$p_\tau/q_\tau$ 在 $Q$ 下为正鞅，因端点充分。对 $(1-p_\tau/q_\tau)_+$ 用极大不等式即得 (3)。取 $J$ 充分大可得 $n$ 的任意预定负幂，(1) 要求的是 $e^{-c n/l^\gamma}$。

## 对数级指数的方向尾

两张有限自由图上分别有下式。设 $\sigma=P,Q$，$I$ 为任意确定的块组，各块选一枚单位方向，可依赖该时刻所有报告和设计。对任意 $\lambda\ge1$，
$$
 E_\sigma\mu_{\sigma,\tau}
       \exp\left(\lambda\sum_{i\in I}|e_i\cdot T_i|^2\right)
                          \le \exp\left(C\lambda^{3/\beta}|I|\right).
                                                                    \tag{4}
$$
这里只在固定 $n$ 后对有限的 $\lambda$ 使用，原格取足够细。将 $\tau$ 提高到 $\lambda\tau$，再按高斯桥生成旧报告。给定新报告，旧报告及其选出的方向无须另看真场。每个旧块可按长度 $r_\tau\lambda^{-1/\beta}$ 切成至多 $C\lambda^{3/\beta}$ 个新块。在各个旧方向上作 Cauchy，用分块方向模长平方和至多一，
$$
          \lambda|e_i\cdot T_i|^2
               \le\sum_{a\subset i}
               \big|\widetilde e_{ia}\cdot (\sqrt{\lambda\tau}\, X)|_a\big|^2 .
$$
这里 $\widetilde e_{ia}$ 是方向限制后的单位向量，零向量仍取零。可先固定一个全域细网，再与各旧块相交，每个细网块遇到的旧块数固定有界。按[附带独立方向 (3)](../isolation/pilot.md#附带独立方向)在新尺度只需固定指数。该处的原格证明对删弱图也成立，给定扩大区外真角的[两副本增边](../exit/pinning.md#两副本的增边)只用本图，正向删边费用按 H 计算，自由图重叠指数可按 Ginibre 补回到全格。余下[原格薄带递推](handoff.md#局部端点熵与分组)只用同一上界和任意位置降级。故允许删去 $D$ 外的报告。固定 $n$ 后 $\tau$ 在紧区间，可按二进带用较晚端强度与有界乘子作同一估计。这就得到 (4)。

令
$$
    W_\sigma=\sum_i \mu_{\sigma,\tau}
                      \left(|e_i\cdot T_i|^2\mathbf1_{\{|e_i\cdot T_i|>K\}}\right).
$$
对任意固定 $L>0$，充分大 $n$ 时有
$$
                         E_\sigma e^{L l W_\sigma}\le2 .            \tag{5}
$$
先用 Jensen，再展开
$e^{L l x^2\mathbf1_{\{|x|>K\}}}\le1+e^{2L l x^2-L l K^2}$。由 (4)，每枚位置只付 $\exp(C(2L l)^{3/\beta}-L l^2)$，可抵消块数的任何固定幂，因为 $3/\beta<2$。这正是把任意**固定**的方向指数提升到 $L l$ 的理由。

## 穿过一个似然区间

置 $G_\tau=\sum_i\|d_i\|^2$，由截断及 Cauchy，
$$
                        G_\tau\le8l A_\tau+4(W_P+W_Q).              \tag{6}
$$
初始表在 $k$ 个自然球内，或整个球面只需固定个自然球。由[补充报告](../isolation/pilot.md#取整表)给两张图各自的报告相对纯噪声的正负固定阶矩上盖 $e^{C k}$，证明中的子图适用性同 (4)。对纯噪声作 Cauchy，
$$
                Q\{H_{\tau_0}\ge n/2\}\le e^{-n/2+C k}.
$$

在 $Q$ 下，$H_\tau$ 有分解
$$
              dH_\tau=dM_\tau+\tfrac12 G_\tau\,d\tau/\tau,
                 \qquad d[M]_\tau=G_\tau\,d\tau/\tau.              \tag{7}
$$
在有限表上，任一密度除以纯布朗端点密度为
$Z_\sigma=E_{\sigma,X}\exp(\langle Y_\tau,X\rangle-\tau\|X\|^2/2)$。
微分 $\log Z_Q-\log Z_P$，用 $dY_\tau-\mu_{Q,\tau}X\,d\tau$ 是 $Q$ 下的创新布朗运动，即得 (7)。这一步可全在固定设计下进行，随后才按设计平均。

只保留可预测指示 $I_\tau=\mathbf1_{\{n/2\le H_\tau\le n\}}$ 上的鞅增量。令
$$
        V=\int_{\tau_0}^t I_\tau G_\tau\frac{d\tau}{\tau},
             \qquad \widetilde M_v=\int_{\tau_0}^v I_\tau\,dM_\tau .
$$
有
$$
                        Q(V>n/8)\le C e^{-c n/l^\gamma}.           \tag{8}
$$
事实上在 $A_\tau<\eta n/l^2$ 上，(6) 首项积分至多为 $8 C_b\eta n$。取 $\eta$ 足够小使其小于 $n/32$。在另一部分用 $A_\tau\le C_b n^{19}$ 乘 (1)，再用 Markov 不等式。对 $W_\sigma$，固定 $\kappa$ 充分小，使 $8 C_b\kappa n<n/32$。由 (5)，
$$
  E_Q[I_\tau W_\sigma\mathbf1_{\{W_\sigma>\kappa n/l\}}]
                   \le e^n E_\sigma[W_\sigma\mathbf1_{\{W_\sigma>\kappa n/l\}}]
                   \le C e^{n-L\kappa n/2}.
$$
此处只从给定报告后的 $W_\sigma$ 换测度。取 $L>6/\kappa$，再积分及取 Markov 即得 (8)。

在初值小于 $n/2$ 而路径达到 $n$ 时，取首次到达 $n$ 前最后一次到达 $n/2$ 至第一次到达 $n$ 的区间。此段内 (7) 的鞅增量等于 $\widetilde M$ 的增量，故若 $V\le n/8$，必有 $\sup|\widetilde M|\ge n/8$。此论证只使用连续路径在开集内的增量，可先取有理子区间再取极限。由指数鞅在二次变差达到 $n/8$ 时停止，后一个事件与 $V\le n/8$ 的交至多有 $2e^{-c n}$ 概率。结合初值估计和 (8) 就得 (2)。
