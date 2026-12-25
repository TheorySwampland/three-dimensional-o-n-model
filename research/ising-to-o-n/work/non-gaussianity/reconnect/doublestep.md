# 相邻两张切面之间可以同时使用全部读数

**研究推导，待复核。** 用[单台阶](stair.md#结论)及[两层加性投影](../stair/residual.md#切向平移不反号)的模型。下文按第二坐标切层，第一坐标作长平移。每一项可以使用两张切面以及中间的全部自旋。相邻两项允许共享整张切面的读数。

## 结论

写 $U,V,Z$ 为 $x,y,z$ 三方向的单位平移，$n\ge2,\ |m|\le B n$。取任一正整数 $L$，给定有限多个 $F_j$，每份只读
$$
          0\le y\le L,\qquad |x-sLj|\le d,
                          \qquad z\in\mathbb Z .
$$
不限制其所用的位置数或函数形式。令
$$
             R=V^L,\qquad f=\sum_j R^j F_j,\qquad
             E=\{|1+U^n Z^m|<\delta\},\quad 0<\delta<1/4 .
$$
以 $P_E$ 表相应的联合谱投影。若有正整数 $M$ 使
$$
           2d+|s|L(M+3)\le n,\qquad L M\ge c_0 n\quad(c_0>0),
$$
则有
$$
           \boxed{\qquad
               \|P_E f\|_2^2\le C_{B,c_0}\delta\,\|f\|_2^2 .
                      \qquad}                                       \tag{1}
$$
结论自动延至闭线性张成。特别对 $|s|\le1/16$ 的[斜面 $\Sigma$](oblique.md#结论)，可把 $[jL,(j+1)L]$ 中所有斜面位置作为一项，$d=1+|s|L$，$1\le L\le n$，$M=\lceil n/L\rceil$，$n$ 充分大时即满足条件。$L=1$ 时允许相邻两根格柱联合读取。这里还不允许任意几个这样的区间上的联合函数。

## 两端与余项

减去各份常数。$Y_j$ 表 $y=jL$ 的整层，$\mathcal K=L^2_0(Y_0)$，$T$ 为前进 $L$ 格的非负自伴转移，$D=(I-T^2)^{1/2}$。在 $\mathcal K$ 上 $D$ 无核，由混合性可见。$T$ 与 $U,Z$ 对易。把 $F_j$ 分成
$$
                   F_j=K_j+u_j+R v_j ,
$$
其中 $K_j$ 是向 $\mathcal K+R\mathcal K$ 的闭包投影后的余项。后两项之和按闭包解释。对 $u,v\in\mathcal K$ 有
$$
       \|u+R v\|^2=\|D u\|^2+\|v+T u\|^2
                 =\|D v\|^2+\|u+T v\|^2 .
$$
故以下用到的 $D u_j,D v_j$ 都有唯一的二阶意义，不另要求 $u_j,v_j$ 各自在原范数下收敛。

写 $K_{j,\sigma}$ 为 $K_j$ 在 $\Theta:y\mapsto L-y$ 下的奇偶分量，$\sigma=\pm1$。$K_j$ 与各端层上的函数正交，故按[整层 Markov 性](../../ising-ii/plane.md#整层-markov-性)，$R^j K_j$ 彼此正交，亦与每份单层项正交。所有这些正交性与 $P_E$ 对易。另有
$$
                       \|P_E K_j\|^2\le C_B\delta\|K_j\|^2 .         \tag{2}
$$
为明确所用的[两层余项 (2)](../stair/residual.md#用整条第一轴取出余项)，将该处第一轴换为此处 $y$，一步平移换成 $R$。给 $P=I$ 或 $P_E$，则
$$
        \|P K_{j,\sigma}\|^2
          =\lim_{a\to\infty}
                \left\|P a^{-1/2}
                     \sum_{t=0}^{a-1}(-\sigma R)^t F_{j,\sigma}
                \right\|^2.
$$
余项部分由相隔一段或更多段的正交性直接取等。加性部分是 $h+\sigma R h$ 的极限，归一求和后对固定 $h$ 由望远镜趋零，在这份闭包上又是收缩，因为 $1-u^a\le a(1-u)$ 于 $-1\le u\le1$。求和保持 $x$ 带支撑。用[任意带上的频带估计](../stair/residual.md#任意第二轴带上的频带估计)即得 (2)。下文还要用这一估计于先作 $R$ 的任意谱投影的向量，因其仍支在同一个 $x$ 带。

令
$$
     B_j=D(u_j+v_{j-1}),\qquad B(p)=\sum_j e^{\mathrm i jp}B_j,
       \qquad \mathcal N(P)=
            \int\|(I-e^{\mathrm i p}T)^{-1}P B(p)\|^2\,dp ,
$$
积分为圆上的归一化 Haar 积分，$P=I$ 或 $P_E$。则
$$
               \|P f\|^2=\sum_j\|P K_j\|^2+\mathcal N(P).            \tag{3}
$$
确实两层间隔 $a$ 段的内积由 $T^{|a|}$ 计算，其关于段数的 Fourier 密度为 $(1-\lambda^2)/|1-\lambda e^{\mathrm i p}|^2$，$\lambda$ 是 $T$ 谱值。这先给出真实加性组合的 (3)，再按等距性传到闭包。几乎每个 $p$ 的逆算子有界，所以积分中的向量也由前述唯一的 $D u_j,D v_j$ 读出。

## 一次折回，两种频率

设 $\vartheta:y\mapsto 2L-y$。把前一份反射到当前段，定义
$$
     A_j=F_j+\Theta F_{j-1},\qquad G_j=(I-\vartheta)A_j .
$$
这些是实际的局部读数。记 $C_j=K_j+\Theta K_{j-1}$。对加性部分，$A_j$ 在 $Y_0$ 上的端为 $u_j+v_{j-1}$，在 $Y_1$ 上的另一端被 $I-\vartheta$ 消去。于是
$$
       G_j=(I-R^2)(u_j+v_{j-1})+C_j-R\Theta C_j .                   \tag{4}
$$
首项即使只给 $B_j$ 也有二阶意义，因为 $\|(I-R^2)h\|^2=2\|D h\|^2$。

任意有限标量表 $c_j$ 记 $G_c=\sum c_jG_j$，$B_c,C_{c,\sigma}$ 类推。对 $R$ 的实际频率用 $u$ 表示，区分于 (3) 的组指标频率 $p$。由 (4) 和正交性，$P G_c$ 关于 $R$ 的谱密度为
$$
 \boxed{\quad
  4\sin^2 u\,\|(I-e^{\mathrm i u}T)^{-1}P B_c\|^2
    +\sum_{\sigma=\pm1}|1-\sigma e^{\mathrm i u}|^2
                                              \|P C_{c,\sigma}\|^2 .
           \quad}                                                    \tag{5}
$$
如果 $c$ 的支撑在连续 $M$ 个整数中，则 $G_c$ 的 $x$ 支撑宽度至多 $2d+|s|L(M+3)\le n$。先对 $R$ 取任意谱集的投影，再用任意带上的频带估计，可知 (5) 的 $P_E$ 版至多为 $I$ 版的 $C_B\delta$ 倍。对 $0<u\le\pi/2$，密度连续，故这一不等式逐点成立。除以 $4\sin^2 u$ 后，舍去左侧的余项，即有
$$
 \|(I-e^{\mathrm i u}T)^{-1}P_E B_c\|^2
    \le C_B\delta\left[
        \|(I-e^{\mathrm i u}T)^{-1}B_c\|^2
                +\|C_{c,+}\|^2+u^{-2}\|C_{c,-}\|^2\right].         \tag{6}
$$

## 平滑分段和低频

取实 $\chi$ 支在 $1,\ldots,M$ 上，
$$
           \sum_j\chi_j^2=1,\qquad
                 \sum_j|\chi_{j+1}-\chi_j|^2\le C/M^2 ,
$$
可用第一正弦向量。给定 $p\in[-\pi,\pi]$ 及整数 $b$，取
$$
          c_j=\chi_{j-b}e^{\mathrm i jp},\qquad
          u=\min(\pi/2,|p|+M^{-1}).
$$
将 (6) 对 $b$ 求和、对 $p$ 积分。右侧的两份余项合计至多 $C\sum_j\|K_j\|^2$ 再乘 $C_B\delta$。对正号项直接用 Parseval。对负号项须先写
$$
 C_{c,-}=\sum_j e^{\mathrm i jp}
                (\chi_{j-b}-e^{\mathrm i p}\chi_{j+1-b})K_{j,-}.
$$
其中 $1-e^{\mathrm i p}$ 由 $u$ 吸收，$\chi$ 的差则付 $M^2$ 再用差分平方和。这一步用到两份折回余项具有相反的符号。

其余在左、右各一份的积分都是
$$
    \iint|\widehat\chi(q)|^2
            \|(I-e^{\mathrm i u(p)}T)^{-1}P B(p+q)\|^2\,dp\,dq ,
                                                                    \tag{7}
$$
由 $b$ 的 Parseval 即得。对 $0\le\lambda\le1$，
$$
    \frac{|1-\lambda e^{\mathrm i(p+q)}|}
         {|1-\lambda e^{\mathrm i u(p)}|}
                          \le C(1+M|q|) .
$$
确实分母可比 $1-\lambda+|p|+M^{-1}$，分子至多 $1-\lambda+|p|+|q|$。因此 (7) 的 $P=I$ 版至多 $C\mathcal N(I)$，因为 $\int|\widehat\chi(q)|^2(1+M|q|)^2\,dq\le C$。

在 $P_E$ 上，若两个切向频率记为 $\xi,t$，则 $|\xi|\vee|t|\gtrsim_B n^{-1}$。由[联合谱锥](../../ward/flux/cone.md#联合谱的下界)，$T$ 的谱值 $\lambda\le e^{-c_B L/n}$，所以 $1-\lambda\gtrsim_{B,c_0}1/M$。现在上式的倒数也至多 $C_{B,c_0}(1+M|q|)$，这里用 $|p|\le |p+q|_{\mathbb T}+|q|$。再用 Cauchy，
$$
              \int|\widehat\chi(q)|^2(1+M|q|)^{-2}\,dq\gtrsim1.
$$
故 (7) 的 $P_E$ 版至少为 $c_{B,c_0}\mathcal N(P_E)$。代回 (6)，由 (3)、(2) 得 (1)，最后恢复常数及取闭包。
