# 用体化学势控制普通自由柱的两个端面

取三维最近邻单位球面铁磁模型，固定整数 $N\ge2$ 和逆温度 $\beta>0$。$B$ 是边长 $W$ 的自由正方截面，$S=W^2$。沿轴向取两端相距 $n$ 条键的柱，允许在每一端另接任意长度的自由延伸。两端分别加同一平面中同向的非负场 $t_i,s_i$，可随点变化。记两组场相对转角的负对数配分在零角的曲率为 $T$。令 $g$ 为[单平面零场体增压](../continuity/density-energy.md)。以下为研究证明，待复核。

## 结论

有常数 $C_\beta$ 与端场和延伸无关，使
$$
       \boxed{\quad
         0\le \frac{nT}{S}\le
           \frac{2g(\mu)}{\mu^2}
                 +\frac{C_\beta}{\mu^2}\left(\frac1n+\frac1W\right)
                    \qquad(0<\mu\le1,\ n\ge2).
       \quad}                                                        \tag{1}
$$
于是 $n,W$ 都趋于无穷时，左侧上极限至多为 $\rho_*$。特别 $N\ge4$ 且 $m_\beta=0$ 时，**在所有端场及延伸上一致**有 $T=o(S/n)$。也可将任一端的所有自旋固定在该方向。

以下取 $N\ge5,\ m_\beta=0$。记 $\pi$ 为该温度唯一平移不变 Gibbs 态。设
$$
       \boxed{\quad
          \limsup_{\mu\downarrow0}
            \frac{2g(\mu)}{\mu^2}\log\frac1\mu<\frac1{16}.
       \quad}                                                        \tag{2}
$$
则普通自由立方盒 $[-L,L]^3$ 在固定原点沿全部整数半径局部收敛到 $\pi$。在一个无穷半径列上违反局部收敛，则可抽子列使每个固定 $0<a<1/2$ 都有
$$
       \liminf_{L\to\infty}\,
          \inf_{L^{-a}\le\mu\le1}
               \frac{2g(\mu)}{\mu^2}\log L\ \ge\ \frac18 .           \tag{3}
