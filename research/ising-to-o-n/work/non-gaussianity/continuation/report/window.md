# 看过全表后任选磁窗的幂界

**研究推导，待复核。** 采用[随机窗的设定和单位](recover.md)，特别假设 W，且 $1<\rho<3/2$ 的可积二荷纪录存在。以下条件图分量数 $1\le k<N$。给定前 $k$ 色的平方振幅 $a$，其方向就是零场 $O(k)$，边强 $\beta_*\sqrt{a_i a_j}$。也可给定末 $N-k$ 个坐标的全构形及独立随机数。条件二点和亏损仍仅依赖 $a$ 及所选窗口，
$$
 C_a(u,w)=\langle M(u)M(w)\rangle_a,\qquad
 D_a(u)=C_a(u)^2-\langle M(u)^4\rangle_a/3 .
$$
$D_a$ 与二荷读数 $D_R$ 分别使用下标 $a,R$。本页所有 $\limsup$ 都先送周期体积，再沿共同子列送半径。以下估计中，事件或窗口的上确界可在每个有限图上先取。

## 任意远的窗与固定体窗

固定实光滑紧支 $v$，令 $b=2-\rho$。对 $0<\delta<1/2$ 及 $2\le k<N$，
$$
 \boxed{\quad
 \limsup\mathbb E
  \sup_{\substack{U\ge0,\ C_a(U)\le1\\D_a(U)\le\delta}}
              |C_a(U,v_R)|\ \lesssim_v\
      L(\delta):=\delta^{3b/16}\log(2/\delta)^{b/4}.
       \quad}                                                       \tag{1}
$$
若 $k=1$，(1) 及后文子窗结论中改取 $L(\delta)=\delta^{b/8}\log(2/\delta)^{b/4}$。这里对 $U$ 的支撑、单点大小、取舍方式、需要看多少个格点都没有限制。若 $v$ 有正负号，也用原 $v$ 作协方差。只要能和一枚固定体窗保持条件相关，条件角图里就不能有渐成 Wick 的正窗。

## 有限维观察的费用

先给出也可用于[独立翻号](clusters.md)的估计。设 $A$ 属于由 $m$ 个固定实光滑测试的采样张成的空间，系数随机。取确定性基对物理二点 $C_0$ 正交归一，令 $\xi$ 为这些基窗的物理磁读数向量。先在连续测试中删掉线性相关者，$G$ 在剩余基上正定，因为任一非零 Yukawa 核的 Fourier 变换几乎处处严格正。故充分大图可用此基作正交化，$\xi$ 趋于标准 $m$ 维高斯，全部固定矩收敛。若 $L\ge0$ 是换测度密度，$\mathbb E L=1$，在每个固定 $m$ 下 $\mathbb E L^2$ 一致有界，令 $H=\mathbb E L\log L$。则
$$
           \mathbb E L|\xi|^2\ \le\ 4H+2m\log2+o(1).                \tag{2}
$$
确实先截到 $|\xi|^2\wedge n$，以系数 $1/4$ 用 Jensen 作用于新测度下指数除以 $L$。所得右方除 $4H$ 外为 $4\log\mathbb E e^{(|\xi|^2\wedge n)/4}$，上极限至多 $2m\log2$。左边尾项由二次密度界及原测度下八阶矩一致消去。这里 $o(1)$ 表示差的正部趋零，不要求格点高斯平方指数矩。

若 $L$ 保持 $A$ 的分布，逐样本 $|M(A)|\le C_0(A)^{1/2}|\xi|$，故
$$
        |\mathbb E L M(A)|\le
        (\mathbb E C_0(A))^{1/2}(4H+2m\log2+o(1))^{1/2}.            \tag{3}
$$
没有对随机选择的系数套用确定性窗的高斯结论。

## 先固定网格再选择实场

令 $U$ 是满足 (1) 限制的可测选择，$\epsilon$ 为 $C_a(U,v_R)$ 的符号，零处取一。用条件实场
$$
 L=e^{t\epsilon M(U)}/\langle e^{t\epsilon M(U)}\rangle_a,\qquad t>0.
