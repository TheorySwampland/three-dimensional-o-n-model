# 许多格盒独立变轴后的直连质量有指数大的高矩

**研究推导，待复核。** [一张面的变轴](moving.md)用牛顿极限证条件 Ising 图有一份平均为正而依概率消失的直连质量。本页改在许多格盒分别选轴，无须 W 即有高矩的指数下界。只要求可积二荷纪录及 $Rb_R\to0$。场在磁窗上恒为零，磁窗与变轴区域相隔正比于 $R$ 的距离。

## 模型与结论

令 $N\ge3$ 为固定有限整数。在三维最近邻零场球面模型的[偶周期磁化率端点](../../continuity/endpoint.md)用原单位自旋。按[二荷纪录](../twoplane/regular.md)记
$$
        b_l^2=\left\langle z_0^2\bar z_{l e_1}^2\right\rangle,\quad
        z=s^1+\mathrm i s^2,\qquad
        m=R^3 b_R,\quad D=R b_R .
$$
取二进 $R\to\infty$，假定
$$
              b_l\le C_0(R/l)^\rho b_R\quad(1\le l\le R),\qquad
           1<\rho<3/2,\qquad D\to0,\qquad \xi=3-2\rho .
$$
最后的趋零条件有[二荷的红外单位结论](../summable/charge.md)。取两座相距 $\asymp R$、边长各 $\asymp R$ 的格盒 $I,B_0$，下文选定其相对位置和常数。取 $f$ 为 $B_0$ 的指标乘正常数，使 $\sqrt2 s^1(f)$ 在全格态的方差为一。

