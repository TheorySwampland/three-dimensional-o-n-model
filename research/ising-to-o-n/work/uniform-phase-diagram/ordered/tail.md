# 纵向二点的全尺度尾

沿用[纵向低频公式](scale.md)的三维最近邻单位球面模型有序点，固定有限 $N\ge2$。$T$ 为磁化轴，$z$ 为横向向量，$L_h(x)=\operatorname{Cov}_{\nu_h}(T_0,T_x)$，$K_h(x)$ 为任一横向分量的二点。取小的齐次场 $hT$，$S=h^{-1/2}$，零场取沿 $T$ 的纯态及 $S=\infty$。以下为研究证明，待复核。

一致有
$$
 \boxed{\quad
       |L_h(x)|\le C r^{-2}\exp[-c\log^2(2+r/S)],
                           \qquad r=1+|x|_\infty .
       \quad}                                                       \tag{1}
$$
于是对每个固定 $q\ge0$，$h\downarrow0$ 时
$$
    S^{-1}\sum_x(1+|x|/S)^q
       \left| L_h(x)-\frac{N-1}{2m^2}K_h(x)^2\right|\longrightarrow0 .
                                                                    \tag{2}
$$
特别 $S^{-1}\sum_x L_h(x)\delta_{x/S}$ 连同所有位移矩趋于
$$
     \frac{(N-1)\lambda^2}{32\pi^2}
              \frac{e^{-2\sqrt\lambda |y|}}{|y|^2}\,dy ,
              \qquad \lambda=m/\rho .
$$
这里 $|\,\cdot\,|$ 为欧氏范数。不要求纵向核逐项非负。

## 一　两个远块

先取 $h>0$。由[实场比较](../../continuity/real-wick.md)和[横向位移尾 (3)](../../continuity/warm.md#足够快的位移尾)，有
$$
       |L_h(x)|\le K_h(x)
             \le C r^{-1}\exp[-c\log^2(2+r/S)] .                     \tag{3}
$$
第二步同[返回长度 (5)](../ordering/return.md#二大长度的矩)的轴向论证。对 $r\ge8S$，若 $rK_h(x)=\theta$，则 $\theta$ 有界，按反射差分在 $c_1\theta r$ 邻域内仍有 $rK_h\ge\theta/2$。用位移尾界控制此处质量，给 $\theta^4\le C\exp[-c\log^2(2+r/S)]$。其余距离只用 $C/r$ 即可。

取两个边长至多 $S$ 的格立方体，间距 $b S$，$b\ge 4$，及分别支在其中、模至多一的任意表 $f,g$。记 $U_f=S^{-2}\sum_i f_i(T_i-\nu_h T_i)$。将证
$$
               |\nu_h U_f U_g|\le C\exp[-c\log^2(2+b)] .          \tag{4}
$$
直接用 (3) 得到右边另乘 $S$。为去掉这个损失，只需再得不带此乘子而容许加 $C S^{-\epsilon}$ 的界。确实若 $S$ 不超过原尾因子的负二分之一次幂就用前一界，否则用后一界。

取 $\eta=1/40$，$n$ 为不超过 $S^{1-\eta}$ 的最大二次幂。用[二次逼近 (1)–(2)](window.md)把两侧换成 $S^{-2}[G_n(f)]$ 和 $S^{-2}[G_n(g)]$，其中方括号为中心化，二阶范数均有界，总误差至多 $C S^{-\eta/2}$。$S$ 有界时已由 (3) 得证，下设 $n\le S/8$。

每一侧只含 $O((S/n)^3)$ 个小块上的二次乘积。把每个乘积写成两个变量 $Z(u)=S^{-5/2}\sum_i u_i\cdot z_i$ 的乘积，$|u|\le1$，各支在本小块，系数至多 $C(S/n)^3$。在交矩中，四阶累积量各至多 $C/S$。这是因为对任意四个这样的表，
$$
       S^{-1}\log\nu_h\exp\!\left(h\sum_{i,j}t_j u_{j,i}\cdot z_i\right)
$$
在固定小复多圆盘有一致界。按[解析扰动 (3)](../../continuity/weak-profile.md#一有限区域中的估计)，锥管半径只用表的幅度，实部上界只用支撑点数 $O(S^3)$，无需限制两块间距。用 Cauchy 估计，每枚腿再乘 $S^{-1/2}$ 即得。故累积量合计至多 $C S^{12\eta-1}$。

余下只有两种跨块收缩。每条收缩按 (3) 至多
$$
        C S^{-5} n^6 S^{-1}\exp[-c\log^2(2+b)] .
$$
两条相乘的 $(n/S)^{12}$ 支付全部系数和块数。由此得到容许幂误差的界，证明 (4)。

## 二　去掉平均

先有对所有 $h\ge0$ 小的粗界
$$
              |L_h(x)|\le C r^{-2},\qquad
         |L_h(x+e_j)-L_h(x)|\le C r^{-3}.                           \tag{5}
$$
说明如何避免以 $h r^2$ 有界为前提。记 $A(d)=\sup_{|x|_\infty\ge d}|L_h(x)|$。在[反射差分 (7)](../../continuity/maximal.md#从大盒方差到两块)两边取同一中心化单点 $T$，自反射平方范数便是同一核在轴向或面对角的值。因此距离至少为 $d$ 时该处差分上界可用 $C A(c_0d)/d$。按该文的三个整数基方向也得到任一邻步的界。将两端各自平移到半径 $\delta d$ 的小盒内平均，按[磁窗方差 (1)](window.md)两端平均值的标准差均不超过 $C/(\delta d)$。于是
$$
            A(d)\le C/(\delta d)^2+C\delta A(c_0d)
$$
于充分大的 $d$，$c_0>0$ 固定。取 $C\delta<c_0^2/2$ 后迭代，代回差分界得 (5)。

现在 $r\ge16 S$。若 $r^2|L_h(x)|=\theta>0$，在两端各边长 $\max(1,\lfloor c_2\theta r\rfloor)$ 的小盒间，所有交矩同号且模至少 $\theta/(2r^2)$，其中 $c_2$ 固定充分小。这两盒的交矩总和绝对值至少 $c\theta^7 r^4$。各盒切成至多 $C(r/S)^3$ 个边长至多 $S$ 的块，按 (4) 此和至多
$$
         C (r/S)^6 S^4\exp[-c\log^2(2+r/S)] .
$$
比较即得 (1)。最后用[位置极限 (2)](scale.md)及[横向位置极限](../../continuity/crossover.md)，在 $\epsilon S\le r\le B S$ 得 (2) 的相应部分，其余按 (1)、(3) 去掉内外截断即可。
