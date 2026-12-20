# 两档独立格点噪声读出原磁化率的平方

## 结论

仍取三维最近邻单位球面铁磁、$3\le N<\infty$，固定 $\beta>0$ 且 $m_*(\beta)=0$。这里不使用真实自旋生成记录。取每点每个分量独立标准高斯 $\xi$，格点噪声**方差**为 $u$。在体积 $V=L^3$ 的偶周期立方体置
$$
 \begin{aligned}
 B_{L,u}(h)&=V^{-1}\mathbb E_\xi
      \log\frac{Z_{L,\beta}(h+\sqrt u\,\xi)}{Z_{L,\beta}(\sqrt u\,\xi)},
      & B_u(h)&=\lim_L B_{L,u}(h),\\
 w_{L,u}(h)&=\langle s_0\rangle_{\beta,h+\sqrt u\,\xi}.
 \end{aligned}
$$
$h$ 沿第一轴，$M(h)=M_\beta(h)$ 为**无噪声**正场磁化，$\chi=\chi(\beta)$ 为零场点积磁化率。平均压强的体极限可用平铺切盒取得，因为跨盒边的代价仍至多为每条 $\beta$，独立格点项有有限一阶矩。以下先取体极限再送 $h\downarrow0$。

**定理。** 有
$$
 \boxed{\qquad
  B_{h^2}(h)-B_{2h^2}(h)
        \sim \tfrac12 h^2 M(h)^2,\qquad
  \lim_{h\downarrow0}\frac{2[B_{h^2}(h)-B_{2h^2}(h)]}{h^4}
                               =\left(\frac{\chi}{N}\right)^2 .
 \qquad}                                                            \tag{1}
$$
并有只在一个格点、两种齐次场下计算的版本。两支用同一份高斯，
$$
 \boxed{\quad
 \lim_{h\downarrow0}\limsup_L\int_1^2
       \mathbb E_\xi\left|
          \frac{w_{L,vh^2}(h)-w_{L,vh^2}(0)}{M(h)}-e_X
                     \right|^2\,dv=0 .
 \quad}                                                             \tag{2}
$$
所以把 (2) 中的磁化差直接除以 $h$ 再取平方均值和积分，其极限也是 $(\chi/N)^2$，无论 $\chi$ 有限还是无穷。

特别地，对任何 $\beta<\beta_{\rm ord}$，(1) 的增压差在 $\chi$ 有限时为 $O(h^4)$，而在 $\chi$ 无穷时除以 $h^3$ 趋于无穷。这给一个只在同一逆温度、均匀场与独立格点噪声同阶时进行的检验。下文未证明整个无序内区都满足第一种界。

## 一　以格点记录的平均信号作平移

记无噪声压强增量为 $P(h)$，取
$$
  D_u(h)=P(h)+u/2-
    \lim_L V^{-1}\big[\mathbb E_\xi\log Z_{L,\beta}(h+\sqrt u\,\xi)
                                     -\log Z_{L,\beta}(0)\big].
