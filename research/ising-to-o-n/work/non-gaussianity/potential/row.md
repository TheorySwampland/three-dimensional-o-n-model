# 外端折叠只用局部的二点振幅

**研究推导，待复核。** 三维零场最近邻临界自由 XY，记号见[改图行和](shell.md)。对整数 $l\ge1$、$0\le\eta\le1/40$，假定 $M\ge1$ 且
$$
 g_t\le M(1+t)^{-3/2}
          \left(\frac{32l}{1+t}\right)^\eta\qquad(0\le t\le 32l).
                                                                    \tag{1}
$$
所有下文常数可与 $\eta$ 无关。置
$$
          \alpha=1/2+\eta,\qquad
          \gamma=1-\alpha^2,\qquad
          \tau=\frac{1+\alpha}{1-\alpha}.
$$
有以下对[两次局部折叠 (1)](../../large-charge/outerstop.md)的改进。对任意有限最近邻图 $0\le J\le\beta_\chi$ 和任意 $0\le p_i\le1$ 的带腿核 $F=F^p$，
$$
   \boxed{\quad
     F_{0b}\ \lesssim\
       M^\tau g_{\lfloor |b|/2\rfloor} l^{-3/2}
                      \sum_{l\le |z|\le4l} F_{0z}
               \qquad(|b|\ge32l).
   \quad}                                                            \tag{2}
$$
$\eta=0$ 时是振幅三次方。还可处理 $M^\eta$ 有界时只在靠近 $l$ 的尺度上振幅较小的情形。

## 一块局部平面

