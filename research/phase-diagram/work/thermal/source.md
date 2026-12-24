# 用实源熵估计变温导数

沿用[有序横向谱](shell.md)的记号，在三维单位球面最近邻模型取任意 $2\le N<\infty$，$J$ 是有序集中的任意紧区间。以下为研究推导，待复核。相较[零场不变块](bias.md)，这里在 Fourier 场下测量真实总能量，使用其对数矩母函数的二次上界。

## 结论

对 $h>0$ 充分小，$R=h^{-1/2}$，任意 $\epsilon>0$，有

$$
  \begin{aligned}
     |\partial_\beta Q_h(k)|&\le C_\epsilon R^{3+\epsilon}(1+R|k|)^{-1},\\
     |\partial_\beta M_\beta(h)|&\le C_\epsilon R^{2/5+\epsilon},\\
     |\partial_\beta^2 M_\beta(h)|&\le C_\epsilon R^{2+\epsilon}.
  \end{aligned}                                                       \tag{1}
$$

第一式用于所有 $k\in[-\pi,\pi]^3$。因此任意 $0<\gamma<3/4$、$0<\eta<1/4$ 时，

$$
     \boxed{\qquad
           m\in C^\gamma(J),\qquad
           A,\rho,d\in C^\eta(J).
            \qquad}                                                   \tag{2}
$$

