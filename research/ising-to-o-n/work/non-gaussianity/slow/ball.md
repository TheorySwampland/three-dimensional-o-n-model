# 远处任意旧势下的半盒测试

**研究推导，待复核。** 在[宽纪录磁链](../tensor/apply.md)对应的连续参考过程中，可以只用一个前方半盒，把[锥势](../growth/cone.md)的 $r^{-\xi}$ 损失去掉。旧势任意强，外端响应允许任意小，所需局部正则性可由普通核的热核表示直接证明。不需对全部内半径假设指数大于一。这里证明的是**参考过程**的相对界，最后一节说明与格点问题的分界。

## 结论

设 $G$ 是三维正 Yukawa 混合，$G(1)=1$，$1/2\le\alpha\le1/\sqrt2$。采用 $-\Delta$ 的谱变量 $\lambda=|\xi|_2^2$，写
$$
   \alpha\widehat G(\xi)=W(\lambda)
             =\int_{[0,\infty)}\frac{\sigma(dp)}{\lambda+p},
       \qquad \psi=1/W,\qquad \Phi(r)=W(r^{-2}).
$$
假定 $\Phi(1)\asymp1$，常数允许依赖这个比较。$\sigma$ 无须总量有限。对非负有界紧支函数 $f,v$ 记
$$
      u=G_v f=G*f-\alpha G*(vu).
