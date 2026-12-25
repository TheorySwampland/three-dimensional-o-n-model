# 有限支撑读数的矩阵谱及其相对微分

**研究推导，待复核。** 在三维平移混合、立方对称、坐标及面对角反射正的格点态中，采用各轴的[联合谱锥](../../ward/flux/cone.md#联合谱的下界)和[近反射控制远预测](../../continuity/prediction.md#结论)。特别适用于[偶周期磁化率端点](../../continuity/endpoint.md)的三维最近邻球面态。这里不需要高斯极限。

## 结论

令 $l\ge2$ 为整数，$F$ 为支在 $Q_{l-1}$ 的任一复值中心化二阶读数。频率环面用归一化 Haar 测度 $d\xi$，$r=|\xi|_\infty$ 为到零的环面距离。写
$$
           \langle F,\tau_x F\rangle=\int e^{\mathrm i x\cdot\xi}
                                                      W_F(\xi)\,d\xi .
$$
这个非负密度存在，在原点以外光滑，且
$$
 \boxed{\begin{aligned}
       0\le W_F(\xi)&\le C l^3 r^{-2}\|F\|_2^2,\\
       |\partial_j^k W_F(\xi)|
          &\le C_k r^{-k}\big(W_F(\xi)+l^{3+k}\|F\|_2^2\big),
                  \qquad k\ge1 .
 \end{aligned}}                                                      \tag{1}
$$
常数与 $l,F$ 无关。对一张任意有限的局部读数表取所有复线性组合，(1) 就是同时控制矩阵谱的二次型不等式，末项只付该组合的方差。支撑不要求连通。以下先取 $\|F\|_2=1$。

## 正则密度

记 $C(x)=\langle F,\tau_x F\rangle$。$|x|_\infty=D\ge16l$ 时，对每个固定阶 $k\ge0$，有
$$
                      |\nabla^k C(x)|\le C_k l D^{-1-k}.            \tag{2}
$$
这里 $\nabla^k$ 是任意逐次格差。对 $D$ 大于 $16(l+k)$，取最大坐标为时间，留中间定比空带，两个端点按[远反射界 (1)](../../continuity/prediction.md#结论)在距离 $\lfloor D/4\rfloor$ 各付 $C\sqrt{l/D}$。每枚差按[空带微分](../../continuity/prediction.md#跨空带的微分)付 $C_k/D$，这是因为正反时间步与切向步的乘子都由 $C E e^E$ 控制，能量为 $E$，留足正时间即可。其余有限比例的 $D$ 可放大常数，先给实部、虚部分别估计也一样。

对 $C$ 用光滑二进分割，内球半径取 $64l$，其余环带半径 $D\ge32l$。内球和的 $k$ 阶频率导数为 $O_k(l^{3+k})$；环带由 (2) 及沿最大频率坐标的分部求和，为
$$
                  O_{k,m}\big(l D^{2+k}(1+D r)^{-m}\big).
$$
环带的零阶绝对积分可和，每个原点外紧区上的各阶导数一致可和。故 Fourier 级数给出上述光滑密度，特别有
$$
               |\partial_j^k W_F|\le C_k(l^{3+k}+l r^{-2-k}) .       \tag{3}
$$
这已经给出 (1) 首式及 $r\gtrsim l^{-1}$ 的第二式。小频率需将右侧的 $l r^{-2}$ 收回成实际谱值加有界余项。

## 奇偶两份长距离谱

取第一轴为时间，$\xi=(u,p)$。写 $F=F_++F_-$ 为关于时间零面反射 $\vartheta$ 的偶部与奇部。用 $\psi_\pm$ 表 $\tau_{l e_1}F_\pm$ 在反射空间中的向量。设 $\nu_\pm(d\lambda,dp)$ 为其非负联合谱，$\lambda=e^{-E}\in[0,1]$，$\nu_{+-}$ 为从 $\psi_+$ 到 $\psi_-$ 的交叉谱。联合谱组成半正定二阶矩阵测度，$\nu_\pm$ 的总质量至多一。令 $m=2l$。时间 $j\ge m$ 的普通协方差在横频率上等于
$$
        \int \lambda^{j-m}
              (d\nu_+-d\nu_-+2\mathrm i\,\operatorname{Im}d\nu_{+-}).
                                                                    \tag{4}
$$
这来自反射空间的左端向量 $\psi_+-\psi_-$ 和右端向量 $\psi_++\psi_-$。负时间由共轭给出。时间反射下的奇部给负号，这在下面至关重要。

两份 $\nu_\pm$ 满足
$$
              \int(1-\lambda^m)\,\nu_\pm(d\lambda,dp)
                                         \le C l^2\,dp .            \tag{5}
$$
事实上这是[空带边缘测度](../../continuity/prediction.md#空带边缘的一个正测度)。其横向 Fourier 系数在 $|y|_\infty\le16l$ 内有界，外面由该页 (4) 和远反射界至多 $C l^3/|y|_\infty^3$，求和得 (5)。复读数的时间偶性仍成立，或在 (4) 前分解成两份实读数后用矩阵 Cauchy。混合性排除 $\lambda=1$ 的质量。因此这些测度在横频率上可按 $dp$ 分解，下文固定几乎每个 $p\ne0$，省掉 $dp$。

把 $\lambda< e^{-1/l}$ 的部分记为低转移段。由 (5) 它的总质量为 $O(l^2)$，按 (4) 求 $|j|\ge m$ 的级数，所得函数 $L(u,p)$ 有
$$
                    |\partial_u^k L|\le C_k l^{3+k}.               \tag{6}
$$
交叉谱用 Cauchy。同样的界适用于只取偶部或只取奇部。其余的高转移段为 $J=[e^{-1/l},1)$。在此
$$
  \lambda^{-m}\le e^2,\qquad
   \int_J(1-\lambda)\,d\nu_\pm\lesssim l,\qquad
                         1-\lambda\gtrsim |p|_\infty,               \tag{7}
$$
最后一式在谱支撑上由联合谱锥给出。令
$$
  P_\lambda(u)=\frac{1-\lambda^2}{1-2\lambda\cos u+\lambda^2},
     \qquad
  Q_\lambda(u)=\frac{2\lambda\sin u}{1-2\lambda\cos u+\lambda^2},
     \qquad U_\pm=\int_J\lambda^{-m} P_\lambda(u)\,d\nu_\pm .
$$
把高转移段的单侧几何级数补到零时刻，得到
$$
           W_{F_\pm}=H_\pm+L_\pm\ \pm U_\pm ,                     \tag{8}
$$
其中 $H_\pm$ 对 $u$ 为次数小于 $m$ 的三角多项式，$L_\pm$ 如 (6)。固定 $p\ne0$ 时高转移段也有几何衰减，(8) 只须对照全部 $|j|\ge m$ 的 Fourier 系数。

## 奇部可全收进有界项

在 $|u|\ge c/l$ 时，(3)、(6)、(7) 给 $|H_\pm|\le C_c l^3$，因为此处 $U_\pm\lesssim l/u^2$。取足够小的固定 $c>0$，三角多项式的 Bernstein 不等式 $\|H_\pm'\|_\infty\le m\|H_\pm\|_\infty$ 将此界延至全部 $u$。在 (8) 的奇部取 $u=0$，左侧非负，故
$$
                 \int_J\frac{d\nu_-}{1-\lambda}\lesssim l^3 ,
            \qquad
                 \int_J |d\nu_{+-}|\lesssim l^2 .                  \tag{9}
$$
第二式由第一式、(7) 及交叉谱的 Cauchy 不等式得到。

回到复组合 $F$。按 (4) 有
$$
        W_F=H+L+U_+-U_-+
                2\int_J\lambda^{-m} Q_\lambda(u)\,
                                  \operatorname{Im}d\nu_{+-},       \tag{10}
$$
其中 $H$ 次数仍小于 $m$。在 $|u|\ge c/l$ 上，最后一项由 (9) 及 $|Q_\lambda|\lesssim1/|u|$ 至多 $C_c l^3$。故同样有 $\|H\|_\infty\lesssim l^3$ 和 $\|\partial_u^k H\|_\infty\le C_k l^{3+k}$。

由两个分母因子 $1-\lambda e^{\pm \mathrm i u}$ 逐次微分，在 $J$ 上有
$$
 \begin{aligned}
        |\partial_u^k P_\lambda(u)|&\le C_k r^{-k} P_\lambda(u),\\
        |\partial_u^k Q_\lambda(u)|&\le C_k r^{-k}
                    \sqrt{P_\lambda(u)/(1-\lambda)} .
 \end{aligned}
$$
确实每个因子的模至少为常数乘 $r$，第二行也可直接对单侧级数的有理式求导。因此 $U_-$ 及其 $k$ 阶导数分别由 $C l^3$ 及 $C_k l^3 r^{-k}$ 控制。(10) 的交叉项及其导数用 (9) 至多 $C_k r^{-k}\sqrt{U_+ l^3}$。先在零阶吸收得 $U_+\lesssim W_F+l^3$，再代回各阶即得 (1)。几乎处处频率上的不等式由 (3) 的连续性延至全体非零频率。对其它两个坐标重复同一证明。