这里 $A=m^2/\rho,\ d=(N-1)(m/\rho)^{3/2}/(16\pi)$。第二行导数也可直接由第三行与[纵向余项](bias.md#纵向谱的费用)用差商得到，文末给出办法。

## 实倾斜和能量

可将 $J$ 稍稍加宽至仍在有序集中的紧区间。取[不变块](shell.md#不变块)中的周期盒，$L\asymp R^{1+\delta}$，$V=L^3$，$\delta>0$ 固定充分小，$\mu$ 为带齐次纵向场 $h$ 的律。$U$ 表示所有无向近邻键的点积之和。由[能量界 (3)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/temperature.md#一均匀二阶估计)，对于 $|s|$ 足够小，

$$
        \log \mu e^{s(U-\mu U)}\le C V s^2,
$$

因为实际变温线段上的 $\operatorname{Var}U\le C V$。取任一分量的余弦或正弦和 $X(f)$，频率为 $k$，记 $P(k)=R^2(1+R|k|)^{-2}$，对实 $|t|$ 足够小，

$$
        d\mu_t\propto e^{t h X(f)}d\mu,\qquad
        H(\mu_t\mid\mu)\le C V h^2 P(k)
$$

由[频带实源的证明](shell.md#在真实倾斜下读一个频带)得到。取 $s=\pm h\sqrt{P(k)}$，熵不等式给出

$$
         |F(t)|\le C h\sqrt{P(k)},\qquad
         F(t)=V^{-1}(\mu_t U-\mu U).
$$

此处 $F$ 在固定小复圆盘内解析且有至多多项式增长。事实上每个能量乘积可用两枚单位点源对对数配分的二阶导数及一阶导数乘积表示。两枚源取场 $h$ 乘固定小参数，连同 $t$ 一起在[球面锥管](../../../ising-to-o-n/work/continuity/cone-source.md#实铁磁图)内。对数配分比的实部至多 $C V h$，在更小圆盘用实部界和 Cauchy 估计即可。因此按[实轴插值](shell.md#在真实倾斜下读一个频带)，对 $F''(0)$ 只须多付 $C_\epsilon R^\epsilon$，因为 $h\sqrt P\ge c R^{-2}$。两种相位相加，若 $X(k)$ 是中心化的分量 Fourier 和，有

$$
   \left|\frac1V\operatorname{Cov}_\mu(U,|X(k)|^2)\right|
                 \le C_\epsilon R^{2+\epsilon}\sqrt{P(k)}.             \tag{3}
$$

对纵向零频也成立，二阶倾斜导数恰好给中心化平方与能量的协方差。

对[频带](shell.md#不变块) $D_n$，有 $0\le w_n\le W_n$ 和

$$
       \frac1V\sum_k w_n(k)\sqrt{P(k)}
              \le\left(\frac1V\sum_k w_n(k)\right)^{1/2}
                   \left(\frac1V\sum_k w_n(k)P(k)\right)^{1/2}
              \le C n^{-2}.
$$

分别用 (3) 和 $U,D_n$ 的方差界得

$$
        V^{-1}|\operatorname{Cov}_\mu(U,D_n)|
          \le C_\epsilon\min\big(R^{2+\epsilon}/n^2,\sqrt n\big).
$$

在 $n=R^{4/5}$ 左右按二次幂分开求和，由 $M_L[T_\Sigma]=-\sum_n[D_n]$ 得 $|\partial_\beta M_L|\le C_\epsilon R^{2/5+\epsilon}$。

还可在真正的齐次场 $h(1+t)$ 下直接读 $V^{-1}\operatorname{Var} U$。它在固定小实区间上有界，在固定更小复圆盘上按刚才的论证用至多四枚点源即可得多项式界。对一阶导数作实轴插值，得到

$$
                  h|\partial_\beta^2 M_L|\le C_\epsilon R^\epsilon .
$$

## 传到体极限

对固定小场，有限盒与体量的随温度导数可用[加倍比较 (6)](spectrum.md#从有限周期传到体谱)和有限差商传递。具体对体磁化、体谱沿周期盒的加倍列，函数值相邻差在 $J$ 的小邻域内一致小于任意负幂。对谱可把频率限制去掉。在盒内用中心化代表 $x$ 的 $K_{h,L}(x)$ 直接作有限 Fourier 和，原比较中的近区和远区绝对误差仍然适用。有限盒内每一次 $\beta$ 导数只付边数固定倍数，故用步长 $L^{-j}$ 的差商与二阶差商，先选 $j$ 充分大，再任意提高函数值比较精度，得到相邻盒前两阶导数也任意幂接近。加倍求和给出体量存在相应导数，误差对最初的盒也是任意幂小。磁化两行因此成立。

为说明谱在任意频率的第一行界，允许在 (3) 中将 $X(k)$ 的 $k$ 换成非格频率。此时相关平方读出的周期核带三角窗，不能直接代替体谱。可改为对导数本身作插值。对任意固定多重指标 $\alpha$，上述加倍比较在频率导数后至多多付边长的 $|\alpha|$ 次幂，故

$$
          \sup_k|\partial_k^\alpha\partial_\beta Q_h(k)|
                          \le C_\alpha L^{6+|\alpha|}.
$$

要使频率插值误差任意幂小，还须把 $L^{|\alpha|}$ 改成比格距倒数小的尺度。为此用同一加倍比较于边长 $L'\asymp R^{1+\delta/2}$ 的较小周期盒，得到 $C_\alpha (L')^{6+|\alpha|}$ 的界。将 (3) 在边长 $L$ 的周期格频率上先传给体量，再沿每个轴在固定个最近格点间作高阶插值，误差至多 $C_j(L')^6(L'/L)^j$。取 $j$ 充分大即可，附近的 $(1+R|k|)$ 一致可比。由此得 (1) 第一行。

## 取温度连续模

令 $\Delta=|\beta'-\beta|>0$。由[纵向余项](bias.md#纵向谱的费用)，对 $b<1/5$，两档消去 $\sqrt h$ 项得

$$
  m_\beta=\frac{\sqrt2 M_\beta(h)-M_\beta(2h)}{\sqrt2-1}
                           +O_b(R^{-1-b}).
$$

用 (1) 第二行在 $J$ 上积分，得 $|m_{\beta'}-m_\beta|\le C(\Delta R^{2/5+\epsilon}+R^{-1-b})$。取 $R=\Delta^{-5/8}$，得 (2) 中的第一项。另取 $R=\Delta^{-3/4}$，$k=R^{-1}\mathbf e_1$。对 $b<1/3$，由[横向谱 (1)](shell.md)，

$$
          R^{-2}Q_h(k)=\frac{m^2}{m+\rho}+O_b(R^{-b}).
$$

(1) 第一行给左边两端温差至多 $C\Delta R^{1+\epsilon}$，因而 $m^2/(m+\rho)\in C^\eta$ 对每个 $\eta<1/4$ 成立。由 $m,\rho$ 连续且严格正，得 (2) 的其余各项。

最后给第二行的替代证明。定义 $B_R=(\sqrt2 M_\beta(h)-M_\beta(2h))/(\sqrt2-1)$。对二次幂比的相邻两级，$B_R-B_{2R}=O_b(R^{-1-b})$，且二阶温度导数至多 $C_\epsilon R^{2+\epsilon}$。差商优化给一阶导数 $O(R^{(1-b+\epsilon)/2})$。按二次幂向下求和直至固定尺度，得 $|\partial_\beta B_R|\le C_\epsilon R^{2/5+\epsilon}$。再对 $M_\beta(h)=(1-1/\sqrt2) B_R+M_\beta(2h)/\sqrt2$ 迭代即得第二行。此法只需齐次场，不需要复温度解析性。

有序分支右端若有限，上述常数仍可能发散。这里并未得到从右端往回一致的单侧界。
