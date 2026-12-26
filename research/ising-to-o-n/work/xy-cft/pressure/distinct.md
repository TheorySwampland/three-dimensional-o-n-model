# 确定稀疏表的互异磁矩

三维自由 XY 在 $\beta_\chi$ 有[非零全格距磁极限](../normalization.md)。置 $a=a_R$，$1<q=2\Delta<3/2$。取
$$
                    T=1+\max_{1\le l\le R}\mathcal T_l,\qquad
                    \theta=(1-\delta)/2<1/2
$$
其中 $\mathcal T_l$ 为标准柱曲率，$\delta$ 来自[单臂增益](../charge/soft.md)。以下为研究推导，待复核。

## 结论

在直径至多 $C R$ 的区域中选确定点表 $S$，$|S|\le N$，$N\le C R^3$。设有固定 $d>q$，对 $i\in S$ 及 $1\le l\le C R$，
$$
         \#\{j\in S:0<|i-j|_\infty\le l\}
                          \le C N(l/R)^d .                         \tag{1}
$$
特别可以在平面上或三维盒内取任意互距至少 $c R N^{-1/d}$ 的点，分别用 $d=2,3$。在有限铁磁子图上可有任意非负纵场 $h$，要求其支撑离 $S$ 至少 $cR$，边强至多 $\beta_\chi$。$X_i$ 为第一分量。存在 $\epsilon>0$ 使
$$
  \boxed{\quad
   \log\mathbb E_h\prod_{i\in S}
            \left(1+\frac{t}{Na}X_i\right)
       \le C\left(t T^\theta+t^{2-\epsilon}\right),
                   \qquad 0\le t\le c_0 N a .
  \quad}                                                            \tag{2}
$$
这里 $c_0>0$ 固定充分小。更一般，右端还控制
$$
      \log\mathbb E_h \exp\left(\frac{t}{Na}\sum_{i\in S}X_i\right)
                      -|S|\log I_0\left(\frac{t}{Na}\right)
                                                                    \tag{3}
$$
直至 $t\le C R^3$，$I_0$ 为零阶修正 Bessel 函数。对 (2)，把相同位置的对角噪声直接放回指数会失去所需的幂次。

从而对任意 $\eta>0$，若 $N a^2\ge c_1>0$，则存在 $\xi>0$，对 $1\le k\le N R^{-\eta}$ 有
$$
 \boxed{\quad
     \sum_{i_1,\ldots,i_k\in S\ {\rm 互异}}
              \mathbb E_h X_{i_1}\cdots X_{i_k}
        \le (C N a)^k
                    \left((k!)^{1/2-\xi}+T^{\theta k}\right).
 \quad}                                                             \tag{4}
$$
这允许直接处理确定的取样位置。$T$ 可以趋于无穷。这里的严格增益针对互异点磁矩，没有对包含重复点的标准化和断言同样结果。

## 齐次正场压低非对角和

取齐次正场 $w=b/(R^3 a)$，$1\le b\le C R^{3/2}$，令 $K_w(x)$ 是全格自由穷竭的横向二点，$M(w)$ 为磁化。下述两条估计一同使用，
$$
       M(w)\le C a(T^\theta+b),\qquad
       \max_{i\in S}\sum_{j\in S\setminus i} K_w(i-j)
                              \le C N a^2 b^{-\epsilon_1}.         \tag{5}
$$
首式在半径 $c R$ 内保留齐次场，把盒外全固定正向。再用[磁化次可加性](../../lee/response.md#正场与分离源)，两部分分别支付全正外部引起的 $C a T^\theta$ 及 $w$ 乘零场二点和 $C R^3 a^2$。在 $w=0$ 的非对角和上界不带 $b$ 因子。

对次式，按[齐次场的点态折扣 (3)](../arm/twice.md#齐次正场)，取 $\epsilon_1>0$ 充分小及 $q<q'<d-3\epsilon_1$。对距离 $l$ 的点，按[正则变化](../normalization.md)有
$$
    K_w(x)\le C a^2(R/l)^{q'}
                   \left(1+b(l/R)^3\right)^{-\epsilon_1},
                  \qquad |x|_\infty=l\le C R .
$$
用到 $a_l\ge c a_R$。因 $w\le1$ 对充分大 $R$ 成立，(1) 按距离二进求和给出 (5)。

## 单点配分先扣掉

取 $z=t/(Na)$，对 $0\le s\le z$，在原图上用 $h+s\mathbf1_S$。对 $i\in S$，由次可加性及只有一枚场时的严格转角对称，
$$
   m_i(h+s\mathbf1_S)-I_1(s)/I_0(s)
          \le m_i(h)+m_i(s\mathbf1_{S\setminus i}).
                                                                    \tag{6}
$$
其中 $m_i(h)\le C a T^\theta$，仍用全正外部。末项可在全格自由态中增加任意齐次正场 $w$。再由 Ward 及横向核随纵场递减，
$$
    m_i(w+s\mathbf1_{S\setminus i})
          \le M(w)+s\sum_{j\in S\setminus i}K_w(i-j).               \tag{7}
$$
确实在两个非负场分别与横向核相乘时均可只保留 $w$ 背景。先在自由大盒上计算并取极限即可，有限支撑的第二项直接取点态极限。右端的求和**没有对角**。

对 $0\le t\le1$，取 $w=0$。对 $1<t\le C R^3$，取 $b=\sqrt t$，用 (5)。将 (6) 对位置求和，从零积分至 $z$，左端为 (3)，右端至多
$$
     C\big(t T^\theta+t b+t^2 b^{-\epsilon_1}\big)
       \le C'\big(t T^\theta+t^{2-\epsilon}\big) ,
$$
其中 $\epsilon=\min(1/2,\epsilon_1/2)$。小 $t$ 时右端直接用 $C(t T^\theta+t^2)$。这是 (3)。

对 $0\le z\le c_0$，$e^{2zX}/I_0(2z)$ 的角 Fourier 系数非负，常数项一，一次项 $I_1(2z)/I_0(2z)\ge z/2$。故逐项支配 $1+zX$。任意非负纵场下的复荷矩非负，(3) 用 $2t$ 就给 (2)。

## 提取磁矩

(2) 左端对数内部的多项式系数非负，$t^k$ 系数正是 (4) 左端除以 $k!(Na)^k$。缩小 $\epsilon$ 使 $1/(2-\epsilon)=1/2+\xi$ 且 $3\xi<\eta/2$。取
$$
               t=c_2\min(k^{1/2+\xi}, k/T^\theta).
$$
因 $k\le N R^{-\eta}$，$N\le C R^3$ 且 $N a^2\ge c_1$，上式至多 $c_0 N a$。右端的对数代价至多 $C k$。用非负系数及 Stirling 估计，即得 (4)。
