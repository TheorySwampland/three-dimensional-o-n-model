# 去掉块磁化负矩中的小幂与逐块方向中的对数

研究推导，待复核。三维最近邻零场单位球面，固定有限 $N\ge2$，逆温在有序集内的任一紧区间。用 $m=m_*(\beta)>0$，边长为二次幂的立方块 $B$ 铺砌周期盒，块宽 $L$，周期边长 $M$ 是 $2L$ 的倍数且 $M\ge L\log(2L)$，$V=M^3$。写 $S_B=\sum_{i\in B}s_i,\ u_B=S_B/L^3$。下式的常数只依赖温区和 $N$。

## 结论

存在 $c>0$，在 $0\le H\le c/L^2$ 有
$$
 \boxed{\qquad
      \frac1V\log\mathbb E_0
        \exp\left(H\sum_B L^3(m-|u_B|)_+\right)\le C L^{-3}.
       \qquad}                                                      \tag{1}
$$
同一平面真实化学势 $\mu$ 和实场 $H X$ 的体增压记为 $\mathcal P$，无场化学势增压为 $g$。对任意 $\mu\in\mathbb R$ 和充分小 $H>0$，
$$
 \boxed{\qquad
                 4g(\mu)\le\mathcal P(2\mu,H)-mH+C H^{3/2}.
       \qquad}                                                      \tag{2}
