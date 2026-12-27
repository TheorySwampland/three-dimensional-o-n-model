# 真实磁化率倍增时只有未由近处立方体读出的热涨落有效

研究推导，待复核。三维最近邻球面，任意固定有限 $N\ge2$，正紧逆温区间。用[全格真键响应](whole.md)的点积归一 $G,s,X_r,T$ 和 $H=1+p''$。在可和分支中，零场每点压强 $p$ 实解析。记 $U_x$ 为以 $x$ 为最小顶点的基本立方体上十二条棱的能量和除四，$B_l=[0,l)^3\cap\mathbb Z^3$。在各温度的零场偶周期极限中令
$$
            V_l(\beta)=l^{-3}\operatorname{Var}\sum_{x\in B_l} U_x .
$$
在可和点，$0\le V_l\le p''$ 且 $V_l\to p''$，由[立方体的反射和能量和](../pressure/remainder.md#立方体的全部线性组合)或其零场可和部分的证明。这里包括 $N=2$，只需可和分支内的一致指数尾及立方体谱单调。

## 一次真实跨越

取任意可和闭区间 $I$，两端记 $\beta_1,\beta_2$，次序任意，要求
$$
      s(\beta_1)=s_0,\qquad s(\beta_2)=2s_0,\qquad
                      s_0\le s(\beta)\le2s_0\quad(\beta\in I).
$$
令 $R$ 为满足 $X_R(\beta_2)\ge3s_0/2$ 的最小正整数。取任意 $l\ge2$ 满足 $l^5\le s_0$，定义
$$
         h_l(\beta)=p''(\beta)-V_l(\beta)+H(\beta)/l .
$$
则
$$
 \boxed{\qquad
     R^{-3/2}\lesssim\int_I
               \sqrt{h_l(\beta)\log\frac{eH(\beta)}{h_l(\beta)}}\,d\beta .
       \qquad}                                                      \tag{1}
$$
因为 $h_l\le H$，这不超过[原跨越 (2)](../targetclock/shellrate.md#一次真实磁化率跨越的温度长度)的右侧积分乘常数，$p''$ 有一致正下界。允许 $l$ 逐次增长。在同一 $I$ 及 $l$ 上，另有
$$
          R^{-3}\lesssim |I|\left(\int_I h_l\right)
                       \log\left(\frac{e\int_I H}{\int_I h_l}\right).
                                                                    \tag{2}
$$
这是 Cauchy 和以 $h_l\,d\beta$ 作权的 Jensen。两式不读区间外的温度。

## 比热的远尺度部分

取[真键预测界 (1)–(2)](../targetclock/energy.md#保留平方和的逐点估计)的 $B(t)$，也兼顾[远部](whole.md#远部保留两份真实谱)和[一近一远](layers.md#只用同温比热的近磁点响应)中的固定倍数。写 $b_t=t^{3/2}B(t)$，$t$ 取二幂。则可使
$$
                \sum_{t\ge l^2} b_t^2\lesssim h_l .                \tag{3}
$$

为证这一点，令 $\mathcal S(k)$ 为 $U$ 的中心化协方差谱，原点值为 $p''$，逐坐标随绝对值增大不增。$\nu$ 为沿第一轴从时间一层开始的正谱测度，$E$ 为转移能量。由[谱档的下降量](../targetclock/energy.md#保留平方和的逐点估计)，置 $A(q)$ 为 $\mathcal S$ 在 $[-C_1 q,C_1 q]^3$ 中的平均，充分小的二进 $q_0\asymp c/l$ 下，
$$
 \int_{1-e^{-E}\le q_0} E^{-3}\,d\nu
       \lesssim\sum_{q\le q_0}\big(A(q)-A(2q)\big)
       = p''-A(2q_0)\lesssim p''-V_l .
$$
这里 $q$ 也是二进，最后一步用 $V_l$ 等于 $\mathcal S$ 对乘积 Fejér 核的平均。这个概率密度在 $[-2C_1 q_0,2C_1 q_0]^3$ 内至少 $c' l^3$，只需固定 $c$ 足够小。比较的函数是非负的 $p''-\mathcal S$。

在 $t\ge l^{3/2}$，其余谱档 $E\gtrsim l^{-1}$ 在轴协方差中按 $e^{-c't/l}$ 衰减，故总和乘 $t^3$ 后至多 $C/l$。在所留的低频，直接用 $\sum_t t^3 e^{-c'tE}\lesssim E^{-3}$。无迹部分的五次衰减更足够。因此所有 $t\ge l^{3/2}$ 上的单键预测二范数平方乘 $t^3$ 之和至多 $C h_l$。最后从整面预测到 $b_t$ 只作过去各二进档的卷积，按上述真键估计的 $\sigma=3$，平方费用从 $u$ 档到 $t\ge u$ 档至多乘 $C(u/t)^3$。$u<l^{3/2}$ 传到 $t\ge l^2$ 的总费用至多 $C l^{-3/2}H$。这给出 (3)，固定的小 $l$ 可用全体档之和。

## 全部真键的绝对响应

对任意单个可和点、$l^5\le s$ 和任意 $x$，$d=1\vee|x|_\infty$，$a_d=X_d/d^3$，有
$$
             \boxed{\quad T(x)\lesssim
           \sqrt{s a_d\,h_l\log(eH/h_l)} .\quad}                   \tag{4}
$$

先看 $t<l^2$。近部按[近磁点响应 (3)](layers.md#只用同温比热的近磁点响应)只付 $C\sqrt{H a_d X_{C l^2}}$。远部按[两份谱 (4)](whole.md#远部保留两份真实谱)和该文 (2) 也至多为此数。由[盒间比较](../response/ratio.md#三个同尺度量) $X_{C l^2}\lesssim l^4\le s/l$，故合计足够。

$t\ge l^2$ 的远部仍按两份谱的 Cauchy，只将能量预算换成 (3)。近部用[一近一远 (4)](layers.md#只用同温比热的近磁点响应)。首项同样作两份谱的 Cauchy，代价 $C\sqrt{s a_d h_l}$。余项在 $t\ll d$ 时至多 $C\sqrt{s a_d H}(t/d)^{\eta/2}$。另一方面，对任意近部档，包括 $t\asymp d$，整档也有[真键逐点估计 (1)](../targetclock/energy.md#保留平方和的逐点估计)相加所得的 $C\sqrt{s a_d}\, b_t$。所以除去首项的费用，只需加总
$$
          \sqrt{s a_d}\sum_{l^2\le t\le C_*d}
                         \min\{ b_t,\sqrt H(t/d)^{\eta/2}\}.
$$
在 $t/d\le(h_l/H)^{1/\eta}$ 上加几何级数，其余至多 $C_\eta\log(eH/h_l)$ 档，用 (3) 作 Cauchy。这给出 (4)。

由[可和区的真实导数](../disorder/slope.md#体极限)与[固定次数的统一指数尾](../disorder/stable.md)可在任一内点将所有键的协方差相加得到齐次热导数。因此
$$
      |\partial_\beta X_R|\le\sum_{x\in Q_R}T(x)
             \lesssim R^{3/2}\sqrt{s X_R\,h_l\log(eH/h_l)} ,
$$
用 $X_d\le X_R$ 后逐壳相加。沿 $I$ 积分，$X_R$ 的两端差至少 $s_0/2$，得 (1)。

## 可和分支的任一有限端点

记 $\beta_0$ 为该端点，令 $\beta$ 从分支内趋于 $\beta_0$，$D=|\beta-\beta_0|$。从 $\beta$ 走到该侧第一次增至 $2s(\beta)$ 的位置 $\beta_2$，取此前最后一次等于 $s(\beta)$ 的位置为 $\beta_1$。这只用[磁化率在端点趋于无穷](../disorder/slope.md#体极限)。仍按上文取 $R$。若在该侧
$$
     \lim_{D\downarrow0} D^{-1}\int_{[\beta,\beta_0]}p''(u)\,du
                =\limsup_{l\to\infty} V_l(\beta_0) <\infty,         \tag{5}
$$
积分区间取两端间的无向段，端点单点不计，则
$$
            \boxed{\qquad D R^{3/2}\longrightarrow\infty .\qquad}  \tag{6}
$$
这里 (5) 是额外条件，不从发散集上的几乎处处结论代入给定端点。确实每个固定 $V_l$ 在 $\beta_0$ 连续，按[零场平移不变态分类](../../input/README.md#哪些温度必须分清)能量的局部矩沿变温收敛。先固定 $l$，取 $D\downarrow0$，再沿 (5) 中实现上极限的 $l$ 取大。$I$ 上的 $\int h_l$ 用整个端点段的积分上界，因为在该段内部 $h_l\ge0$。归一为除以 $D$ 后，该上界在此顺序下趋零，$\int_I H/D$ 则有界。代入 (2) 即得 (6)。

因而若 $R=O(D^{-2/3})$，要么该侧平均比热无有限极限，要么其极限严格大于端点任意大固定盒能量方差的上极限。这里没有从磁化率本身的下幂推出相关半径的这一限制，也未排除半径增长更快的可和分支。

最后一项有定量的单列版本。沿任何 $R\le C_0 D^{-2/3}$ 的序列，若同侧平均比热的下极限 $v$ 有限，令 $V_*=\limsup_{l\to\infty}V_l(\beta_0)$，则
$$
        (v-V_*)\log\frac{e(1+v)}{v-V_*}\ \gtrsim\ C_0^{-3}.         \tag{7}
$$
左端在差为零时按零计。事实上在实现 $v$ 的子列先固定 $l$，由 $p''\ge V_l$ 得 $v\ge V_l(\beta_0)$。将 (2) 中两份积分扩大到整个端点段，右侧只会增大，因为 $u\log(e w/u)$ 在 $0\le u\le w$ 分别随两参数不减。除以 $D^2$ 后送子列到端点，两份平均分别趋于 $v-V_l(\beta_0)+(1+v)/l$ 与 $1+v$。再送 $l$ 到实现 $V_*$ 的子列即可。这里仅用分支内一侧的真实曲率积分，不用相界另一侧的温度。
