# 正距联合律的有限秩逼近与开孔总变差

**研究推导，待复核。** 三维最近邻零场自由 XY 于 $\beta_\chi$。前两节只要求[标准柱曲率上界](../../os/vector/twist.md)。后两节假设非零全格距磁极限 W 和[固定剂量分隔 U](annulus.md)。先保留有界固定几何。跨面测试的范数取在实际联合律上，允许同时读取孔外事件。

## 一阶误差的任意秩幂

设 $Y$ 为一座直径至多 $LR$ 的盒内任意真角，$X$ 为与该记录集相距至少 $aR$ 的任意真角。允许两端各用私有通道。$0<a<1<L$ 固定，$R$ 为格单位。记 $p_X,p_Y$ 为两端真实边缘。给定 $N>0$，当 $R\ge R_0(a,L,N)$，对任意整数 $k\ge1$ 有
$$
 \boxed{\quad
    \inf_{\mathrm{rank}(D)\le k}
      \left\|\frac{dP_{X,Y}}{dp_X dp_Y}-D\right\|_{L^1(p_X p_Y)}
                       \le C_{a,L,N} k^{-N} .
       \quad}                                                       \tag{1}
$$
秩至多 $k$ 指至多 $k$ 个两端一阶函数乘积之和，允许正负。更一般地，$Y$ 的直径受限即可，不要求 $X$ 与包住 $Y$ 的整座盒有间隙。