$$
即用[零场切口预解核](../saturation/zero.md#宽纪录)，也可用特征指数 $\psi(|\xi|^2)$ 的过程，以 $v$ 为额外杀死率，取 $f$ 的期望总积分再除以 $\alpha$。$\psi(0+)$ 已计为原死亡率。后一个定义给 $0\le u\le G*f$，首个杀死标记分解给上述等式。

令 $D=(-1,1)^3$，$f,v$ 均在 $D$ 内为零。则
$$
    \boxed{\qquad
       u(x)\asymp u(0),\qquad
       |\partial^\nu u(x)|\le C_\nu u(0)
                         \quad (x\in\tfrac12 D).
          \qquad}                                                 \tag{1}
$$
对固定 $A\ge1$，$0<d<1$，在一个坐标系中放新势
$$
       V_d(y)=\frac{c_A}{\Phi(d)}
                  \mathbf1_{\{y\in\frac14 D,\ y_1>A d\}} .
$$
存在只依赖 $A$ 的 $c_A>0$，使
$$
       \boxed{\qquad
        (G_{v+V_d} f)(0)\ \le\ C_A\sqrt{\Phi(d)}\, (G_v f)(0).
           \qquad}                                                \tag{2}
$$
增加新势仍可用此上界。固定比例扩大或缩小各盒只改变常数。$f,v$ 的大小、位置及距离均不进入常数。允许把 $f$ 和旧势一起平移到不同切口，只需各切口周围的留空条件。

## 保持正性的换时核

写 $P_t=e^{t\Delta}$，$w(t)=\int e^{-pt}\sigma(dp)$。从 $\Phi(1)\asymp1$ 得
$$
       \int_0^1 w(t)\,dt\lesssim1,\qquad
       w(t)\lesssim 1+t^{-1},\qquad w(2)\gtrsim1 .
$$
末项用 $4\pi\alpha G(1)=\int e^{-\sqrt p}\sigma(dp)$。因 $(1+p)e^{-\sqrt p}$ 在无穷远趋零，存在固定有界的质量区间承受该积分的至少一半。

取 $W_s(\lambda)=\int_0^\infty e^{-\lambda t}w(s+t)\,dt$，$s>0$。由[逆核的正表示](../spectrum/rank.md#逆核的正质量)
$$
      \psi(\lambda)=\kappa+b\lambda+
                \int_{(0,\infty)}\frac{\lambda}{\lambda+p}\,\nu(dp),
       \qquad \kappa,b\ge0,\qquad
                           \int\frac{\nu(dp)}{1+p}<\infty .
$$
主恒等式是
$$
   \boxed{\quad
    \frac{W_s(\lambda)}{W(\lambda)}
       = b w(s)+\int_{(0,\infty)} r_s(p)
                       \frac{p}{\lambda+p}\,\nu(dp),\qquad
       r_s(p)=\int_0^s w(s-l)e^{-pl}\,dl .
      \quad}                                                       \tag{3}
$$
确实左边关于 $s$ 在 $a>0$ 处的 Laplace 变换为
$$
  \frac{W(\lambda)-W(a)}{(a-\lambda)W(\lambda)}
     =W(a)\frac{\psi(a)-\psi(\lambda)}{a-\lambda}
     =W(a)\left[b+\int\frac{p}{(\lambda+p)(a+p)}\,\nu(dp)\right].
$$
反变换即得。各项在 $s>0$ 连续，所需支配也由下列界给出。
$$
       r_s(p)\lesssim\frac{1+s+s^{-1}}{1+p},\qquad
       r_s(p)\gtrsim(1+p)^{-1}\quad (1\le s\le 2).
$$
在前半积分 $l\le s/2$ 用 $w(s/2)\min(s,1/p)$，后半用 $e^{-ps/2}\int_0^s w$。下界只须用 $w(2)$。

以 $M_s$ 记 (3) 对应的空间算子，$p/(p-\Delta)$ 就是以速率 $p$ 的指数时间混合的热半群。因此 $M_s$ 为正卷积核，总质量至多一，后者令 $\lambda\downarrow0$ 用 $w(s+t)\le w(t)$ 可知。对有界非负 $u$，置 $H=M_1 u$，则
$$
             M_su\lesssim(1+s+s^{-1})H,\qquad
             M_su\gtrsim H\quad(1\le s\le2).
                                                                    \tag{4}
$$

## 空盒内的布朗首出

令 $g=f/\alpha-vu$，它可能有符号，但支撑避开 $D$。有
$$
       u=\int_0^\infty w(t)P_tg\,dt,\qquad
       M_s u=\int_0^\infty w(s+t)P_t g\,dt .
$$
第二式可先作时间卷积，(3) 和正测度 Laplace 唯一性说明两边的热时间混合相同。对 $|g|$ 的势积分有限。取生成元 $\Delta$ 的布朗运动 $B$，$\tau$ 为首次离开 $D$。由强 Markov 性
$$
                 u(x)=\mathbb E_x[(M_\tau u)(B_\tau)]
                                      \quad (x\in D).               \tag{5}
$$
换时以后源项 $g$ 的符号不进入比较，这是 (3) 的作用。

列出 (5) 需要的布朗估计。以 $p_t(x,y)$ 表 $(-1,1)$ 内区间热核，$q_t^\pm(x)=\mp\partial_y p_t(x,\pm1)$。立方体在第一坐标的正负面上离开的时空密度为
$$
     Q_t(x,y)=q_t^\pm(x_1) p_t(x_2,y_2)p_t(x_3,y_3).
$$
其余面轮换坐标。记 $h(y)=(1-|y_2|)(1-|y_3|)$，则对 $x\in\tfrac12 D$，
$$
       Q_t(x,y)\gtrsim h(y)\quad(1\le t\le2),\qquad
       |\partial_x^\nu Q_t(x,y)|
           \lesssim_\nu h(y)e^{-c(t+1/t)} .
$$
例如用级数 $\sum_{n\ge1}e^{-n^2\pi^2t/4}
\sin(n\pi(x+1)/2)\sin(n\pi(y+1)/2)$。$t\ge1$ 时首项支配，因 $\sum_{n\ge2}n^2e^{-(n^2-1)\pi^2/4}<1/2$，端点导数同理。小时间切向因子在 $y=\pm1$ 为零，级数及一次 $y$ 导数只需 $t^{-1}$ 的固定幂。法向因子用区间的镜像热核级数，在端点各项传播距离至少 $1/2$ 且随像的编号线性增长，给出 $e^{-c/t}$，可吸收全部固定次幂。热通量公式也可由该区间核和热方程积分分部直接得到。

由 (4)–(5)，$u(x)$ 与六面 $\int hH$ 之和可比。对 $x$ 的任一固定次导数也由此和控制。于是得到 (1)。

## 泊松观察

令 $Z$ 为未杀死、从零起、特征指数 $\psi_0(|\xi|^2)$ 的过程，$\psi_0=\psi-\kappa$。设 $q=c_A/\Phi(d)$。用速率 $q$ 的独立泊松时钟，$\tau_+$ 为第一次观察到 $Z^1>A d$ 的时刻，暂不管其它坐标。独立再加总速率 $\lambda=1+\kappa$ 的死亡 $\partial$，包括原死亡。则
$$
     \Pr\{\partial<\tau_+\}=\lambda\mathbb E(\partial\wedge\tau_+)
                                \lesssim_A\sqrt{\Phi(d)}.           \tag{6}
$$
当 $\Phi(d)$ 有固定正下界时 (2) 由单调性即可，只须证 $\Phi(d)$ 充分小时的 (6)。

具体地，以速率 $q+\lambda$ 的合并时钟取增量，再按独立标记辨别观察和死亡。第一坐标给对称独立同分布步 $\Delta$，特征函数
$$
             \mathbb E e^{it\Delta}
                     =\frac{q+\lambda}{q+\lambda+\psi_0(t^2)} .
$$
$W(\lambda)\to0$ 于无穷远，故 $\psi_0$ 无界。相应布朗变时在任意正时间不为零，步分布连续。取 $t=(4Ad)^{-1}$，由 $\Phi(4Ad)\le(4A)^2\Phi(d)$ 和 $\kappa\le1/\Phi(1)$，当 $\Phi(d)$ 充分小时，$\psi_0(t^2)\ge[2(4A)^2\Phi(d)]^{-1}$。取 $c_A$ 充分小使 $q+\lambda\le\psi_0(t^2)$。此时 $\mathbb E(1-\cos(t\Delta))\ge1/2$，而 $|\Delta|\le Ad$ 部分至多贡献 $1/32$。所以 $\Pr\{\Delta\le-Ad\}\gtrsim1$。

记 $p_n$ 是前 $n$ 个部分和都非正的概率，$p_0=1$。按从零开始的 $n+1$ 个位置中最大值唯一出现的时刻分割，在它以前反读并用对称性，得 $\sum_{j=0}^n p_jp_{n-j}=1$。故 $\sum p_n z^n=(1-z)^{-1/2}$。把门槛从零换成 $Ad$ 后，概率至多 $C p_{n+1}\le C p_n$，只需前添一枚独立的步并要求它不超过 $-Ad$。死亡以前的观察数取 $n$ 的概率为 $\lambda q^n/(q+\lambda)^{n+1}$，代回得上界 $C\sqrt{\lambda/(q+\lambda)}$。等式部分只用死亡独立，证明 (6)。

## 只在内盒内观察

令 $\sigma$ 为首次离开 $\tfrac14D$，$S=\sigma\wedge\partial\wedge\tau_+$。由 (6) 和停止余弦，
$$
             \mathbb E S+\Pr\{S=\sigma\text{ 或 }S=\partial\}
                              \lesssim_A\sqrt{\Phi(d)} .           \tag{7}
$$
例如每个 $|t|\le1$ 和每一坐标方向 $e$ 用 $\mathbb E(1-\cos(t e\cdot Z_S))\le\psi_0(t^2)\mathbb E S$，积分并相加。在 $|Z_S|_\infty\ge1/4$ 时左边的被积和的积分有严格正常数下界。$\psi_0(t^2)\le\psi(1)$。这些停止公式可先截断时间再取极限。

取非负固定光滑截断 $\chi$，在 $\tfrac14D$ 上为一，支在 $\tfrac12D$ 内，写 $U=\chi u$。由 (1) 和 $\psi_0(|\xi|^2)\lesssim1+|\xi|^2$，
$$
     \|U\|_\infty+\|\psi_0(-\Delta)U\|_\infty\lesssim u(0),\qquad
           |\mathbb E U(Z_S)-u(0)|\lesssim u(0)\mathbb E S .
$$
第一式用固定次数导数后的 Fourier 绝对积分，第二式再用停止公式。新势的首次响铃给出的 $u(0)$ 损失至少是 $\mathbb E[U(Z_S);\,S=\tau_+]$。事实上在这部分，路径在响铃前一直留在 $\tfrac14D$ 内，旧势为零，既未被原过程杀死，也未被辅助时钟杀死。首标记时的后续响应即 $u(Z_S)$，其余首标记也都贡献非负。代入 (7) 得 (2)。

## 换回格点尺度

用[时间预算 (3)](../twoplane/budget.md#包络和磁化率)的任意固定 $p>0$ 纪录，取外段尺度 $s$，段末 $r=ds$，$d$ 固定后先取极限。在 W 下由[宽纪录的磁链](../tensor/apply.md)及[逐质量积分 (2)](../growth/cone.md#在当前尺度读连续时间)得 $\lim X_r/X_s\asymp\Phi(d)$，比较常数与 $d$ 无关。这里 $\Phi(1)$ 的一致界只用 $X_s\asymp s^3g_s$。所以在切口前加势，格点速率取 $V X_s/(m_s X_r)$，$V$ 充分大固定，就能在参考侧使用 (2)。旧势可以支在所有更大尺度。若同一边长 $r$ 的子胞内想共用一个新势，可把前方门槛设在该胞最高处再加 $A r$，将半盒向外扩充固定倍数。在各个切口坐标中都包含上述势，只需预先放大 $A$，并保证离下一层切口有足够间隙。

即使每个旧势物理上有界，连续比较也不要求事先限制其个数。应用[已知的无场时间极限](../saturation/zero.md#宽纪录)直接从格点传递时，仍需固定平滑端窗和有限尺度上的总势，再用正权逼近几何边界。这条传递给的是绝对误差。本文没有把趋于零的格点响应在归一化以后识别成 $G_v f$。
