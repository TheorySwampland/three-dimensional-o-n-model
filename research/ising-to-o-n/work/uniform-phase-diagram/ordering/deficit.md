# 三分量若有剩余刚度则小场磁化慢于任何统一幂界

三维最近邻单位球面铁磁，$N=3$，固定 $\beta>0$，零场最大磁化 $m=0$。用 $M(h)=\nu_h X_0$ 表示沿 $X$ 的齐次正场磁化，$\rho(h)$ 为含 $X$ 的平面在零频的刚度，$\rho(0+)=\rho_*$，见[平板比较 (1)](slab.md)。以下为研究证明，待复核。

**结论。** 若 $\rho_*>0$，则所有充分小的 $h>0$ 都满足
$$
  \boxed{\quad
         \rho\!\left(M(h)^{1/24}\right)-\rho(h)
              \ge \frac{c}{\log\log(1/M(h))} .
        \quad}                                                       \tag{1}
$$
因此，**任一正幂的统一小场上界 $M(h)\le C h^\alpha$ 都推出 $\rho_*=0$**。实际上还允许很弱的变指数。令 $s=\log\log(1/h)$，例如只要对某个固定 $D>0$、一切充分小的 $h$ 有
$$
      M(h)\le
       \exp\left[-\log(1/h)\exp(-D\log s\log\log s)\right],           \tag{2}
$$
就有零刚度。下面还给出不要求全尺度的版本。[撤场的对数连续模](modulus.md)还没有达到这里所需的量级。

与[零场增压的双对数偏差](stiffness-gap.md)相比，(1) 两端都是正场的真实刚度，因此可以在不重叠的场区间上累加。要点是把小正场的相位曲率拆成闭环项与开链项，后者在由 $M(h)$ 决定的尺度上仍可略去。

## 一　开链的二次项

在加 $hX$ 场的有限周期图上，给定实边表 $a$，$|a|\le1$，支撑大小 $V$。写 $w$ 为沿一条闭环或一条开链读出的有向和，可任取方向。把[单色圈的偏移](spectator.md)改为
$$
 H_{\delta,h}(t)=\log\mathbb E_h
     \prod_{\ell\ {\rm closed}}\!\left[z\cosh(tw_\ell)+bW_\delta(t w_\ell)\right]
                        \prod_{P\ {\rm open}}\cosh(tw_P),
       \qquad z=2/3,\quad b=1/3 .                                    \tag{3}