$$
相比[原负矩](shortage.md)去掉了块宽的小幂，相比[逐块实场 (6)](expense.md#倍增和负矩)去掉了按每一块独立选择方向的对数。这里仍未把同面联合增压的[小偏移展开](power.md#结论)用到 $\mu/\sqrt H$ 固定非零时。

## 每一块的尾费

记
$$
       D_B=(m^2-|u_B|^2)_+/m,\qquad d=(N-1)/2 .
$$
对任意二次幂 $l\le L$，把 $L$ 块等分为 $l$ 块，在其中任选一组不同的 $l$ 块 $\mathcal S$。任取固定 $p<\infty$，$p>0$，$K\ge1$。有
$$
          \Pr_0\{D_B>K/l\text{ 于全部 }B\in\mathcal S\}
                         \le (C_p K^{-p})^{\#\mathcal S}.           \tag{3}
$$
若事件非空，$K\le l$。因此只须证 $l,K$ 充分大时的估计。

先用[全铺棋盘和两步迹比较](shortage.md#全部指定块偏短)，把全铺事件的未归一配分在两个横轴方向的宽度都压到 $2l$，每压一次取 $M/(2l)$ 次幂。**最后一轴保留时间长度 $M$**。在每个时长 $l$ 的段上加强记号。将原来按层 $0,\ldots,l-1$ 的块均值改成按 $0,\ldots,l$、首末层权各半的均值。两者相差至多 $1/l$。故原事件迫使新均值 $u'$ 在该段全部四个横块上满足
$$
                       |u'|^2\le m^2-m K/(2l),
$$
因为 $m$ 一致离零且 $K$ 足够大。只保留这一必要事件，记为 $E$。

以 $T$ 为层内作用各半的无场时间转移。固定两端层 $s,t$，把 $l$ 步核 $T^l(s,t)$ 中的内部积分限于 $E$，得核 $G(s,t)$。该核实对称，逐点满足 $0\le G\le T^l$，并且在整层共同内部转动下不变。周期上所需的配分上界为 $\operatorname{Tr}G^{M/l}$。记 $\Pi$ 为整层同时转动下的不变子空间投影。由于 $G$ 逐点非负，其范数可在非负向量上达到，又可平均该向量以取得不变的非零最大特征向量。故
$$
     \operatorname{Tr}G^{M/l}
              \le\operatorname{Tr}G^2
                          (\operatorname{Tr}\Pi G^2)^{M/(2l)-1}.
                                                                    \tag{4}
$$
这里第一份迹无需限制到不变子空间。它留下的周期压强对数只付一次，这就是开头要求 $M\ge L\log(2L)$ 的原因。

写 $Z=\operatorname{Tr}T^{2l}$，$p_E=\operatorname{Tr}G^2/Z$。在边长 $2l$ 的周期立方体上，两段都满足 $E$ 时，整盒均值是八个带半权块均值的平均，故其平方至多为 $m^2-mK/(2l)$。由[整盒模长矩](../thermal/round.md#结论)和[均值偏差](../thermal/casimir.md#结论)，任取 $p'>0$ 有 $p_E\le C_{p'} K^{-p'}$。

## 不变子空间的迹

要点是
$$
                \frac{\operatorname{Tr}\Pi G^2}{Z}
                              \le C l^{-d} p_E^{1/2}.
                                                                    \tag{5}
$$
用[两层亲和度的球冠估计](../doubling/cap.md#只看层差的上界)，这里只需保留事件截断。令 $u(s)$ 是层均值。$ds,dt$ 为层先验，$dg$ 为内部正交群的 Haar 概率。则左边为
$$
          \int \frac{G(s,t)G(gs,t)}Z\,ds\,dt\,dg .
$$
对 $s$ 的均值方向与 $g u(s)$ 的夹角 $\alpha$ 作条件分解。$\alpha$ 服从常数乘 $\sin^{N-2}\alpha\,d\alpha$，给定 $\alpha$ 时可按该文取 $g$，使 $(s,t,g)\mapsto(gs,t,g^{-1})$ 保持底测度。每个角的内积分由 Cauchy 至多 $p_E$，又至多为换回两个 $T^l$ 的内积分 $I(\alpha)$。按[层间差的尾 (3)](../doubling/aspect.md#结论)取宽度 $2l$、长宽比一，在 $T^l(s,t)^2 ds\,dt/Z$ 下
$$
       \Pr\{|u(s)|<m/2\}\le C e^{-c l},\qquad
       \Pr\{|u(s)-u(t)|>x\}\le C e^{-c l x^2}.
$$
在 $|u(s)|\ge m/2$ 时，$u(s),u(gs)$ 相距至少 $m\sin(\alpha/2)$。因此它们至少有一个离 $u(t)$ 达到此数一半。分别用 Cauchy 和换元得到 $I(\alpha)\le C e^{-c' l\sin^2(\alpha/2)}$。取 $p_E$ 与这个上界的几何平均再对 $\alpha$ 积分，即得 (5)。

由[立方体的周期压强](../thermal/casimir.md#结论)，$Z\le C l^d e^{(2l)^3 p_\infty}$。这个 $l^d$ 已被 (5) 抵消。将 (4) 代回原来的棋盘，有
$$
       \Pr_0\{D_B>K/l\text{ 于全部 }B\in\mathcal S\}
            \le (C_p e^{C(l/M)\log(2l)} K^{-p})^{\#\mathcal S}.
                                                                    \tag{6}
$$
这里用原体积的配分下界 $e^{V p_\infty}$，$\operatorname{Tr}G^2\le Z p_E$，并预先把 $p'$ 取得足够大。在开头的 $M$ 范围内即得 (3)。

## 按尺度付费

取 $l=L, L/2,\ldots,1$，置
$$
                d_l=(L/l)^{1/2}/l,\qquad
                Y_B=(D_B-d_l)_+,\qquad E_B=\{D_B>d_l\}.
$$
逐块用[相邻两级差 (4)](shortage.md#只在偏短的父块支付相邻两级差)。具体地，对 $l\ge2$ 的块 $B$ 定义
$$
          A_B=\sum_{B'\prec B}|B'|\,|u_{B'}-u_B|^2,
$$
其中 $B'\prec B$ 为八个子块。平方差分解给
$$
    |B|Y_B\le\sum_{B'\prec B}|B'|Y_{B'}
                  +\mathbf1_{E_B}(|B|d_{l/2}+A_B/m).
$$
在 $l=1$ 有 $Y_B=0$。令 $Z_l$ 为各 $l$ 块指示项之和，则
$$
             \sum_{B:\, l=L} L^3(m-|u_B|)_+
                         \le V/L+\sum_{l\ge2} Z_l .
$$
各级用 Hölder 指数 $q_l=C_0(L/l)^{1/2}$，$C_0$ 取足使倒数之和至多一。$H\le c/L^2$ 使 $q_l H l^3 d_{l/2}\le C c$，且 $q_l H l^2\le Cc$。故[周期高斯支配下的平方差 (5)](shortage.md#只在偏短的父块支付相邻两级差)给任意一组 $r$ 个 $l$ 块
$$
          \mathbb E_0\exp((2q_l H/m)\sum_{B\in\mathcal S}A_B)
                                 \le e^{Cr}.
$$
按块把 $e^{q_l H Z_l}$ 上估成 $1+\mathbf1_{E_B}e^{q_l H(|B|d_{l/2}+A_B/m)}$ 的乘积并展开。每一组 $r$ 个块用 Cauchy 先分出指示项，再取 (3) 中 $K=(L/l)^{1/2}$，$p=16$，该组至多 $(C(l/L)^4)^r$。所以
$$
            V^{-1}\log\mathbb E_0 e^{q_l H Z_l}
                            \le C l^{-3}(l/L)^4.
$$
逐级和已至多 $C L^{-3}$，Hölder 后亦然。合并 $H/L$ 得 (1)。

## 相邻块的方向

设 $n=V/L^3$ 为块数，取相邻块图上任一棵生成树 $\mathcal T$。在根上均匀取方向 $v_B\in S^{N-1}$，各子点给定父点后独立，条件密度正比于
$$
                  \exp[-b L|v_{B'}-v_B|^2]
$$
相对于归一化球面测度，$b>0$ 为充分小的固定数。此联合律记为 $\eta$，不依赖自旋。设
$$
           F=\log\int \exp\big(H\sum_B v_B\cdot S_B\big)\,d\eta.
$$
选 $w_B=u_B/|u_B|$，零值时任取固定方向。在积分中把每个 $v_B$ 限制在以 $w_B$ 为中心、弦长半径 $L^{-1/2}$ 的球冠。每个球冠质量至少 $c L^{-d}$，而非根上的归一分母至多 $C_b L^{-d}$。因此
$$
      F\ge H\sum_B |S_B|-C_b n-d\log L
                         -3 b L\sum_{B\sim_{\mathcal T} B'}
                                              |w_{B'}-w_B|^2 .
$$
这里用 $v_B\cdot w_B\ge1-1/(2L)$ 和 $H L^2\le c$。每条树边都有
$$
     |w_{B'}-w_B|^2\le
          C\big[ |u_{B'}-u_B|^2+(m-|u_B|)_++(m-|u_{B'}|)_+\big] .
$$
两长度都不低于 $m/2$ 时用归一化的 Lipschitz 界，否则由右边一个缺额直接吸收。

对全部树边上的均值差，同样有
$$
                \log\mathbb E_0 e^{c_1 L\sum |u_{B'}-u_B|^2}
                                \le C n
$$
于充分小的固定 $c_1>0$。确实可按有限种匹配分边，由度数至多六即可。每一组的 $2L\times L\times L$ 的双块不交，$L^3\sum |u_{B'}-u_B|^2$ 是对应归一化差向量正交投影的平方范数乘二，逐双块 Poincaré 常数至多 $C L^2$。因此可照搬前一节的平方差估计，再用有限次 Hölder。把 $b,c$ 固定得充分小，用 Cauchy、此式和 (1) 得
$$
             \frac3V\log\mathbb E_0 e^{-F/3}
                   \le -mH+C L^{-3}+d\,\log L/V .
$$

最后用[任意逐块实场与倍增 (3)–(5)](expense.md#场方向可以逐块另选)。那里的 (4) 先对固定方向表逐表成立，随后可对任意与自旋无关的方向联合律平均。因此相同的 (5) 对本页的 $F$ 仍成立。固定 $L,H,\mu$ 送 $M\to\infty$，得
$$
                 4g(\mu)\le \mathcal P(2\mu,H)-mH+C L^{-3}.
$$
取 $L$ 为不超过 $\sqrt{c/H}$ 的最大二次幂，即得 (2)。每块使用独立球冠时的对数已转移到整棵树的根，只剩体极限中消失的一份。