$$
这里 $\log$ 为自然对数。证明未给出 (2)，也未排除 (3)。在临界应用中可固定 $\beta=\beta_{\rm ord}$ 或 $\beta_*$，不要求二者相等。只用[全温度刚度公式](../continuity/charge-sum.md#定理)已知 $g(\mu)=o(\mu^2)$，还需要控制趋零的速度。

## 一　端向量的代价

令 $K$ 为无场转移，层内作用两侧各半，$\lambda=\|K\|$，选定内部平面的荷算子为 $Q$，$K_\mu=K e^{\mu Q}$。把两侧延伸及端场都归入端向量 $f,b$，它们是严格正的实函数。在时间边逐层插入同样的纯虚角 $-\mathrm i\mu$，两端场不动，配分比为
$$
          M(\mu)=\frac{\langle f,K_\mu^n b\rangle}
                              {\langle f,K^n b\rangle} .
$$
这里的矩阵元约定可同时改变 $\mu$ 的符号。实角时逐层旋转，延伸部分跟同侧一起转，故此比值正是两组外场相对转过总角 $-\mathrm i n\mu$ 的解析延拓。由[给定半径后的二次比较](../continuity/density-energy.md#二与齐次磁场的联合凸性)，
$$
                       \log M(\mu)\ge n^2\mu^2 T/2 .
$$
各场腿接到共同外部角即可。这里改变的是两端**方向**，不改变两端的模。

估计分母。零场 $K$ 的逐点核在 $[e^{-C_\beta S},e^{C_\beta S}]$ 之内，$|\log\lambda|\le C_\beta S$。单位正首向量由核的比值有上界 $e^{2C_\beta S}$。因而对 $n\ge2$，
$$
      K^n(x,y)\ge e^{-C'_\beta S}\lambda^n .
$$
的确先用两侧各一次 $K$ 将点质量映成有正常数下界的函数，再用正谱保留中间 $K^{n-2}$ 的首投影，常数函数对首向量的内积至少为其上确界的倒数。分子取两端各一步后用 $L^2$ 范数，因 $|\mu|\le1$，偏移单步的逐点核模至多为 $e^{C'_\beta S}$。所以
$$
   \log M(\mu)\le C''_\beta S+(n-2)\log(\|K_\mu\|/\lambda)
        \le C''_\beta S+n S[g(\mu)+C_\beta/W] .
$$
两个端向量的 $L^1$ 范数在比值中相消，最后使用[横截面拼接误差 (4)](../continuity/charge-band.md#一从体压强到整段边际能量)。这证得 (1)，并由先送尺寸再送 $\mu\downarrow0$ 得到定性后果。固定端可先用大场再取极限，有限图的相对角导数收敛也可先把角放在内边再用集中性。

## 二　对数常数和半步采样

令 $W=2L+1,\ n=L$，置
$$
       b_L=\inf_{0<\mu\le1}
          \left(\frac{2g(\mu)}{\mu^2}+\frac{C}{L\mu^2}\right)
$$
常数 $C$ 足以应用 (1)。$b_L\to0$。沿用[两面加场的四图](../ising-ii/center.md#两面加场和自由端的交比)，取每端场强常数 $t,s$，内部坐标分别为场轴 $X$ 和横轴 $Y$。各图均有
$$
  |\partial_t\partial_s\log Z(t,s)|
    \le\langle Y_{\rm left}Y_{\rm right}\rangle
    \le S\min\left(\frac1t,\frac1s,\frac{b_L}{Lts}\right).           \tag{4}
$$
前两项由行和，第三项因为 $ts\langle Y_{\rm left}Y_{\rm right}\rangle=T$，其中端面读数为相应分量的和。(4) 是对原来 $\beta$ 系数的改进。若至少一个场强大于一，还可以用[强场端点 (7)](../ising-ii/cavity.md#强场端点的额外衰减)在右边补上 $C_{N,\beta}/\sqrt{(1+t)(1+s)}$，因为该式以未经放大的真实横向核为上界因子。

在 $[1/L,1]^2$ 上积分 (4)，得到 $(S/L)b_L\log^2 L$。在 $[0,1]^2$ 内其余部分，令 $d=b_L/L$，合并两三角形，以小变量 $s\le 1/L$ 先表示为
$$
       2S\int_0^{1/L}\min(1,d/s)\log(1/s)\,ds
          =o((S/L)\log L).
$$
确实 $s\le d$ 部分为 $2S d(1+\log(1/d))$，另一段为 $S d(\log^2(1/d)-\log^2 L)$，用 $b_L\to0$ 即可。在强场区域取 $t\ge1$ 并交换两个变量，所得积分至多
$$
 C S\int_1^\infty\frac{dt}{t\sqrt{1+t}}
         \int_0^\infty\frac{\min(1,d/s)}{\sqrt{1+s}}\,ds
   \le C' S d (1+\log(1/d))=o((S/L)\log L).
$$
同一个余项界对全部延伸成立。将端场趋于无穷，用[四图约去锁定端](../ising-ii/center.md#两面加场和自由端的交比)，再将延伸趋于无穷，便对[自由端残余对数配分](../ising-ii/center.md)得到
$$
       0\le q_L\le \frac{4S}{L}\,b_L\log^2 L+o(L\log L).             \tag{5}
$$
特别无额外假设已有 $q_L=o(L\log^2 L)$。也可在 (5) 左侧只用同一截面上的 $P(L)+P(3L)-2P(2L)$，$P$ 为零场对数配分，长度按键计。

若 $\limsup b_L\log L<1/8$，由 $4S/L^2\to16$ 得 $q_L/L-2\log L\to-\infty$。[临界常数采样](../ising-ii/prism/sampling.md#临界常数)在三个轴上分别给出固定中心所有聚点的平移不变性。因 (2) 下可取 $\mu=(\log L)/\sqrt L$，此条件成立。反向，若有一列局部律离 $\pi$ 有固定正距离，沿该列必须有 $\liminf b_L\log L\ge1/8$，否则再抽列应用相同采样即可。对 $L^{-a}\le\mu\le1$，$(C/(L\mu^2))\log L$ 一致趋零，即证 (3)。

## 三　同强实场只剩一个三点积分

在[对称柱的记号](../longitudinal-zero/symmetric.md)下，取 $n=L,\ S=(2L+1)^2,\ D=S/L$，在长度 $\lceil L/2\rceil\le j\le L$ 上同样应用 (1)。这时 $a=0,1$ 分别取两端同时自由和同时接无限延伸，$B_a(j,t)$ 是同强两端的角曲率。已无条件有
$$
          \sup_{j,a,t\ge0} B_a(j,t)=o(D)
$$
其中 $j,a$ 限于刚指定的集合。因此由[同强处的三点式 (7)](../longitudinal-zero/symmetric.md#同强处的三点式)，只须对两种 $a$ 证明
$$
  \limsup_{L\to\infty}\frac1{S}
      \sum_{j=\lceil L/2\rceil}^L
           \int_{1/L}^1 t^2
             \operatorname{Cov}_{a,j,t}(Y_{\rm left}^2,X_{\rm right})
                     \,dt\ \le 0 .                                  \tag{6}
$$
这会给该文 (2) 所需的 $o(D)$，因为反射纵向协方差非负。没有要求单个三点核定号。(6) 与 (2) 是分别可用的充分条件，不需要同时成立。
