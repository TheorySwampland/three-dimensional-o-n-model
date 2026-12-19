# 一个横向正弦电流的指数矩足够

沿用[环面和绕数](winding.md)的记号。仍取三维、零场、最近邻 XY。[同号双盖](../embedding/cover.md)已把立方绕数的方差控制提升为固定端曲率上界。下面给出**只用一个小指数、只用立方环面**的充分条件，代价是改测另一个波形。

## 判据

在边长 $n$ 为偶数的周期立方体取零场 Fourier 整数流真空律。第一方向称为时间，$I_1(t,x,y)$ 为从 $(t,x,y)$ 指向 $(t+1,x,y)$ 的净流，令
$$
 b_n(x)=\sin\frac{2\pi(x+1/2)}n,\qquad
 J_n=\frac1n\sum_{t,x,y\in\mathbb Z/n\mathbb Z} I_1(t,x,y)b_n(x)b_n(y).
$$
若存在 $s>0$ 使
$$
 \sup_{n\ge4,\ n\ {\rm even}}\mathbb E e^{s J_n}<\infty,
\tag{1}
$$
则 $\sup_R\mathcal T_R<\infty$。若 $\beta=\beta_\chi$，这给出非高斯重构子列，并排除具有非接触协方差的高斯子列，见[分离窗四阶界](../os/vector/twist.md)。本页未证明 (1)。

## 横向反射

在周期 $n,an,bn$ 的长方体内，$a,b$ 为任意正整数，设 $\mathcal Z_{a,b}(A)$ 是在 Fourier 权中额外乘 $\exp\sum I_1(t,x,y)A(x,y)$ 后的配分函数，省略 $n$。若 $A$ 为常数 $\mu$，增重就是 $e^{n\mu W}$。写 $c_n=n^{-1}\sum_x |b_n(x)|$，有 $c_n\ge1/2$，因为 $|b_n|\ge b_n^2$。令 $h=s/4$。由横向平移与对数配分函数对 $A$ 的凸性，
$$
 \mathcal Z_{a,b}(h/n)\le
 \mathcal Z_{a,b}\left(\frac{h}{nc_n^2}|b_n(x)b_n(y)|\right).
$$
这是将右侧波形在两横向作全部平移再平均。接着有
$$
 \boxed{\displaystyle
 \mathcal Z_{a,b}(h/n)
 \le \mathcal Z_{1,1}\left(\frac{h}{nc_n^2} b_n(x)b_n(y)\right)^{ab}
 \le \big[ Z_n(0)\,\mathbb E e^{s J_n}\big]^{ab}.}
\tag{2}
$$

为证明中间一步，沿 $x$ 方向读传递。层间无偏移卷积算子 $C$ 正定，核为所有横越该割的 XY 边因子之积。以 $V_x$ 表示该层内部的自旋 Gibbs 权乘算子，时间键带有相位 $-iA(x,y)$。取 $C^{1/2}V_x C^{1/2}$ 为一步算子，每步迹类，因 $C$ 在层 Fourier 基内有可和的非负本征值，$V_x$ 有界。对其取伴随恰好把该层 $A$ 反号。$|b_n|$ 的一个长度 $n/2$ 的周期在反序下不变。记这半周期的算子乘积为 $P$，则右侧尚未变号的长方体配分函数为 $\operatorname{Tr}P^{2a}$。故
$$
 0<\operatorname{Tr}P^{2a}\le
 \|P\|_{2a}^{2a}\le(\operatorname{Tr}PP^*)^a ,
$$
第一界是 Schatten Hölder 不等式。$PP^*$ 恰好给横向长度 $n$，并将 $|b_n(x)|$ 换成 $b_n(x)$。再沿 $y$ 重复，已经产生的 $x$ 符号不改变对 $y$ 半周期的反序对称。最后用 $h/c_n^2\le s$ 与 $J_n$ 的对称性。这也解释了为何直接把均匀纯虚偏移的长方体缩小而不交替符号，缺少同一证明。

## 消去零场体压强

(2) 是未归一化的。要用它估计化学势，必须另行支付零场长方体与立方体的压强差。以下用 (1) 本身补足，不另作热迹假设。记
$$
 A_{a,b}=\log\frac{Z_n(0)^{ab}}{\mathcal Z_{a,b}(0)},\qquad
 C_s=\sup_n\log\mathbb E e^{sJ_n}.
$$
则
$$
 \log\mathbb E_{a,b}\exp(h W)\le ab C_s + A_{a,b}.
\tag{3}
$$
从 $A_{1,1}=0$ 出发，(3) 给立方环面绕数的统一小指数矩。故其方差以及实扭角 $\pi/2$ 的代价均有界。按[双盖公式 (2)](winding.md)沿一个横向加倍，得 $A_{2,1}\le C$。在 $(a,b)=(2,1)$ 再用 (3)，得该形状的时间绕数小指数矩。因长方体尚有两条长度 $n$ 的边，这也控制沿另一条短边的绕数。从而再用一次双盖式有 $A_{2,2}\le 2 A_{2,1}+C'$。最后在 $(2,2)$ 用 (3)。于是[热迹判据](winding.md)的三个形状均已覆盖，特别是
$$
 0\le p_n-p_\infty\le C''/n^3.
\tag{4}
$$

## 体化学势

取横向 $an,bn$ 的周期截面，固定化学势 $\mu=h/n$。沿时间方向，传递算子在电荷 $q$ 扇区恰乘 $e^{\mu q}$，仍正定。最大特征值对数除以横截面面积不超过 $\log \mathcal Z_{a,b}(h/n)/(ab n^3)$。减去该截面的无偏移无限时间压强，后者至少 $p_\infty$，由 (2)、(4) 得
$$
 \frac{1}{ab n^2}\sup_{q\in\mathbb Z}\{\mu q-E_q(B)\}
 \le (C_s+C'')/n^3.
$$
删去横向周期边后，左侧只会降低，因[纯虚偏移的单调性](../lee/potential.md)是对增压本身成立的。任意固定自由柱可平铺到越来越大的这种截面里，余边先断开再添加，故 $g_\beta(h/n)\le C/n^3$。由偶性、凸性及相邻偶数的比值有界，得全部小 $\mu$ 上 $g_\beta(\mu)\le C'|\mu|^3$。用[化学势等价定理](../lee/potential.md)即证。

只要取一列相邻尺度比有界的偶数，反射步骤依然适用。上面为 (4) 还需要每个起始边长的二进倍数均在可用尺度中，所以直接取 $n=2^k$ 也足够。