$$
它正是[格点记录](pair.md#三同一温度的两个平均增压)中
$V^{-1}D(\gamma_u\Vert\rho_{\beta,h}^u)$ 的体极限，其中格点高斯为 $\gamma_u=\mathcal N(0,u I)$，$\rho_{\beta,h}^u$ 是先取无噪声正场自旋再报告 $u s+\sqrt u\,\xi$ 的律。特别
$$
              B_u(h)=P(h)-D_u(h)+D_u(0).                            \tag{3}
$$

给定 $h,u>0$，解 $x+u M(x)=h$。因无自发磁化，左端在 $x\ge0$ 连续严格递增，从零趋于无穷，故 $x$ 唯一。记 $m=M(x)$。则
$$
 \boxed{\qquad
      0\le D_u(h)-[P(h)-P(x)-u m^2/2]\le C_\beta u^{3/2}
                         \qquad(0<u\le1).
 \qquad}                                                            \tag{4}
$$
此式在 $h=0$ 取 $x=m=0$。证明时把 $\rho_{\beta,x}^u$ 向负第一轴平移 $u m$，每个格点作相同平移，所得律记 $\bar\rho$。相对 $\gamma_u$ 的对数密度为
$$
     \log\frac{Z_{L,\beta}(y+h)}{Z_{L,\beta}(x)}
                -uV/2-m\sum_i y_i\cdot e_X-u m^2 V/2 .
$$
所以 (4) 中所夹的量是 $V^{-1}D(\gamma_u\Vert\bar\rho)$ 的极限。用[反向不超过正向](pair.md#一高斯平移的反向相对熵)，再按[频率分解 (7)](pair.md)把信号换成 $s_i-m e_X$。全部非零频估计不变，常数模给出的上界为
$C u\,\mathbb E_{\beta,x}|\bar s-m e_X|^2$，体极限为零。这就得到 (4)。等价地，除了至多 $C u^{3/2}$ 的误差，$B_u(h)$ 为
$$
              \inf_z\big\{P(z)+(h-z)^2/(2u)\big\}.
$$
极小点即 $x$。这里对参考信号作了平移，未将 $u m^2$ 计入误差。

## 二　不可和时的两个尺度

取 $1\le v\le2$，$u=v h^2$。由 $M(h)/h$ 不增，
$$
               1\ge m/M(h)\ge x/h\ge1-2h .
$$
因 $P(h)-P(x)$ 在 $u m^2$ 与 $u m M(h)$ 之间，(4) 给
$$
 D_u(h)=\tfrac12 u M(h)^2(1+O(h))+O(h^3),\qquad
                    0\le D_u(0)\le C h^3 .
$$
当 $\chi=\infty$，[不可和的小场下界](field.md)给 $h=o(M(h)^2)$。两端 $v=1,2$ 的误差都为 $o(h^2 M(h)^2)$，所以 (3) 给 (1) 第一式。

现在对 $h$ 固定，在有限图对 $D_{L,u}(h)=V^{-1}D(\gamma_u\Vert\rho_{\beta,h}^u)$ 求导。高斯分部积分、$|s_i|^2=1$ 和平均平移不变性给
$$
                    \partial_u D_{L,u}(h)
                          =\tfrac12\mathbb E|w_{L,u}(h)|^2 .         \tag{5}
$$
先在 $[h^2,2h^2]$ 上积分，再过体极限，得到
$$
 \begin{aligned}
 \lim_L\int_1^2 \mathbb E|w_{L,vh^2}(h)|^2\,dv
                              &=M(h)^2(1+o(1)),\\
 \lim_L\int_1^2 \mathbb E|w_{L,vh^2}(0)|^2\,dv
                              &=o(M(h)^2).
 \end{aligned}
$$
第一轴均值按 $v$ 积分后与 $M(h)$ 之比趋于一。具体地，[格点噪声的两侧割线](pair.md#三同一温度的两个平均增压)只须在 $h,(1\pm\epsilon)h$ 把 $B_u$ 与 $P$ 之差控制为 $o(hM(h))$，这里由 (4) 或该文 (8) 得到。有限图割线可以先对 $v$ 积分再取体极限，各个增压在 $[0,2h]$ 上绝对值至多 $2h$。于是平均平方与平均第一坐标合用即得 (2)。这一证明没有在单个 $u$ 上对压强误差直接求导。

## 三　可和时格点噪声的一阶响应

当 $\chi<\infty$ 时，$h^2M(h)^2$ 本身只有四次阶，上节的三次误差不够。以下证明一阶响应的精确抵消。记
$$
          K_{ia,jb}=\pi_\beta(s_i^a s_j^b)
                    =\delta_{ab}\,\pi_\beta(s_i\cdot s_j)/N ,
 \qquad A=\sum_{a=1}^N\sum_{j,b} K_{0a,jb}^2 <\infty .
$$
把周期高斯取自同一全格高斯的居中代表盒。在任意 $L\to\infty$、$u\downarrow0$、$z\to0$ 的序列上，
$$
  \frac{w_{L,u}(z)-\langle s_0\rangle_{L,\beta,z}}{\sqrt u}
             \ \longrightarrow\ \left(\sum_{j,b}K_{0a,jb}\xi_j^b\right)_{a=1}^N
                         \qquad\text{在二阶均值下}.                 \tag{6}
$$
这里右端不含齐次场与噪声的相对比例。

给出证明。用 $\mu$ 表示均匀场 $z$ 的有限图先验，$\nu$ 为再加 $\sqrt u\,\xi$ 后的热律，写 $m=\mu s$ 为全体格点组成的向量。由[任意向量扰动的中心化界](../ising-ii/semicircle.md#逐点停止给出任意向量扰动)和[三分量版本](../ising-ii/semicircle.md#圆周和三分量的另一种微分证明)，有
$$
                 \log\mu e^{f\cdot(s-m)}\le C |f|^2 .
$$
确实，所用的横向核行和在 $z=0$ 时为 $\chi_L/N$，在 $z\ne0$ 时不超过它；周期磁化率在当前温度一致有界。故任意自旋律 $\lambda$ 满足 $|\lambda s-m|^2\le4C D(\lambda\Vert\mu)$。先用
$$
 \mathbb E D(\nu\Vert\mu)
   =u\,\mathbb E\operatorname{Tr}\operatorname{Cov}_\nu(s)
                   -\mathbb E\log\mu e^{\sqrt u\,\xi\cdot s}
   \le u V
$$
得到 $\mathbb E|\nu s-m|^2\le C' u V$。第一式来自高斯分部积分，对数项平均非负由 Jensen。由 $\mu s_0\to0$，可知
$V^{-1}\mathbb E\operatorname{Tr}\operatorname{Cov}_\nu(s)\to1$，在 $0\le u'\le u$ 的噪声方差上也一致。对数项是该迹均值从零至 $u$ 的积分的一半，因此
$$
              (uV)^{-1}\mathbb E D(\nu\Vert\mu)\to1/2 .             \tag{7}
$$

现在用[局部熵分解](channel.md#二先扣除有限块的条件熵)，此处给出格点情形的细节。固定 $n$，尽量多地放入步长 $n+1$ 的边长 $n$ 立方块 $B$，令 $S$ 是全部块外的点。给定 $s_S$，在 $\mu$ 或 $\nu$ 下各块分别独立。以 $C_B(s_S)$ 记 $\mu$ 的块条件自旋协方差。令 $\widetilde\nu$ 保留 $\nu$ 的 $S$ 边缘，其余块按 $\mu$ 条件核重抽。块中对 $\sqrt u$ 的 Taylor 展开给
$$
 \begin{aligned}
 D(\nu_B\Vert\mu_B)
      &=\tfrac u2 \xi_B^{\mathsf T} C_B(s_S)\xi_B+
                      O_n(u^{3/2}(1+|\xi_B|)^3),\\
 (\nu_B-\mu_B)s_B&=\sqrt u\, C_B(s_S)\xi_B+
                      O_n(u(1+|\xi_B|)^2).
 \end{aligned}
$$
角标 $B$ 表示给定 $s_S$ 的条件核。各余项一致于边界，因为固定块内的自旋有界。

随机热律 $\nu$ 的局部极限几乎必为 $\pi_\beta$。事实上噪声和齐次场在每个固定窗内趋于零，故随机极限为 Gibbs 态；其平均平移不变，只能是 $\pi_\beta$，而此无磁化态是极端 Gibbs 态，故随机极限确定。也可直接使用[随机极限的分解](channel.md#一精确的熵及局部极限)的同一 DLR 论证。于是 $\nu C_B$ 与任意固定块噪声的联合极限中，第一项是确定矩阵
$$
                  T_n=\pi_\beta C_B^0 ,
$$
$C_B^0$ 用零场核。固定阶高斯矩允许取期望。以 (7) 减去各块条件熵，并用第二行的均值差，有
$$
 \begin{aligned}
 \lim\frac{\mathbb E D(\widetilde\nu\Vert\mu)}{uV}
   &=\tfrac12\left(1-\frac{\operatorname{Tr}T_n}{(n+1)^3}\right),\\
 \lim\frac{\mathbb E|\nu s-\widetilde\nu s|^2}{uV}
   &=\frac{\operatorname{Tr} T_n^2}{(n+1)^3}.
 \end{aligned}
$$
全方差公式给 $0\preceq T_n\preceq K_{B,B}$，所以第二个极限至多 $A$。由纯性，第一行右侧随 $n\to\infty$ 趋零。具体地，对距边界至少 $l$ 的格点，给定块外后的均值平方平均由给定半径 $l-1$ 小盒外后的同一量控制，后者随 $l$ 趋于无穷而消失。其余格点占比 $O(l/n)$。因此 $\operatorname{Tr}T_n/(n+1)^3\to1$。

对 $\widetilde\nu$ 使用上面的中心化熵界，再用二阶范数三角不等式，先固定 $n$ 取极限再送 $n\to\infty$，得
$$
             \limsup\frac{\mathbb E|\nu s-m|^2}{uV}\le A .
$$
最后，平移不变性给出根的同一上界，对每个固定坐标有
$$
  \mathbb E\left[\frac{\nu s_0^a-m_0^a}{\sqrt u}\xi_j^b\right]
             =\mathbb E\operatorname{Cov}_\nu(s_0^a,s_j^b)
                    \longrightarrow K_{0a,jb}.
$$
先将右侧目标高斯和截到有限支撑，展开二阶误差，再送支撑增大，上界 $A$ 恰被全部用完，证明 (6)。

## 四　消去共同噪声

在 (6) 中分别取 $z=h,0$，$u=v h^2$，$1\le v\le2$。误差趋零的断言对 $v$ 一致，否则选出相应序列即可。又 $M(h)/h\to\chi/N>0$，故对同一份噪声作差，(2) 成立。分别取模平方再平均，由极限高斯中心化，
$$
 \lim_{h\downarrow0}\limsup_L\,
 \sup_{1\le v\le2}
 \left|\frac{\mathbb E|w_{L,vh^2}(h)|^2-
                     \mathbb E|w_{L,vh^2}(0)|^2}{M(h)^2}-1\right|=0 .
$$
将 (5) 从 $h^2$ 积至 $2h^2$ 后用 (3)，即得 (1) 在有限磁化率下的等价式。最后 $M(h)/h\to\chi/N$ 在两种情形都成立，见[横向核与场的零点极限](star.md#单点恒等式)，证明全部结论。
