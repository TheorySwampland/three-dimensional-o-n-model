# 接线小盒的全距离下界不需要柱曲率条件

**研究定理，推导待复核。** 三维最近邻零场自由 XY。任意 $0<b\le\beta_\chi$，$m=m_{\rm ax}(b)$，$G_b(p)$ 为轴向点积。两组接成两个不同自由角的点积记为 $\tau$。对整数 $s\ge1$，
$$
     \boxed{\begin{aligned}
         \tau(Q_s,Q_s+p e_1)&\ge c\left(\frac{s}{p}\right)^2 e^{-mp}
                                                    &&(p>2s),\\
         \tau(Q_s,\partial Q_p)&\ge c\frac{s}{p} e^{-mp}
                                                    &&(p>s),\\
         G_b(p)&\ge c p^{-2}e^{-mp}                 &&(p\ge1).
     \end{aligned}}                                               \tag{1}
$$
常数与 $s,p,b$ 无关，允许 $m=0$。第一式比[先从内盒到外壳再分片 (4)](../thermal/extreme.md#两份谱都看得见端点)少损失两次距离幂。若 $0<b<\beta_\chi$，第三式在 $mp\ge1$ 还可多乘原格层原子 $a(b)$。

关键是保留一只固定小盒的角预测。用它在零横动量取得 $s^2$ 的谱权，再把全部横向尾部用轴上同一份有源配对上盖。预测的局部上确界可以依赖格距和温度，最终只需在两块点积小于 $1/2$ 的情形控制它们的联合归一化。

## 带荷的局部钉扎密度

先固定 $b<\beta_\chi$、$s$，取 $D=Q_s$、$Y=\partial Q_{5s}$，$z_x=e^{\mathrm i\theta_x}$。在未接线全格上写
$$
  V_\alpha=\frac{p_{D\mid Y}(\alpha)}{p_D(\alpha)},\qquad
  U_s=\int e^{\mathrm i\alpha} V_\alpha\,\frac{d\alpha}{2\pi},\qquad
  u_s(x)=E[\bar U_s\,\mathcal T_x U_s].
$$
这里的密度以点上 Haar 测度之积为参考，在 $D$ 全部自旋取同一角 $\alpha$ 时读取。$\mathcal T_x$ 为平移，$u_s(p)=u_s(pe_1)$。这些局部函数有界，**不使用一致上界**。$U_s$ 在空间立方群中不变，带内部荷一。

两块的五倍盒互离时由[钉扎密度公式](../thermal/strip.md#两个小接线块穿过自由柱)，
$$
          u_s(x)=\tau(Q_s,Q_s+x)\,N_s(x),\qquad
       N_s(x)=\iint E[V_\alpha\,\mathcal T_x V_\omega]\,
                              \frac{d\alpha\,d\omega}{(2\pi)^2}.
$$
有
$$
       1\le N_s(x)\le
         \exp\left\{4\log(2)\frac{\tau(Q_s,Q_s+x)}
                                     {1-\tau(Q_s,Q_s+x)}\right\}.    \tag{2}
$$
下界用两份自由角锁定增权的 Ginibre 正相关。上界先取两端同角，因相对角的 Fourier 系数非负，再用[混合压强 (2)](../../../ising-to-o-n/work/lee/phase/angle.md#定理)。可在有限图上对两组等强正场使用该式，令场强趋于无穷，分母各除同一套单点场因子，核密度连续即给全钉扎值。送自由极限得到上式。特别是 $\tau\le1/2$ 时 $N_s\le16$。

将 $U_s$ 贴到时间 $5s$ 的反射面读[正转移矩 (2)](../thermal/extreme.md#一枚共同的荷一向量)。在 $r\ge p\ge10s+1$ 和 $w\in\mathbb Z^2$ 上得
$$
             0\le u_s((p,w))\le u_s(p),\qquad
                      u_s(r)\le e^{-m(r-p)}u_s(p).                  \tag{3}
$$
第二式用[各轴转移隙](../mass/threshold.md#谱的下限)，首式上界用横移 Cauchy。这里只用固定格距的有界局部函数和全格正转移。以下会在所有坐标方向使用同一个 $u_s$ 的 (3)。

## 零横动量的谱权

对 $n>5s$ 记
$$
       H_n=\sum_w G_b(n,w),\qquad
       A_n=\sum_w E[\bar U_s z_{(n,w)}].
$$
$A_n$ 是 $Q_s$ 全钉正方向后的远层纵向磁化之和。由[平面命中 (4)](../mass/fixed.md#平面命中和全对齐)，将时间零的小方片扩大到整盒给出
$$
                  A_n\ge c s\sqrt{H_{2n}}.
$$
该命中估计只用真实角的同号预测和全正上盖。对整数 $k>5s$ 用时间 $k$ 的反射 Cauchy，在两向量上作横向大方片求和再除以面积平方根，得
$$
                  A_n^2\le
                  \left(\sum_w u_s((2k,w))\right) H_{2n-2k},
                                         \qquad n>k .
$$
这是[全对齐 (5)](../mass/fixed.md#一个固定向量同时控制所有时间)在估计第一向量之前的形式。固定格距各和绝对收敛。按[原格层原子](../mass/patch.md#真实零横动量空间)，$H_{2n}/H_{2n-2k}\to e^{-2km}$，故
$$
                  \sum_w u_s((2k,w))\ge c s^2 e^{-2km}.              \tag{4}
$$
其中 $c$ 已不依赖 $b,s$。

对 $|w|_\infty>2k$，先在实现该最大值的横轴使用 (3) 的横移式，再在该轴上从 $2k$ 传播到 $|w|_\infty$，于是
$$
          0\le u_s((2k,w))
                 \le e^{-m(|w|_\infty-2k)_+}u_s(2k)
                                      \qquad(w\in\mathbb Z^2).
$$
指数尾仍乘**同一只轴向小盒配对**。求和给出
$$
           u_s(2k)\ge c s^2 (2k+1/m)^{-2} e^{-2km}.                  \tag{5}
$$
由 (2)，点积不超过 $1/2$ 时可把左边换成 $16\tau$。点积大于 $1/2$ 时直接得到同阶下界。

对普通单磁沿三轴作完全相同的求和，左边用 $G_b(p)$，整层和是 $H_p\ge a(b)e^{-mp}$，所有整数 $p\ge1$ 都适用，得到
$$
                     G_b(p)\ge c a(b)(p+1/m)^{-2}e^{-mp}.            \tag{6}
$$

## 改温与奇数距离

对 (6)，$mp\ge1$ 时已经给出所需下界，且 $a(b)\ge1$。对 $mp<1$，按[由质量唯一调温 (2)](../mass/inversion.md)取 $b'<b$ 使 $m(b')p=1$，由 Ginibre 用 $b'$ 的下界，得到 (1) 第三式，也覆盖 $b=\beta_\chi$。

对第一式，设 $p\ge80$，$s\ge2$。取
$$
          s'=\min(s-1,\lfloor p/20\rfloor),\qquad
                       2k=2\lfloor p/2\rfloor .
$$
有 $s'\ge c s,\ 2k>10s'$。在第一只盒中取以原点为心的 $Q_{s'}$，第二只中取 $2k e_1+Q_{s'}$。在 $mp\ge1$ 时应用 (5) 及 (2)，得到第一式。这里选取偶数时向下取整，允许 $m$ 很大。$mp<1$ 时先把温度调至 $m(b')p=1$，两组接线后的点积仍满足 Ginibre 的补边比较。$p<80$ 或 $s=1$ 时直接用已经证明的单磁下界。第二式在第一式取 $2p+1$ 时会多一步指数损失，可直接取 $2p$。两盒 $Q_s$ 与 $Q_s+2p e_1$ 各自半径 $p$ 的外壳把两端分开且彼此相切。先将两张外壳并为一个中间端，按[串联 (1)](../../../ising-to-o-n/work/lee/series.md#串联与分片)得
$$
          \tau(Q_s,Q_s+2p e_1)\le \tau(Q_s,\partial Q_p)^2 .
$$
确实第一段多接的远壳全部位于自身外壳以外，不改变内侧角分布，另一段同理。至此证完 (1)。

在[两次去接线的轴上结论](connector.md#回到原轴)中可将 $G_b(n)$ 的下界提高为
$$
                c v_s^2 (1+n/s)^{-2}e^{-mn},\qquad n\ge s .
$$
这一步才需要该页的额外输入。