保留[原证明 (2)–(6)](../../large-charge/outerstop.md#一块平面附近的局部吸收)的有限图停止与半空间折叠，下面写出系数的变化。面附近一点 $x$ 到面的距离为 $d$，半径 $32\le h\le 2l$，记
$$
       u=(d+1)/h,\qquad a=M(32l/h)^\eta .
$$
在 $x+Q_{2h}$ 上 $T$ 不大于该面一份折叠参数，外部不限制。若尾段二点在 $x+Q_{2h}$ 上统一不超过 $B$，目标 $b$ 到 $x$ 的距离至少 $8h$，则
$$
       \mathbb E F_T(x,b)\ \lesssim\
             B\min\{1,\,a^{2+2\alpha}u^\gamma\}.                    \tag{3}
$$
这里 $F_T$ 表示将原临界图两腿各乘 $\sqrt T$ 并作相同边削弱的核，$B$ 可用全格轴值。只需 $u\le1$，否则直接用普通核。以 $x$ 为心在半径 $m\asymp h$、$m\le h$ 的六个面各取两份新的独立折叠，$e$ 为局部首停点到致停面的距离。致停份的失败均值至多 $C a h^\eta(1+e)^{-1-\alpha}$。略去这份参数但保留同面另一份参数，首段在浅层 $e\le m/2$ 的和按原证明 (5) 至多
$$
            C a h^{1/2}\min\{u,(e+1)/h\}.
$$
此处所用的轴值都是 $g_{c h}$ 的固定倍数尺度。较深部分按原证明 (6) 在全部位置的首段和至多 $C a(d+1)h^{1/2}$。垂直于原面作望远镜后，所用切向和由 $\sum_{j\le C h}(j+1)g_j\lesssim a\sqrt h$ 给出。于是深层和初始失败贡献至多 $C a^2 B u$，初始失败使用 $g_{2m}\lesssim a h^{-3/2}$。

用以下初等求和，两端点值也按不等号处理。对 $v,c>0$，
$$
     h^\alpha\sum_{j\ge1} j^{-1-\alpha}\min\{v,cj/h\}
                   \lesssim v^{1-\alpha} c^\alpha .
$$
确实可在 $vh/c$ 处截开，若此值小于一只须使用上界 $v$。代入 $v=u,c=1$，浅、深总和除以 $B$ 至多 $C a^2 u^{1-\alpha}$。特别地整个停止前段的系数和有这个上界。

再令 $m=h$。按原证明，对首段从 $x$ 追加一次半径 $\lfloor h/16\rfloor$ 的局部停止。新首段舍去上一批六面参数，费用至多 $C a^2 u^{1-\alpha}$。新尾段保留前次致停面另一份参数，按浅层差分给出 $(e+1)/h$ 的因子。仍可单独用原面给出的 $u$ 上界。故前述浅层和改进为
$$
          C a h^{1/2}\min\{u,a^2 u^{1-\alpha}(e+1)/h\}.
$$
这里第一项不乘 $a^2$。再付失败均值后，应用初等求和，得到 $C a^{2+2\alpha} B u^{1-\alpha^2}$。深层和初始失败已有一次幂。小的有界 $h$ 可放大常数。这证明 (3)。

## 移动面取平均

依[独立移动六个面](../../large-charge/outerstop.md#独立移动六个面)，从远处往零点读，六个面的法向位置各自独立均匀取 $[l,2l]$ 的整数，外侧深度最大的面决定给定点的局部生存参数。最大深度为 $d$，最大与次大之差加一截在 $l$ 得 $H$。需估计的入边 $x\to z$ 满足 $0\le d=d(z)<l$。给定 $z$、最大面的法向与 $d$，该面位置的费用为 $1/(l+1)$。其余面位置在 $H<l$ 每个可能值上的未归一概率至多 $5/(l+1)$，$H=l$ 可用一。

用 (3) 于 $h=\lfloor H/16\rfloor$，此时 $B=g_{\lfloor |b|/2\rfloor}$ 可统一使用。若 $d>l/2$ 或 $H$ 有界，则直接用普通上界。连同致停份的失败均值，每个位置的系数至多
$$
  C B\,a_H H^\eta(1+d)^{-1-\alpha}
          \min\{1,\,a_H^{2+2\alpha}((d+1)/H)^\gamma\},
            \qquad a_H=M(32l/H)^\eta .
$$
$d=0$ 时失败均值用一。在原证明的切口中，原有 $p$ 和边削弱在前段用 Ginibre 去掉，入边上的 $p_z$ 留给尾段，故尾段仍为 $F_{0z}$，见[初访时的短壳比较](../passage/profile.md#直接的格点下界还有什么损失)。

由于 $\gamma>\alpha$，把和在 $j=H a_H^{-(2+2\alpha)/\gamma}$ 处分开，得到
$$
 \sum_{j\ge1}j^{-1-\alpha}\min\{1,a_H^{2+2\alpha}(j/H)^\gamma\}
       \lesssim H^{-\alpha}a_H^{(2+2\alpha)\alpha/\gamma}.
$$
因此求和 $d$ 后除去 $C B$ 只需 $H^{-1/2}a_H^\tau$。对 $H$ 用上述概率权求和，因 $1/2+\eta\tau<1$ 且有统一余量，得到 $C M^\tau l^{-1/2}$。再付选面位置的 $1/(l+1)$，即为 (2)。

## 对磁窗的读数

取[行和公式 (1)](shell.md#从任意削弱行和到硬命中)中的 $s=4l\le R$，并记 $D_s=X_s^2/s^3$。则该式允许使用
$$
              \Lambda_s=C_K\big(1+M^\tau\sqrt{D_s}\big).             \tag{4}
$$
事实上把 (2) 平移到 $i$，对那些 $|b-i|\ge32l$ 的远端按 $w_b$ 求和，轴值总和至多 $C_K X_R$。故远端贡献除以 $\sqrt{A_R}$ 后至多 $C_K M^\tau l^{-3/2}\sum_{y\in i+Q_s}F_{iy}$。内端若 $|b-i|\le4l$ 直接用 $X_s\le X_R$。对于 $4l<|b-i|<32l$，改在 (2) 用 $\lfloor l/16\rfloor$，(1) 只改变绝对常数，仍得所需界。有界 $l$ 时从 $i$ 走第一步或用 $F_{ii}=p_i^2$ 即可，因为[原始行的上界](erase.md#收尾)给 $m_i\lesssim_K p_i^2\sqrt{A_R}$。
