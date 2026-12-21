# 真终点反读至第一次离盒的统一时间下尾

**研究推导，待复核。** 三维临界自由 XY，假设 W 且无纯接触子列。取普通上纪录
$$
          X_i/X_R\le C_0 (i/R)^{3/2}\qquad(1\le i\le R).
$$
$R$ 二进，$E$ 是边长 $R$ 的格胞，$0\le J\le\beta_\chi$ 在同心充分大固定倍数盒内保留临界耦合，$w$ 位于该盒外。记 $h_b=G^J_{wb}$，$h(E)=\sum_{b\in E}h_b>0$。在 $\mathbb P_E=\sum_{b\in E}\mu^J_{wb}/h(E)$ 下从真实终点 $b$ 反读，$S_r$ 为首次离开 $b+Q_r$ 以前的实际总时间（不含离盒的到达步）。则有模型常数 $C,\theta>0$，允许依赖 $C_0$，使
$$
            \boxed{\qquad
               \mathbb P_E\{S_R\le u m_R\}\le C u^\theta
                              \qquad(0<u\le1),\qquad m_R=R^3 b_R .
            \qquad}                                                 \tag{1}
$$
这里 $b_R$ 是全格二荷二点轴值的平方根。与[终点周围的全程低尾](../shield/cone.md#两项推论)相比，时间只读到首次实际离盒，但增加了上纪录条件。与[反读初段 (5)](reverse.md#真终点的反读初段)相比，给出统一幂界，未动倍率不需要发散。以下均在格点操作，辅助全格桥先在固定几何下取自由盒穷竭。

## 全格的较短端距

取充分大的二进 $M$，在
$$
       R/M^2\le s\le R/M,\qquad d=R/M^3,\qquad a=R/M^6
$$
中取二进 $s$。另取整数 $K>10$ 充分大且固定，置 $l=R/M^K$，暂设 $R\ge M^{K+10}$。在边长 $s$ 的胞 $D$ 内取 $b$，$z$ 位于另一同阶窗 $V$，所有这些端距在 $[c_0s,C_1s]$，$c_0,C_1>0$ 固定。写 $\mathcal B=\{S_d\le M^{-16}m_R\}$，将证某个 $\eta>0$ 下
$$
      \frac{1}{s^6 g_s}
              \sum_{b\in D,z\in V}\mu^{\rm full}_{bz}(\mathcal B)
                            \lesssim M^{-\eta} .                    \tag{2}
$$
$g_s$ 为全格一荷轴值。对固定 $z$ 先把 $D$ 分成边长 $a$ 的小胞。由[全程时长下尾 (4)](../shield/cone.md#两项推论)，各个小胞可直接只在胞内计时，得到
$$
     \frac{1}{s^6 g_s}
       \sum_{b\in D,z\in V}
       \mu^{\rm full}_{bz}\{T_{b+Q_a}\le 2M^{-1}m_a\}
                                  \lesssim M^{-\eta_0}.             \tag{3}
$$
这里 $M$ 足够大使 $z$ 离每个小胞充分远。由滑动红外及[荷比的区间比较](../spectrum/transfer.md#普通二点与荷二的区间比较)，$m_R/m_a\lesssim(R/a)^2$，故 $M^{-16}m_R\le M^{-1}m_a$。只需控制在离开 $b+Q_d$ 以后对 $b+Q_a$ 的迟返时间。

在离开步停止，尚未读本次时间，前缀点集为 $\mathcal P$。先处理距 $\mathcal P$ 至少 $C_2 l$ 的部分，$C_2$ 充分大。将 $b+Q_a$ 按边长 $l$ 的胞覆盖。每个用到的胞 $B$ 的大倍数邻域尚未动，由[远端相对矩 (3)](power.md)，给定前缀后该胞的后段一次矩至多
$$
                   C q_l g_s\sum_{y\in B} F^p_{v y},
                    \qquad q_l=b_l/g_l .
$$
$v$ 表活动点，$p$ 是已留半径，已含外腿半径。代入前缀后，右边的胞选择限制放开。换端到 $y$ 时必先离开 $b+Q_d$，所以每个 $F^p_{v y}$ 的积分由[六面估计](../mirror/window.md#穿过窗口与绕开窗口)至多为 $C g_d$。求和并除以 $G(b-z)m_a$，得
$$
          C \frac{q_l}{q_a}\frac{g_d}{g_a}
                         \lesssim_\epsilon M^{K\epsilon-3}.
$$
固定 $K$ 后取 $\epsilon<1/(2K)$ 即可。

对距 $\mathcal P$ 至多 $C_2 l$ 的部分，用[前缀附近的时间 (2)](../clock/volume.md#结论)在尺度 $s$ 的版本。这里记录常数随 $R/s$ 的变化，以免要求 $s$ 也是上纪录。有固定 $P<\infty,\gamma>0$，
$$
 \frac1{G(b-z)m_s}
      \int\!\!\sum_{\substack{y\in b+Q_s\\
                           \operatorname{dist}(y,\mathcal P)\le C_2 l}}
                                    T_y^+\,d\mu^{\rm full}_{bz}
             \lesssim (R/s)^P \left(\frac{1+l}{s}\right)^\gamma .
                                                                    \tag{4}
$$
确实所引证明在 $i\le s$ 用到的两条尺度上界可以改用
$$
      g_i/g_s\lesssim (R/s)^{3/2}(s/i)^{3/2},\qquad
      b_i/b_s\lesssim (R/s)^{7/4}(s/i)^{7/4}.
$$
由上纪录处的原界和轴值单调就有这两式。故该页 (3) 的每个固定阶范数及 (4) 的步列邻域平均体积至多多付 $R/s$ 的固定幂。按距前缀比例 $v$ 分档时，在 $|B|>s^3\sqrt v$ 的大集合上仍用 Markov，只在概率中多付这个固定幂。其余集合所用的两偶极界按原式有 $(g_{\lfloor s v^{1/40}\rfloor}/g_s)^3$，因此也只多付固定幂，$q$ 的区间比较无损。最内层中等体积半径的二荷换算再付 $(R/s)^{7/4}$，停点就在 $b+Q_{2s}$ 内，不用大盒外的截断。其它固定倍率的比较均可直接用无纯接触的全区间界。故各层相对于 $v$ 的幂次和几何求和不变，得 (4)。

取 $K$ 使 $(K-2)\gamma>2P+16$。由 $m_s/m_a\lesssim M^{12}$，(4) 给出按 $m_a$ 读的近前缀一阶矩至多 $C M^{-4}$。合并两部分用 Markov 并代入 (3) 即得 (2)。以上无需对单对端点使用全程低尾。

## 从普通内桥回到真实外端

固定一个边长 $s$ 的胞 $D\subset E$，令 $Y=D+3s e_1$。在 $Y$ 每点 $y$，取 $k_y$ 为 $y+Q_{\lfloor c_3s\rfloor}$ 上的等权概率，$c_3>0$ 固定且充分小。将 (2) 的 $V$ 取成 $Y$ 及这些小窗的并。在 $J$ 上 (2) 仍成立，可把 $\eta$ 减小至不超过一。事实上两个近端到未动盒外均有 $R$ 以上的距离，由[近链变差比较](reverse.md#带一枚时间标记的比较)，改变外边至多损失 $C g_R$，除以 $g_s$ 至多 $C s/R\le C/M$。无需在 $J$ 上应用 (4)。

在[反读比较 (3)](reverse.md#带一枚时间标记的比较)中对 $\mathcal B$ 用离盒半径 $d$。所有 $y,k_y$ 到反读盒均有 $s$ 量级的距离，故用 $g_s$ 作为分母且常数一致。令 $H=h(D)/s^3$，$D$ 上总响应非零时，置
$$
 \begin{aligned}
 P(y)&=\frac1{s^3 g_s b_s}\sum_{b\in D}
                  \int\mathbf1_{\mathcal B} T_y\,d\mu^J_{b k_y},
   & Q(y)&=\frac1{s^3 g_s}\sum_{b\in D}\mu^J_{by}(\mathcal B),\\
 W(y)&=\frac{U_y^J(w,k_y)}{b_s H},
   & L(y)&=h_y/H .
 \end{aligned}
$$
由该比较，
$$
   \frac1{h(D)}\sum_{b\in D}\int\mathbf1_{\mathcal B}
                      \frac{T_Y}{m_s}\,d\mu^J_{wb}
           \lesssim\frac1{s^3}\sum_{y\in Y}[L(y)P(y)+W(y)Q(y)].     \tag{5}
$$
按该页证明，$P,Q$ 一致有界，且 $s^{-3}\sum_Y Q\lesssim M^{-\eta}$。对 $P$ 用 $k_y\le C/s^3$ 在共同窗上放大，以 (2) 和近桥时间二矩作 Cauchy，得 $s^{-3}\sum_Y P\lesssim M^{-\eta/2}$。该二矩也由[相对矩 (2)](power.md)得到，先固定 $b$，把 $Y,k_y$ 包在离 $b$ 正距的格胞内。

在这个有限尺度，[外端权的高次可积性](../interior/response.md#外端权的局部一致可积性)对 $L$ 一致成立，因为只用内盒的平均值下界和固定倍数的未动区。由[稀疏集时长 (1)](sparse.md)改用 $Y$ 所在的同阶加厚胞，$s^{-3}\sum_{y\in B} W(y)\lesssim (|B|/s^3)^\xi$ 对所有 $B\subset Y$ 成立，$\xi>0$。这里加厚胞总响应与 $h(D)$ 的比较仍用平均值下界。把 $P,Q$ 分为超过 $M^{-\eta/4}$ 和其余两部分，即得 (5) 右端至多 $C M^{-\eta'}$，$\eta'>0$ 与 $s,D$ 无关。

## 不另付外壳的一次标记

按[定向试验 (1)](../shield/cone.md#直接迭代)，在 $[R/M^2,R/M]$ 中选 $n\gtrsim\log M$ 个尺度，方向固定为 $e_1$。该试验允许只从所取最大尺度开始，在对应起始子胞分别使用再求和。记含 $b$ 的第 $j$ 层子胞的平移为 $Y_j(b)$。则
$$
     \mathbb P_E\left\{\sum_j T_{Y_j(b)}/m_{s_j}\le c n\right\}
                              \lesssim M^{-\eta''}
$$
对某个 $c,\eta''>0$ 成立。另一方面，每层在 $\mathcal B$ 上的期望至多 $C M^{-\eta'}$，由 (5) 逐胞相加。因 $S_R\ge S_d$，于是
$$
          \mathbb P_E\{ S_R\le M^{-16}m_R\}
                       \lesssim M^{-\eta'}+M^{-\eta''}.             \tag{6}
$$
这里不需要外层标记在已读步列中的准确先后，只用它们相对于离盒步都处在后面。

对 $u$ 选择 $M$ 为不超过 $\min(u^{-1/16},R^{1/(K+10)})$ 的最大二进数，取整只改变常数，$M$ 有界时可先按总质量。若 $u\ge R^{-4}$，(6) 已有 (1) 的形式。若 $u<R^{-4}$，按[终点自身的停留](../shield/cone.md#两项推论)，反读第一份时间小于 $u m_R$ 的概率至多 $C u m_R\le C u R^3\le C u^{1/4}$。这证明 (1)。

若只知 $g_i/g_R\lesssim(R/i)^{3/2}$、$b_i/b_R\lesssim(R/i)^{7/4}$ 于 $i\le R$ 带更大常数，本证明仅在 (4) 使用这两个常数，最终损失至多为其固定次幂。(1) 的用途仍是反读的第一次离盒，尚未控制此后从任意远处再返回的事件。
