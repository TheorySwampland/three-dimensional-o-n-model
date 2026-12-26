# 截锥一个谱区间上的迹判据

**研究推导，待复核。** 取[截锥谱序](hardy.md)的磁场极限，另要求全场精确尺度协变。保留[共同谱坐标](order.md)的 $M,M_1,\mathcal K$。把一次的投影值测度写成 $M_1(I)=\mathbf1_I(Z_1)$，以下 $Z_1$ 只在质量空间 $\mathcal K$ 上作用。对 $L>1$ 记
$$
              P_L=\mathbf1_{(1,L]}(Z_1),\qquad D(r)=M([0,r])-M_1([0,r]).
$$
则只要对任意**一枚**固定的 $L>1$ 有
$$
                \operatorname{Tr}_{\mathcal K} P_L M([0,1]) P_L
                               <\infty ,                             \tag{1}
$$
全部磁矩就共形。无需对 $L\downarrow1$ 的速度要求。包含 $1$ 的右邻域很重要，仅假设在 $(1+\epsilon,L]$ 的所有固定正间隔上有有限迹，这里不能得到相同结论。

## 表示两个正量

由[谱序 (2)](hardy.md)，$D(r)$ 是正收缩，且
$$
          0\le D(r)\le\mathbf1_{(r,\infty)}(Z_1).
$$
用[质量导数正收缩](parabola.md#结论) $B$，对 $h(m)$ 为 $m^2$ 的光滑紧支函数，有
$$
           \int_0^\infty \langle h,D(r)h\rangle\,dr
                              =\langle h',Bh'\rangle .                 \tag{2}
$$
确实，对 $p,k$ 上一个关于 $dp\,dk$ 归一的紧支光滑因子 $a$，用向量 $a(p,k)h(m)$ 比较 $Q_1,Q$ 的期望。$P_vY^2$ 在两边相同。$P_vZ$ 的两边一阶矩相减，按尾概率积分就是左边，由[半侧模平移](order.md#半侧模平移)与[截锥式 (1)](parabola.md#结论)得到右边。还得到
$$
           Z_1h=-h''-\frac{\alpha-1}{m}h',\qquad
                       \|Z_1^{1/2}h\|^2=\|h'\|^2 .
$$
这里算子式用一次的[生成元微分 (3)](parabola.md#一次生成元)和 $Q_1=P_v(Y^2+Z_1)$ 在上述乘积上作用。

这些 $h$ 在 $Z_1$ 的图范数下稠密。为证此点，设 $v$ 正交于 $(1+Z_1)h$ 的全体，取 $G(s)=\langle v,e^{-s m^2}\rangle$。高斯可以先作远处光滑截断，故
$$
                         (1+2\alpha s)G(s)+4s^2G'(s)=0 .
$$
非零解为常数乘 $s^{-\alpha/2}\exp(1/(4s))$，与 $s\downarrow0$ 时 $G(s)=O(s^{-\alpha/4})$ 矛盾。因此 $G=0$，两次换元或直接对 $m^2$ 用 Laplace 唯一性得 $v=0$。故在形式范数下也稠密。$Z_1$ 无零特征向量，因为在该测试族上导数平方就是能量，零能函数弱导数为零，而常数不在 $\mathcal K$ 中。导数像在 $\mathcal K$ 中稠密，任意支在开半轴中的光滑紧支函数可从无穷远向回积分。于是有酉 $U$ 使 $U Z_1^{1/2}h=h'$。

## 伸缩平均

记 $S_t h(m)=e^{\alpha t/2}h(e^t m)$。由尺度协变及 $Q=P_v(Y^2+Z)$，
$$
       D(e^{2t})=S_tD(1)S_t^*,\qquad
                         Z_1^{1/2}S_t=e^t S_t Z_1^{1/2}.              \tag{3}
$$
具体地，长度乘 $e^t$ 时截锥参数 $d$ 同样改变，因而 $Q$ 在该作用下的期望乘 $e^t$，而 $P_v$ 乘 $e^{-t}$，横向位置 $Y$ 乘 $e^t$。在一次坐标中去掉 $p,k$ 的伸缩便得 (3)。由导数的变换律知 $U$ 与 $S_t$ 对易。两者均是质量对数坐标的一重 Fourier 乘子，故 $U^*BU=B$。

置
$$
               G=Z_1^{-1/2}D(1)Z_1^{-1/2},
$$
逆平方根可先限制在 $Z_1>1$，所以 $G$ 为有界正算子。将 (2) 中 $r=e^{2t}$，用 (3) 把 $Z_1^{1/2}$ 提到向量上，得到正形式等式
$$
                         B=2\int_{\mathbb R}S_t G S_t^*\,dt .           \tag{4}
$$
这首先是在 $Z_1^{1/2}h$ 的稠密族上。每个紧时间截断都以 $B$ 为上盖，故可在全空间上取单调极限，再由稠密性得到等式。

## 迹与单个区间

在质量对数坐标中，以 $\chi_I$ 记截在固定正长度有界区间 $I$ 的投影。对 (4) 作两侧压缩并取迹，由正性及 $\int S_t^*\chi_I S_t\,dt=|I|\,1$ 得
$$
          \frac{|I|}{2\pi}\int_{\mathbb R} b(\tau)\,d\tau
                =\operatorname{Tr}(\chi_I B\chi_I)
                =2|I|\operatorname{Tr}G .                            \tag{5}
$$
第一等号见[倍频段的迹公式](mellin.md#读出任意倍频段)，两端均允许无穷。

取 $E_n=\mathbf1_{(L^n,L^{n+1}]}(Z_1)$，$n\ge0$。因 $D(1)$ 支在 $Z_1>1$，
$$
 \begin{aligned}
  \operatorname{Tr}G
   &\le\sum_{n\ge0} L^{-n}\operatorname{Tr} E_n M([0,1])E_n\\
   &\le\sum_{n\ge0} L^{-n}\operatorname{Tr} E_n M([0,L^n])E_n
     =\frac{L}{L-1}\operatorname{Tr} P_L M([0,1])P_L .
 \end{aligned}
$$
最后用伸缩协变将每段送回首段。反过来 $\operatorname{Tr} P_L M([0,1])P_L\le L\operatorname{Tr} G$。由 (5) 和[高频必要下界 (1)](mellin.md#结论)，若非共形则任意一个首段的迹都无穷。这里尚缺 (1) 的模型估计，直接把该迹用整体 Hilbert 空间的热压强代替是不够的。