$$
其中 $\mathbb E_h$ 用[正场配对图](../ordered/anchor.md#一开链上的边副本)，$W_\delta(x)=\exp(\min(\delta x^2,1/(16\delta)))$，$\delta=0$ 时取一。令 $S=\sum_{\rm closed} w_\ell^2,\ S_o=\sum_{\rm open}w_P^2$。则
$$
 \begin{aligned}
   H_{0,h}''(0)&=z\mathbb E_h S+\mathbb E_h S_o
                  = (a,\mathcal K_h^\parallel a),\\
               &\hspace{6mm}z\mathbb E_h S=(a,\mathcal K_h^\perp a),\\
   0\le\mathbb E_h S_o&\le C V^2 M_\Lambda(h)^2 .                     \tag{4}
 \end{aligned}
$$
$\parallel,\perp$ 分别在 $XY,YZ$ 平面用零角相位曲率，$M_\Lambda$ 为有限图磁化。前两式用逐边转动的矩阵收缩。闭环读归一迹，场腿间开链读 $XX$ 元，故第一平面的纯虚偏移配分比恰为 $\exp H_{0,h}$，第二平面只保留闭环。

为证末式，令边 $e=ij$ 上的副本数为 $N_e$，其中属于开链的计为 $O_e$。删去一枚有标记的副本给
$$
       \mathbb E_h O_e=J_e\langle X_iX_j-Y_iY_j\rangle
                     \le J_e\langle X_i\rangle\langle X_j\rangle ,
$$
用[纵横协方差界 (1)](../../continuity/real-wick.md#被标记的一条路)。将 $J_e$ 单独乘 $\mathrm e$，配分比和两端磁化放大倍数都有一致上界。对磁化，给定 $X$ 的垂直投影，符号二点（另一端取鬼点）为两份奇偶边和之比。分子每项至多乘 $\mathrm e$，因 $\tanh(\mathrm e x)\le\mathrm e\tanh x$，分母不减。投影律的密度比因只改一条边也有一致上界。于是
$$
       \mathbb E_h O_e^2
         \le\mathbb E_h[O_e e^{N_e}]\le C M_\Lambda(h)^2 .
$$
用 $S_o\le(\sum_{e\in\operatorname{supp}a} O_e)^2$ 即得 (4)。

## 二　保留小正场作倍增

仍取 $0<t\le1$，$\delta=c_0/\log(2+\log V)$，$V\ge2$，$c_0$ 充分小。则
$$
   \frac{2H_{\delta,h}(t)}{V t^2}
       \ge\frac{(a,\mathcal K_h^\parallel a)}V
          +\delta\frac{(a,\mathcal K_h^\perp a)}V
          -C(\log V)^{-2}.                                          \tag{5}
$$
按[有限尺度增益 (4)–(7)](spectator.md#三有限尺度的增益)证明。给定 $XY$ 半径及第三色诸圈后，圆周图多出沿 $X$ 的场腿，仍可接至一个角零点，故条件倍增成立。比较截断因子时，开链的 $\cosh x$ 归于圆周图，降低自变量只减小它。底端参数处，$\log\cosh x\ge x^2/2-Cx^4$，开链的平方项无额外增益。相应的四次和期望仍至多 $C V^2$。事实上给定无色图，把开链全部定向，闭环按概率 $z$ 启用后定向，各自独立公平。所得流 $I$ 的矩母函数是 $\exp H_{0,h}$，由逐边取模 $H_{0,h}(s)\le CVs^2$ 于 $|s|\le1$。条件二阶矩是 $zS+S_o$，故
$$
     \mathbb E_h(S+S_o)^2\le z^{-2}\mathbb E I^4\le C V^2.
$$
在 (5) 用了 $2b/z=1$。

取[有限长方柱](stiffness-gap.md#一只在有限长方柱偏移)的表，横向方片边长 $l$，时间长 $T$，$V=l^2T$，只在柱内时间边取一。先送外时间周期至无穷，再送外横向边长至无穷。对 $0<h\le1$，
$$
 \begin{aligned}
    \limsup V^{-1}H_{\delta,h}(t)&\le g(t)+C(1/l+1/T+h),\\
    \lim V^{-1}(a,\mathcal K_h^\parallel a)&\ge\rho(h)-C l^2/T .     \tag{6}
 \end{aligned}
$$
第一行仍将每枚非零闭环多出的有界倍数付给一条跨界边。开链不需额外倍数。切开横截面后只在内部横片将参数 $h$ 改成零，原转移及纯虚偏移转移的两端都是正乘子及其逆，改动各步的对数范数至多 $h l^2$。故[原上界 (3)](stiffness-gap.md)只多出 $O(h)$。第二行沿用该文 (4)。固定正场取体极限，时间零频、横向任意频率上的时间曲率不小于全零频值 $\rho(h)$，用[正场反射及角流的可和性](../../continuity/warm.md#正场的二阶矩上界)。时间截断误差仍可用[实角流的三次衰减 (5)](../../continuity/crossover.md#一谱的局部紧性)，该步只用正场纯性、反射及一致的角流协方差算子界，常数与 $h$ 无关，无须零场有序。

## 三　两个场强间的下降

写 $M=M(h)$，选
$$
            t=M^{1/12},\qquad l=\lceil t^{-4}\rceil,\qquad T=l^3.
$$
由 $m=0$ 知 $t\to0$。由于 $M\ge c h$，有 $h/t^2\le C t^{10}$，且 $V M^2\le C t^4$。因此 (4)–(6) 给出
$$
        \frac{2g(t)}{t^2}
           \ge(1+\delta)\rho(h)-C\left(t^2+(\log(1/t))^{-2}\right).
$$
若 $\rho_*>0$，由 $\rho(h)\ge\rho_*$，右端超过 $\rho(h)$ 至少 $c/\log\log(1/M)$。另一方面[正场上界 (1)](slab.md)以 $\sqrt t$ 作为场强，给出左端不超过 $\rho(\sqrt t)+C t^{1/3}$。这就证明了 (1)。

## 四　稀疏尺度也可检验

取 $h_s=\exp(-e^s)$，写
$$
    A(s)=\rho(h_s),\qquad
    d(s)=s-\log\log(1/M(h_s))+\log 24 .
$$
充分大的 $s$ 有 $d(s)>1$，因为 $M(h_s)\ge c h_s$。若 $\rho_*>0$，则有
$$
 \boxed{\qquad
  \sum_{j\ge j_0} 2^{-j}\sup_{b\ge1}
       \frac{|\{s\in[2^j,2^{j+1}]:d(s)\le b\}|}{b}<\infty .
       \qquad}                                                      \tag{7}
$$
竖线取 Lebesgue 长度。事实上 $A$ 非增，(1) 给出
$$
           A(s-d(s))-A(s)\ge c/s .
$$
在 $s\in[2^j,2^{j+1}],\,d(s)\le b$ 上，左侧至多 $A(s-b)-A(s)$。若 $b\le 2^{j-1}$，则该差在整段上的积分至多
$b[A(2^{j-1})-A(2^{j+1})]$。故 (7) 的相应项由右侧方括号乘常数上控。更大的 $b$ 直接给 $O(2^{-j})$。单调有界即得可和性。

若 (2) 成立，则 $d(s)\le D\log s\log\log s+\log24$，在 (7) 可取 $b=C j\log j$ 覆盖整段，与级数发散矛盾。对任一固定正幂上界，$d(s)$ 甚至有固定上界。这里仍允许磁化在很大一部分场尺度上衰减极慢，还不能单由 (7) 和已知连续模排除正剩余刚度。