$$
$L$ 保持振幅及选择信息的分布。给定它们，由[非负窗的实场乘积](../../../continuity/cone-source.md#实铁磁图)（单轴时见[单点谱表示](../../../lee/response.md#单点谱表示)）有
$\langle e^{sM(U)}\rangle_a\le e^{s^2 C_a(U)/2}$，故 $\mathbb E L^2\le e^{2t^2}$，$H\le2t^2$。实际点半径吸收到窗内，角图单位的 $\sqrt2$ 保持不变。对 $k\ge2$ 用[任意探针的一阶估计 (1)](../shift/field.md#范围和结论)，取主窗 $U$、探针 $A$、包络 $|A|$，逐表得到
$$
  |t^{-1}\langle L M(A)\rangle_a-\epsilon C_a(U,A)|
                           \le C_k t^2 \delta^{3/4}C_a(|A|)^{1/2}.
$$
用[小格线性组合 (3)](recover.md#在每个小格中只取一个坐标)作 $A$。由条件 Cauchy，
$$
 \mathbb E |C_a(U,v_R)|\le
   (\mathbb E C_a(v_R-A))^{1/2}+t^{-1}|\mathbb E L M(A)|
             + C_k t^2\delta^{3/4}\mathbb E C_a(|A|)^{1/2}.
$$
取 $t=r^{-3/2}$，此时 $m\lesssim t^2$。由 (3) 和[重现估计 (1)](recover.md#有限维随机窗)，右边的上极限为
$$
                O_v\big(r^b+\delta^{3/4} r^{-2-\rho}\log(2/r)\big).
$$
取 $r\asymp\delta^{3/16}\log(2/\delta)^{1/4}$ 即得 (1)。对远离零的 $\delta$ 直接用 Cauchy。有限图上的上确界可用有理非负表逼近，先把 $U$ 略微缩小使两项严格，再近似并从可数表选到给定精度。所有极限均在 $\delta,r,t$ 固定时作，未断言随格距的收敛速率。

## 只留一轴

$k=1$ 时，用[单标签交错](../../traceaxis/tilt.md#与普通源相同的交错)。对非负 $g$，$t^{-1}\langle L M(g)\rangle_a$ 除以 $\epsilon C_a(U,g)$ 的比，在 $1/(1+\lambda_1 t^2/2)$ 与一之间。这里 $\lambda_1$ 为 $U$ 的最大条件零点权重，$\lambda_1\le D_a(U)^{1/2}$。下界是交错乘积望远镜相消，分母为零时两式都为零。对 $A$ 分正负部得
$$
 |t^{-1}\langle L M(A)\rangle_a-\epsilon C_a(U,A)|
       \le t^2\sqrt{\delta}\, C_a(U,|A|)/2
       \le t^2\sqrt{\delta}\, C_a(|A|)^{1/2}/2 .
$$
同一交错乘积的主窗式也给实场上界。将上节的 $\delta^{3/4}$ 换成 $\delta^{1/2}$，取 $r\asymp\delta^{1/8}\log(2/\delta)^{1/4}$ 即得所述修改。

## 同时检验所有子窗

固定非负光滑紧支 $v$。若 $0\le U\le v_R$，则由角二点逐项非负，$C_a(U,v_R)\ge C_a(U)$。将 $U$ 除以自身条件标准差用于 (1)，得任意 $\lambda>0$ 下
$$
 \boxed{\quad
 \limsup\mathbb P\big\{\exists\,0\le U\le v_R,\ C_a(U)\ge\lambda,\
                         D_a(U)\le\delta C_a(U)^2\big\}
          \lesssim_v \lambda^{-1/2} L(\delta).
 \quad}                                                             \tag{4}
$$
也可在 (1) 中用 $U/\max(1,C_a(U)^{1/2})$，令
$B=\sup_{0\le U\le v_R,\ D_a(U)\le\delta} C_a(U)$。于是
$\limsup\mathbb E\min(B,\sqrt B)\lesssim_v L(\delta)$。由 $B\le C_a(v_R)$ 及物理四阶矩，
$\limsup\mathbb E B\lesssim_v L(\delta)^{2/3}$，在 $B>1$ 上对半阶和二阶矩插值即可。于是任一振幅选择 $0\le U\le v_R$ 满足
$$
 \limsup\mathbb E C_a(U)
    \lesssim_v L(\delta)^{2/3}
              +(\delta^{-1}\limsup\mathbb E D_a(U))^{1/2}.          \tag{5}
$$
尤其平均条件亏损趋零就迫使平均条件方差趋零。固定倍数盒中受 $C/(R^3\sqrt{g_R})$ 支配的所有窗只需一枚覆盖窗。这加强了[有限次查询](../budget/query.md#临界子列上的代价)在 W 下的结论。该文的有限图比较仍有不需 W 的用途。

对 $v\not\equiv0$，还有 $\lim_{\lambda\downarrow0}\limsup\mathbb P(C_a(v_R)<\lambda)=0$。给定这些表，$|M(v_R)|\le\sqrt{2\lambda}$ 的条件概率至少一半，而物理极限是非退化高斯。故该固定窗的相对条件亏损也以趋一概率高于任意趋零门槛。这里只控制条件图。物理亏损还要减去条件方差的方差。
