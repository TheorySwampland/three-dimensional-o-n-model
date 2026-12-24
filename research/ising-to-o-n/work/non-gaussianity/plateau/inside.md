# 稀疏累加的内侧倾斜有小平方积分

**研究推导，待复核。** 取[振幅开关](../cascade/switch.md#一份时钟)的三维最近邻零场球面模型，$N=3,4$ 用偶周期磁化率端点 $\beta_*$，XY 也可用自由磁化率端点 $\beta_\chi$。用[正权表](../cascade/row.md#只按振幅协方差选取正权)的几何，$n=R^3,\ b=b_R,\ Y=nb^2,\ \rho=1+\eta,\ \gamma=1-3\eta$，取该页的二荷纪录、$0<\delta<1/4$ 和充分小的 $\eta$。仍按面逐次给振幅报告。这里解决[附加小场](../cascade/shadow.md#更强的时钟条件)中稍小参数的平方积分问题。结论可同时支付一列中所有代表位置，保留 $\tau$，但不能直接用于限制参数自身的大值。

## 结论

固定一个由 $vR$ 张面组成的对齐块 $D_0$，$\tau\in(0,1]$，各点在其所属面的一单位时段中以可预测速率 $\lambda_k=\tau\omega_k/Y$ 读取。允许按[有限套时钟 (1)](../cascade/finite.md#速率和矩条件)减速，本页只用 $\omega_k\le d_k^{-8}$。开关先验及实际报告下的期望写为 $\mathbb E$，时刻 $s$ 的后验为 $\pi_s$。取 $D_0$ 上的非负可预测权 $a_k$，逐路径满足
$$
     0\le a_k\le1,\qquad
         \int_{D_0}\sum_k a_k^2/\omega_k\,ds\le n v^{2-\delta}.
$$
零速率处 $a_k=0$ 并约定 $0/0=0$。置
$$
  \begin{aligned}
       M&=nbv^{1-\eta},&
       V_s&=M^{-1}\int_{D_0\cap[0,s]}\sum_k a_k(q_k-\pi_t q_k)\,dt,\\
       L_s(r)&=\pi_s e^{rV_s},&
       \Delta_k(r)&=\frac{\pi_s(q_k e^{rV_s})}{L_s(r)}-\pi_s q_k .
  \end{aligned}
$$
被积系数在 $t$ 取值。$\pi_s$ 作用于固定历史后的原图读数。设对某个 $\alpha\ge1$ 有
$$
                      \sup_{s\in D_0}\mathbb E e^{\alpha |V_s|}\le C_0 .
                                                                    \tag{1}
$$
例如若另有 $\int\sum a_k\omega_k^{-1/8}\le n v^{2-\delta}$，可以用[两份额外后验 (2)–(3)](../cascade/shadow.md#用两份额外后验估计指数矩)在原参数 $\pm\alpha$ 截住漂移取得 (1)。

则有
$$
 \boxed{\quad
    \mathbb E\int_{D_0}\sum_k\lambda_k
                     \sup_{|r|\le\alpha/16}|\Delta_k(r)|^2\,ds
          \lesssim_{C_0}\tau\alpha^2 v^{\gamma+(1-\delta-\eta)/3}.
           \quad}                                                     \tag{2}
$$
常数还允许依赖固定模型、几何及纪录参数。因为 $V_s$ 在固定历史后逐坐标递增，后验的逐点倾斜保持振幅 FKG，$\partial_r\Delta_k(r)=\operatorname{Cov}_{\pi_s^r}(q_k,V_s)\ge0$。因此只须检查两个内端。

## 逐时减均值后的增量

记 $u=\tau v^\gamma$。若 $J=[a,e]\subset D_0$ 是确定子段，长占整段的比例为 $h$，则
$$
 \begin{aligned}
     \|V_e-V_a\|_2 &\lesssim v^{(1-\delta-\eta)/2} h^{\gamma/2},\\
     \|V_e-V_a\|_8 &\lesssim h^{1-\eta},\\
     \|V_e-V_a\|_4 &\lesssim v^{(1-\delta-\eta)/6}h^\ell,
           \qquad \ell=\gamma/6+2(1-\eta)/3 .
 \end{aligned}                                                       \tag{3}
$$
第一式是在[顺序时钟](../discovery/tilt/clock.md#伴随估计)的对偶积分中取 $a_k/(M\sqrt{\lambda_k})$。子段的时钟常数为 $C u h^\gamma$，见[子段计算](../cascade/weight.md#一段中的浅点与有符号累加)。由此平方上界为 $C u h^\gamma (Y/\tau)n v^{2-\delta}/M^2$。最后一式在前两式间插值。

为证第二式，令 $B_t=V_t-V_a$ 于 $t\in J$。有
$$
    d(\pi_t B_t)=
           \sum_k\sqrt{\lambda_k}\,\operatorname{Cov}_{\pi_t}(B_t,q_k)
                                                  \,dW^{\rm in}_k .
$$
系数形成时的漂移是已减均值的一次量，取 $\pi_t$ 后为零。$\pi_t V_t$ 在整个 $D_0$ 上亦为鞅。对 $B_e-\pi_e B_e$ 用[有符号累加 (3)](../cascade/response.md#一段内的平方积分)，八次范数至多 $C h^{1-\eta}$。对 $\pi_e B_e$ 的鞅同样作时间二分。每对左右兄弟区间 $L,B$ 各长占整块比例 $h'$，在 $B$ 里累计左段已形成的 $V_{\rm end(L)}-V_{\rm start(L)}$ 与 $q_k$ 的后验协方差。可先把左段读数减去左段末后验均值，八次范数至多 $C(h')^{1-\eta}$。由[高阶时钟 (3)](../discovery/tilt/leg.md#一段时钟的高阶估计)，相应平方函数的八次范数至多 $C\sqrt u(h')^{\gamma/2+1-\eta}$。同级右段互不交，先加平方再开根，故同级多付至多 $(h/h')^{1/2}$。逐级几何求和后用鞅平方函数估计得 $\|\pi_e B_e\|_8\lesssim\sqrt u h^{\gamma/2+1-\eta}$，即得 (3)。时间二分可先固定格距，任一尚未完成的小段的读数由长度乘固定格距常数上控，故无对角余量。

## 对指数先拆时间

固定 $|r|=\alpha/16$，令 $F_t=e^{rV_t}$。按 (1)、(3) 和 Hölder，
$$
     \|F_e-F_a\|_3
       \le |r|\,\|V_e-V_a\|_4(\|F_e\|_{12}+\|F_a\|_{12})
       \lesssim_{C_0}\alpha v^{(1-\delta-\eta)/6} h^\ell .
$$
沿 $D_0$ 的左右兄弟段展开 $F_s-1$，在右段仅需处理左段的端值差，固定该左段历史以后可用高阶时钟。与上节一样，同级先按平方相加。于是
$$
    \left\|\left(\int_{D_0}\sum_k\lambda_k
                 \operatorname{Cov}_{\pi_s}(F_s,q_k)^2\,ds
                                        \right)^{1/2}\right\|_3
       \lesssim_{C_0}\sqrt u\,\alpha v^{(1-\delta-\eta)/6}
                     \sum_{j\ge1}2^{-j(\gamma/2+\ell-1/2)} .
$$
级数有界。由 Jensen，$L_s(r)^{-1}\le e^{-r\pi_s V_s}$，右侧为非负下鞅。Doob 及 (1) 给 $\|\sup_s L_s(r)^{-1}\|_6\lesssim_{C_0}1$。用 $\Delta_k(r)=\operatorname{Cov}_{\pi_s}(F_s,q_k)/L_s(r)$ 及 Hölder 即得 (2)。上述分解不把逐时形成的 $V_s$ 误作一份预先给定的原图变量。

## 一列中同时计数

例如在[每块至多 $C v^{-2-3\eta}$ 个代表](../cascade/row.md#只按振幅协方差选取正权)的每一行都满足 (1)，记该行的位移为 $\Delta_{ck}$。取 $\alpha=v^{-\chi}$，其中 $0<\chi<1/50$。对 $0<d<1/20$，有
$$
   \frac1{nv}\mathbb E\int_{D_0}\sum_k\omega_k^{3/4}
       \mathbf1_{\{\omega_k^{1/8}
             \max_c\sup_{|r|\le\alpha/16}|\Delta_{ck}(r)|
                                    >b v^{-1+d}\}}\,ds
       \lesssim_{C_0} v^{(1-\delta-\eta)/3-2\chi-2d-6\eta}.
$$
确实在单行上用阈值平方除 (2) 的右侧，再乘 $Y/\tau$，最后乘代表数并除 $nv$。右边为严格正幂，各档可和。原速率若还满足[平均分位条件](../cascade/finite.md#速率和矩条件)，则在全部充分小的档中曾有上述异常的活跃位置和时刻所占的期望比例可以任意小。先删去 $\omega_k<L^{-1}$，再在其余位置乘 $L^{3/4}$ 并对档求和即可。

目前这一步要在原参数有 (1)，给出的是内侧参数的估计。即使只在 $a_k>0$ 时按原参数截断，内侧位移在被截去的位置也有上述界。但单调性给出的方向是内侧位移较小，尚不能据此判断原参数截去的比例。