对支于 $I$ 的角表 $\varphi_i\in[0,\pi/2]$，给出[变轴后的全部垂轴](moving.md#有限图)。记 $U_\varphi=2K^\circ(f,f)$ 为相应条件 Ising 图中不接场的直连质量。对任意固定 $p>1$，可以在每个 $R$ 取一份确定角表，使
$$
 \boxed{\qquad
    \sup_{i\sim j}|\varphi_i-\varphi_j|
            \le C_p R^{-1}D^{-1/(2-\xi)},\qquad
    \liminf_{\mathrm{体积}\to\infty}\mathbb E U_\varphi^p
                   \ge \exp\!\left(c_p D^{-\xi/(2-\xi)}\right).
        \qquad}                                                     \tag{1}
$$
因 $D\gtrsim R^{1-\rho}$，右边所用角差界趋零。真实条件磁二阶矩却仍有一致高矩。

另可选一组角表，使
$$
        \mathbb E U_\varphi\to1,\qquad
     \liminf_{\mathrm{体积}\to\infty}\mathbb E U_\varphi^p
                             \ge\exp(c_p K^\xi)
                                                                    \tag{2}
$$
对任意固定 $p>1$ 成立，其中 $K\to\infty,\ K^2D\to0$ 可预定，角差至多 $C K/R$。此处平均的一阶结论按先体积再尺度的次序。两式中的场均满足 $\max|h_i|\le C\sup_{j\sim k}|\varphi_j-\varphi_k|$。

## 一访和两个端点振幅表

用普通桥未归一测度 $\Pi_{ff}$，其质量在体积极限中趋一。记 $T$ 为桥的实际时间表，$a$ 为 $1-T$ 的余图重抽自旋后第一轴的实际平方表。取 $I,B_0$ 使
$$
                     \int T_i\,d\Pi_{ff}\ \gtrsim\ b_R
                                          \qquad(i\in I).           \tag{3}
$$
这里及以下只要求固定 $R$ 后在充分大体积成立，常数不随 $R$ 改变。事实上使用[同一侧的两枚磁端 (2)](../discovery/front.md#把两枚磁端留在同一侧)的厚壳 $S$，令 $B_0$ 盖住全部 $i+S$。该处写了三、四分量，但 (2) 的证明只用[四盒三点比较和同一条桥的时间](../twoplane/regular.md#只用带标签交换取得四盒差)，这些在任意固定 $N\ge3$ 成立。具体地，用四盒的 $\overline{|J_{uv}-(K_{xy}/G_{xy})F_{uv}|}$ 上界时，每份三点乘积中至少一枚双荷端在最左。各自保留这一枚的平均，再对平方根作 Cauchy。单桥高矩仍用原四盒的结论，所获厚壳可限于正侧。所用二荷纪录指数可先放宽到 $(3/2,3)$。由普通盒和与[一次时间切口](../traceaxis/active.md#普通链的绝对时间)，就有 (3)。

两份表 $a,\ a+T$ 各自相对原表 $r_i=(s_i^1)^2$ 的密度有一致的各阶矩。确实[分块卷积](../traceaxis/color.md#一份公共的底层测度)给出分别按另一轴及第一轴的磁平方偏置，用条件 Jensen 与磁高矩即可。故对 $C\subset I$ 位于边长 $L\le R$ 的一座盒内、确定的 $|u_i|\le1$，记 $\lambda=1/N$，有
$$
   \int\left|\frac1m\sum_{i\in C}u_i(r'_i-\lambda)\right|^2
               \lesssim (L/R)^{3+\xi},\qquad r'=a,\ a+T .
                                                                    \tag{4}
$$
积分用桥和余图的联合律。原表下也有同式。事实上[张量高矩 (1)](../../large-charge/tensorhardy.md#结论)及二荷纪录给原表下四阶平均范数的平方上界
$$
             C m^{-2}L^3\sum_{d=0}^{C L}(1+d)^2 b_d^2
                     \lesssim m^{-2}L^{6-2\rho}R^{2\rho} b_R^2 .
$$
$d=0$ 用本点矩，超过 $R$ 的固定倍率用单调性即可。厚度为常数倍 $R$ 的 $I$ 可用固定多座 $R$ 盒。有限体积中只需对下文有限多组权同时使用。取两份表之差还得
$$
                           \int \left(\sum_{i\in I}T_i\right)^2
                                    \lesssim m^2 .                  \tag{5}
$$

## 独立选轴和检验事件

取 $1\ll K\ll R$，令 $L=\lfloor c_I R/K\rfloor$，$c_I$ 为合适的固定正数。在 $I$ 中放 $\asymp K^3$ 个不交的边长 $L$ 的小盒。每盒取同心边长约 $L/2$ 的内盒 $B$，整批内盒记为 $\mathcal I$。对每个 $B$ 独立取等概符号 $\sigma_B$。在 $B$ 上，正号取角零，负号取 $\pi/2$。在各自外盒内以最近邻角差至多 $C/L$ 接到盒外的零值。这一选择与自旋独立。

写
$$
       Z_B(r)=m^{-1}\sum_{i\in B}(r_i-\lambda).
$$
在原图上，看到[变轴的资料](moving.md#有限图)后即可确定内盒中的 $r$。正号盒读 $q_i=1-y_i^2-|W_i|^2$，负号盒读 $y_i^2$，两者都是固定第一轴的平方。对常数 $M>1,\ \delta>0$ 取事件
$$
       E_\sigma=\left\{\sum_{B\in\mathcal I} Z_B^2\le M K^{-\xi},
                           \quad \sum_{B\in\mathcal I}\sigma_B Z_B
                                      \ge\delta\right\}.
$$
先固定原表，筛选条件与符号无关。因此由独立符号的指数界，
$$
       \mathbb E_{\sigma}\Pr_{\rm 原}(E_\sigma)
                      \le\exp[-\delta^2 K^\xi/(2M)] .               \tag{6}
$$
可以在全格原律中选定符号，再取充分大的周期体积，使这份表的原图概率至多 $2\exp[-\delta^2 K^\xi/(2M)]$。例如用闭集的上极限即可。

在桥和余图联合律中，按[变轴等式 (1)](moving.md#有限图)看相同事件，暂时不乘逐步余弦。第 $B$ 盒的读数换为
$$
            Z'_B=Z_B(a+\mathbf1_{\sigma_B=1}T).
$$
给定桥时，余图每轴的平方均值为 $(1-T_i)/N$。因此
$$
    \mathbb E[\sigma_B Z'_B\mid\gamma]
          \ge\frac{\min(\lambda,1-\lambda)}m\sum_{i\in B}T_i .
$$
用 (3) 及内盒总体积 $\gtrsim R^3$，知有号和的积分有固定正下界。其二阶矩一致有界，因全部正号盒可合用 (4) 在大盒的界，负号盒同样。故取充分小的固定 $\delta$，有号和超过 $\delta$ 的质量有正下界。再对每个内盒用 (4)，得
$$
                  \int\sum_B (Z'_B)^2\lesssim K^{-\xi}.
$$
取充分大的固定 $M$，两项同时成立的质量至少为固定的 $c>0$。这一步对**每份**符号表成立。

## 保留余弦乘积

以 $n_I$ 表至少一端在 $I$ 的格步总数，含重复经过。由[路径次数界 (3)](../steep/coordinate.md#真时间与条件均时)和 (5)，
$$
                           \int n_I\,d\Pi_{ff}\lesssim m .
$$
这条次数界在有限铁磁图上只用局部度数及实配对，与 W 无关。取充分大的常数 $C$，只保留 $n_I\le C m$，事件仍有固定正质量。每步余弦至少 $e^{-C'/L^2}$，所以
$$
           \mathbb E[U_\varphi\mathbf1_{E_\sigma}]
                                \ge c'\exp(-C''K^2D) .               \tag{7}
$$

对 (6) 选出的符号表作 Hölder，得
$$
           \log\mathbb E U_\varphi^p
                 \ge c_1(p-1)K^\xi-C_1 p K^2D-C_2p .
$$
令 $K$ 为 $a_pD^{-1/(2-\xi)}$ 的整数部分，$a_p$ 足够小，证得 (1)。若 $K^2D\to0$，则平均的余弦损失至多 $C m/L^2=o(1)$，故 (2) 成立。这后一选择还使 $U_\varphi$ 在概率至多 $\exp(-cK^\xi)$ 的一份事件上留下固定的一阶质量。

以上下界可以用固定的磁窗形状。由于变轴只在 $I$ 内，$B_0$ 上的主动实轴是原第一轴。真实条件磁二阶矩的有界性由条件 Jensen 和实轴磁高矩立即得到。因此即使逐点外场趋零，也不能在这些图上用真实二阶矩的固定次平均上界来控制所有不接场的直连质量。
