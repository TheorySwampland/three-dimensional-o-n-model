# 周期横截面无限柱上的真二阶与独立试验

**原格研究推导，待复核。** 三维最近邻零场自由 XY，$\beta_\chi$。柱为 $\mathbb Z\times(\mathbb Z/N\mathbb Z)^2$，纵向无限，横向周期，$N\ge4$。取纵向的平稳自由态 $P$。以下允许任意粗细的格距，但各尺度先在固定 $N$ 上做纵向自由穷竭。这里不用 W，也不作磁带假设。

## 真二阶

给整层取乘积 Haar 概率。用[首值归一的热转移](../operator/return.md#相同时间的逐点界) $T$ 及其单位正首向量 $\omega$。首向量单重由严格正连续核及紧性得到。使 $T$ 正自伴的层内权各计一半，层间核的 Fourier 系数非负。平稳态整层边缘为 $\pi=\omega^2$ 乘 Haar 概率，相隔 $l\ge1$ 的两层关于**真实边缘积**的密度为
$$
                         K_l(x,z)=\frac{T^l(x,z)}{\omega(x)\omega(z)}.
$$
故
$$
  \boxed{\quad\|K_l\|_{2,\pi\otimes\pi}^2
       =\operatorname{Tr} T^{2l}\le e^{C(1+N/l)^2},
   \qquad
        \|K_l-1\|_{2,\pi\otimes\pi}\le C e^{-c l/N}
                                      \quad(l\ge N).\quad}           \tag{1}
$$
两端各自读到相应层为止的全部半柱并作私有处理，仍有这两项上盖。两侧可先给整层后独立补回。

说明横截面周期的统一性。[热对角及长距谱隙](../operator/return.md#尺度谱隙及自由端投影)的证明逐字可用于周期横截面。其短柱输入只要两端全钉转角曲率在 $l\le N$ 时为 $O((N/l)^2)$。在每端分成边长约 $l/100$ 的片，片的数目为 $O((N/l)^2)$，相应固定比例余量中能嵌入普通原格邻域。按[周期端片](../../continuity/winding.md#全部指数矩与固定端曲率)及[全尺度曲率](../cofinal/bound.md)即得，小 $l$ 用穿面总强度。长柱用分段增钉取 $O(N/l)$，故 $l=\lceil C_0 N\rceil$ 时 $\operatorname{Tr}T^{2l}-1\le1/2$，非首根至多 $e^{-c/N}$。这证明 (1)。下文用到相同的 Hilbert–Schmidt 范数估计 $\|T^l-\omega\otimes\omega\|_{\rm HS}$。

## 相互留有空隙的一列整带

沿纵向取 $m$ 条有界闭区间，相邻真支撑相距至少 $10n$，$1\le n\le N$ 为整数。每区间可读相应的整个周期横截面及私有数，记录为 $X_i$。写 $Q=\bigotimes_i P_{X_i}$，$D=N/n$。无须假设总长与 $N$ 同阶。取 $0\le f\le1$ 为任意联合测试，有
$$
 \begin{aligned}
      P f&\le e^{m v}Q f+C m\exp(CD^2-v),\qquad v\ge1,\\
      Q f&\le C\exp\{C mD^2
               -c D^{-1/2}\min(n,\log(1/P f))^{1/2}\}.               \tag{2}
 \end{aligned}
$$
第一行的加项由真正的二阶核取得。第二行没有先切自由盒所损失的伸缩指数。[全格多段送到真空](../rarity/vacuum.md#多段作为一次非负配对)用自由横截面后还须接回全格，这里直接在同一根柱的平稳边缘积上结束。

具体地，先把每个读数扩大到整段真角及其私有通道。相邻两段端层间的 $K$ 的乘积就是相对于独立段的密度。任何一对上的 $K>e^v$ 在真实联合样本上的概率至多 $\exp(CD^2-v)$，由 (1) 即得。对所有相邻对取并集，得 (2) 首行。

次行对 $m=1$ 平凡。其余情形在各段前后各多留 $n$ 步，段长记为 $l_i\ge2n$，空步记为 $e_i+n$，$e_i\ge n$。用每段两头角 $z_i,w_i$ 作变量，积分参考为各层 Haar 概率积。设
$$
 \begin{aligned}
 V(z,w)&=\prod_i T^{l_i}(z_i,w_i)\ E[f\mid z,w],\\
 G_j(z,w)&=\omega(z_1)\omega(w_m)
                   \prod_{i<m}T^{e_i+j}(w_i,z_{i+1}),\\
                         w(j)&=\langle V,G_j\rangle .
 \end{aligned}
$$
条件均值只用各段自己的桥。$w(n)=P f$，全换成 $\omega\otimes\omega$ 则是 $Q f$。在全部 $z_{i+1}$，$i<m$，各用一次 $T$，其余槽取单位，得到保正、半正定的自伴收缩 $U$，$G_j=U^jG_0$。由 (1)，$\|V\|_2+\|G_0\|_2\le C\exp(CmD^2)$。因此按[一次短隙及插值 (3)](../rarity/vacuum.md#先将空步一次送到长处)，$u=\min(n,\log(1/P f))$ 时
$$
         w(j)\le C\exp(CmD^2-cun/j),\qquad j\ge n .
$$
只须把其起始指数直接用 $u$，因为 $w(n)$ 是同一根柱上的原概率。谱隙使 $|w(j)-Q f|\le C\exp(CmD^2-cj/N)$ 于 $j\ge N$。取 $j=\lceil\sqrt{un N}\rceil$，不足 $N$ 时 (2) 平凡，故得结论。

## 两柱不同

取两份同位置指标的有限字母表 $p,q$，各用自己的柱及真实格距，允许局部极限。两边纵向覆盖大小按共同单位读取，$m,D$ 取共同上盖，$n$ 用两边较小的原格数。对 $t\ge1,\ v\ge1$，
$$
 \boxed{\begin{aligned}
 p\{\log(p/q)>t,&\quad
           \max_i\log(p_i/q_i)\le v\}\\
   &\le C m\exp\{C mD^2+v-c(m\sqrt D)^{-1}\min(n,t)^{1/2}\}.
 \end{aligned}}                                                     \tag{3}
$$
这里 $p_i,q_i$ 是各段自己的真柱边缘。设事件为 $E$。$q(E)\le e^{-t}$，故 $q_\otimes(E)\le C\exp(CmD^2-cD^{-1/2}\min(n,t)^{1/2})$。逐段换律后 $p_\otimes(E)\le e^{mv} q_\otimes(E)$。以 $w=c_1(m\sqrt D)^{-1}\min(n,t)^{1/2}-v$ 在 (2) 首行代替原参数，$c_1$ 取充分小。$w<1$ 时直接放大常数，得到 (3)。两份律可在各自有限字母表上任意逼近，若极限概率严格正，固定阈值留出因子二即可。

(1) 是跨两横截面的真二阶。在全格立方壁上既没有共同转移的幂，也未从 (1) 比较真角密度的倒数。