取固定 $m\ge2$，按[多道删边权 (4)](../entropy/nearly.md#原格上的权与代价)在间隙内放 $m+1$ 张逐次向外的分隔真表 $Z_0,\ldots,Z_m$，非凸情形用该处的有限格盒并。此时 $Y,Z_0,\ldots,Z_m,X$ 成 Markov 链。表上真实边缘为 $p_j$，邻表相对各自边缘积的核为 $K_j$。以 $w_j=u_j/v_j$ 表外切口、内切口两种删边密度之比，见[两种权 (2)](../entropy/tower.md#密度的两种权)。取 $C_*=\exp(C_{a,L} m^2)$，则
$$
         \int (w_j+w_j^{-1})\,dp_j\le 2 C_*,
    \qquad
         \|B_j\|_{\rm HS}\le C_*^2,\qquad
         B_j(z,t)=K_j(z,t)\sqrt{w_j(t)/w_{j-1}(z)} .
$$
各核从第 $j-1$ 层的真实二阶空间作用到第 $j$ 层。这里直接复合所有带权核。中间权逐点消去，若 $\widehat K$ 是首末表联合密度，便有
$$
        B=B_m\cdots B_1=\widehat K\sqrt{w_m/w_0}.
$$
等式指积分核，用非负性即可交换积分。记 $s_i$ 为依次递减的奇异值。对任意 $n\ge1$ 有
$$
       s_{m(n-1)+1}(B)
                    \le\prod_{j=1}^m s_n(B_j)
                    \le C_*^{2m} n^{-m/2}.
$$
事实上在初始空间限制每次送入 $B_j$ 的向量与其前 $n-1$ 个右奇异向量正交，总余维至多 $m(n-1)$，在这个子空间上逐次取界即可。故前 $k$ 项截断 $B^{(k)}$ 满足
$$
         \|B-B^{(k)}\|_{\rm HS}\le C_{a,L,m} k^{(1-m)/2}.
$$
恢复端点权时只在真实边缘积上付一阶误差，因而
$$
 \left\|\widehat K-B^{(k)}\sqrt{w_0/w_m}\right\|_{L^1(p_0p_m)}
 \le \left(\int w_0\,dp_0\int w_m^{-1}\,dp_m\right)^{1/2}
                \|B-B^{(k)}\|_{\rm HS}.
$$
恢复权的每个乘积因子均可积，秩不增。按首末表到 $Y,X$ 的私有通道取条件期望，一阶误差收缩，仍是至多 $k$ 个积。取 $m\ge 2N+1$ 即得 (1)。此处没有取得去权后二阶核的界。

## 从单项测试到后验总变差

设 $\mathcal E\subseteq\sigma(X)$。只需 (1) 在 $X,Y$ 的全部有限分箱上成立，即联合概率矩阵在普通逐项绝对值和下距秩 $k$ 矩阵至多 $C_{a,L,N}k^{-N}$。取总变差为对模至多一的测试的上确界。若
$$
       \sup_{|f|\le1}
       \|E[f(Y)\mid X]-E[f(Y)\mid\mathcal E]\|_2\le\delta,
                         \qquad 0<\delta\le1 ,
$$
则对任意 $0<\epsilon<1$，
$$
 \boxed{\quad
      \left\|\|\mathcal L(Y\mid X)-\mathcal L(Y\mid\mathcal E)\|_{\rm TV}
                                                   \right\|_2
                \le C_{a,L,\epsilon}\delta^{1-\epsilon}.
        \quad}                                                       \tag{2}
$$
左端可以先给出 $X$，再选最坏的测试。固定 $\epsilon$ 使用一个固定 $N=N(\epsilon)$ 即可。

先对 $Y$ 取有限分箱。记 $\rho=\mathcal L(Y\mid X)$ 为概率行向量。取 $X$ 的一个有限分箱，使 $\rho$ 和它在分箱上的条件均值在平均一阶距离内相差不超过 $k^{-N}$。对联合分箱矩阵用 (1)，非零行按 $X$ 箱概率相除，故存在一个固定的行子空间 $W$，有
$$
          \dim W\le k,\qquad
          E\,\operatorname{dist}_1(\rho,W)
                      \le (C_{a,L,N}+1)k^{-N}.
$$
置 $\alpha=\rho-E[\rho\mid\mathcal E]$。由距离的凸性及三角不等式，$E\,\operatorname{dist}_1(\alpha,W)$ 至多为上述右端的两倍。

在 $W$ 取一组单位一阶向量，使其相对某组基底的行列式绝对值最大。替换任意一行可知对应坐标泛函的范数均为一。将它们等范延拓到整个行空间，得到 $\dim W$ 个模至多一的固定测试 $f_i$。于是
$$
        \|\alpha\|_1\le
            \sum_i|\alpha f_i|+(1+k)\operatorname{dist}_1(\alpha,W).
$$
先在 $W$ 内取最近向量并按基展开，即得此式。用 $\|\alpha\|_1\le2$ 及单项测试的假设，
$$
        \big\|\|\alpha\|_1\big\|_2
                \le k\delta+C_{a,L,N}(1+k) k^{-N/2} .
$$
取 $k=\lceil\delta^{-\epsilon}\rceil$、$N\ge 2/\epsilon+2$。增加 $Y$ 的有限分箱至生成全部事件，总变差单调趋向原值，得到 (2)。可在标准 Borel 版本上取条件律，完备化不影响这些估计。

磁场弱极限上，同一几何的分箱条件仍成立。对支撑互有正距的磁场读数，先用连续性分箱逼近固定有限事件组，按弱收敛传递每项概率。固定尺寸下，近似矩阵的各项有界，秩至多 $k$ 的条件闭，故一阶误差保留。如使用整面芽或紧集芽，先在薄邻域内作相同的有限逼近，只需保留间隙的一半。全平面可按有界柱逐次逼近，$X$ 的直径没有上限。这一步只传递分箱矩阵的秩估计，无须选择极限上的删边权。

## 小孔上方及下方的联合读数

采用[孔外正距盒 (1)](../membrane/half.md#一侧任意测试)的原格或连续记号。$X$ 为完整中面，$\mathcal E$ 为挖去切向半径 $r$ 方孔的外部，连续时用[四份记录](../mask/causal.md#外侧的四份记录) $\mathcal O_{x,r}$。孔心 $x$ 在固定有界盒内。$Y_\pm$ 为 $Q_L\cap\{\pm z\ge a\}$ 上的全部真读数，$Y=(Y_+,Y_-)$。原格先固定几何，后取足够小的格距。存在固定 $\kappa_1>0$，使
$$
 \boxed{\quad
      \left\|\|\mathcal L(Y\mid X)-\mathcal L(Y\mid\mathcal E)\|_{\rm TV}
                                                   \right\|_2
                       \le C_{a,L} r^{1+\kappa_1},
                   \qquad 0<r<1/8 .
       \quad}                                                        \tag{3}
$$
对 $Y_+$ 用所引正距盒估计，取 (2) 中 $\epsilon$ 足够小使 $(1+\kappa)(1-\epsilon)>1$。对 $Y_-$ 同理。两侧给定 $X$ 后独立，故 $\mathcal L(Y\mid X)$ 与 $\mathcal L(Y_+\mid\mathcal E)\otimes\mathcal L(Y_-\mid\mathcal E)$ 的总变差至多为两项之和。再把这个乘积换成真正的 $\mathcal L(Y\mid\mathcal E)$，由条件 Jensen 至多增加同等的二阶误差。

特别地，存在固定 $p>q>2$、$\kappa_2>0$，使任意 $\sigma(Y)\vee\mathcal E$ 上的 $F$ 满足
$$
      \|E[F\mid X]-E[F\mid\mathcal E]\|_q
                 \le C_{a,L} r^{1+\kappa_2}\|F\|_p .              \tag{4}
$$
对有界 $F$，二阶界由 (3) 直接给出，无穷阶界为 $2\|F\|_\infty$。插值取 $q$ 充分接近二，仍有严格大于一的幂。令 $\|F\|_p=1$，在 $r^{-\eta}$ 截断，$\eta$ 充分小。截断尾的 $q$ 阶范数至多 $r^{\eta(p/q-1)}$，取 $p$ 充分大即可。全程只用 $F$ 的一个联合范数。

## 一次点值的延拓

固定 $0<d\le1$，连续场中取 $\mathcal D=\sigma(Y)\vee\mathcal O_{x,d}$。对任意 $F\in L^p(\mathcal D)$，用[孔外一次点值 (1)](../membrane/puncture.md#结论)定义
$$
     \boxed{\begin{aligned}
       \Gamma_x(F)&=\lim_{r\downarrow0} E[\Lambda_{x,r} F],\\
       |\Gamma_x(F)-E[\Lambda_{x,r} F]|
                  &\le C_{a,L} r^{1+\kappa_2-\Delta}\|F\|_p,
                   \qquad 0<r<\min(d,1/8).
     \end{aligned}}                                                  \tag{5}
$$
事实上，对 $r/2\le u\le r$，相容性及 $X$ 上可读性给出
$$
      E[(\Lambda_{x,u}-\Lambda_{x,r})F]
        = E\big[\Lambda_{x,u}
             (E[F\mid X]-E[F\mid\mathcal O_{x,r}])\big].
$$
用 $q/(q-1)<2$ 的一次点值界与 (4)，再按二幂区间相加。于是 $E[\Lambda_{x,r}\mid\mathcal D]$ 在 $L^{p/(p-1)}$ 中强收敛，逼近误差同 (5)。对不同 $\mathcal D$ 得到的极限依条件投影相容。在所有距离和盒径按同一比例 $b$ 伸缩时，极限的对偶范数乘 $b^{-\Delta}$。乘积 $F=F_+F_-$ 的情形与[双侧配对 (5)](../membrane/half.md#正负两侧的配对)相同。

上述 $C_{a,L}$ 在 $L/a$ 增大时允许很大。对方盒可以从 (1) 取 $\exp(C(L/a)^2)$ 量级的上界，因为固定层数的切口总面积为 $O(L^2R^2)$，分片边长为 $c aR$。该估计没有直接覆盖任意贴近中面的三维外域，也未证明 $\Gamma_x$ 等于一枚局部场。
