# 斜面上的每个台阶可以单独读满

**研究推导，待复核。** 在[整格柱的反号间隙](columnword.md#结论)中，可把同一第一坐标的所有格柱合成一份任意函数。使用该页的原态、方向 $v$ 和谱测度 $\rho_f$。

## 结论

给 $|s|\le1/16$ 和整数 $l\ge2$。每个整数 $j$ 至多选一组格点
$$
             (j,m_j+y,z),\qquad |y|< l,\qquad z\in\mathbb Z ,
                            \qquad |j-sm_j|\le 1 .
$$
取 $f$ 为各组读数的闭线性张成中的任一元素，每份读数为该组所有位置的任意二阶函数。则
$$
   \boxed{\quad
       \rho_f\{|1+e^{\mathrm i n v\cdot\xi}|<\delta\}
          \le C\left(\delta+l^4\frac{\log(2n)}n\right)\|f\|_2^2,
             \qquad n\ge2,\quad0<\delta<1/4 .
                        \quad}                                      \tag{1}
$$
常数与 $l$ 及沿第三轴实际使用的长度无关。特别对任意固定 $s\ne0$，可用斜面上每个台阶的整份自旋，取 $l=\lceil1/|s|\rceil+2$ 即可。尚未允许任意两个台阶的联合函数。

## 第一轴的精确谱和第二轴的奇偶谱

先只用有限位置，把每组平移回 $x=0,\ |y|<l$，写 $F$ 为这些中心化读数的任意复线性组合。记 $W(\xi)[F]$ 为[矩阵谱](frequency.md#结论)，$\xi=(u,p,t)$，$r=|\xi|_\infty$。固定第三频率，令
$$
                J(t)[F]=\int W(\pi,p,t)[F]\,dp .
$$
$dp$ 为归一化 Haar 测度。证明下列三式，其中均可同时取任意 $F$，
$$
 \begin{aligned}
       W(u,p,t)[F]&\ge W(\pi,p,t)[F],\\
       W(u,p,t)[F]&\le C l r^{-2} J(t)[F],\\
       |\partial_j W(\xi)[F]|&\le C r^{-1}
                        \big(W(\xi)[F]+l^4 J(t)[F]\big),
                                          \qquad j=1,2 .            \tag{2}
 \end{aligned}
$$

第一轴有[从零步起的 Poisson 表示](columnword.md#两个方向都没有短程修正)，故首式、末式的 $j=1$ 立即成立，且
$$
                   W(u,p,t)[F]\le C r^{-2} W(\pi,p,t)[F].           \tag{3}
$$
对第二轴，令 $F_+,F_-$ 为偶、奇部分。$J$ 在该反射下不变，故 $J[F_+]+J[F_-]=J[F]$。只须控制 $J[F]=1$ 的方向，$J[F]=0$ 时由 (3) 直接消失。

在 $u=\pi$，$W(\pi,p,t)[F]$ 的每个 $p$ 向 Fourier 系数至多一。令 $m=2l$。在时间 $k\ge m$，其系数还至多 $C e^{-c(k-m)}$。确实对 $F_\pm$ 分别用[第二轴的长距离谱 (4)](frequency.md#奇偶两份长距离谱)，各谱在 $k=m$ 的总质量至多 $J[F_\pm]$，交叉谱按 Cauchy，$u=\pi$ 使能量有正下界。若先只对几乎处处的 $u$ 使用分解，可在 $|u|>\pi/2$ 用相同论证，以 $\int W(u,p,t)[F]\,dp$ 代 $J[F]$，再用连续性移到 $\pi$。故
$$
                         W(\pi,p,t)[F]\le C l ,
$$
与 (3) 一起给出 (2) 第二式。

为证剩余导数界，对给定 $u,t$，记第二轴的非负转移谱为 $\nu_\pm$，分解到这两个横频率后省略其参数。利用时间 $m,m+1$ 的协方差差值，
$$
 \begin{aligned}
       \int (1-\lambda)\,d\nu_\pm
          &=\pm\int [\cos(mp)-\cos((m+1)p)]W(u,p,t)[F_\pm]\,dp\\
          &\le C l\int (1-\cos p)\,W(u,p,t)[F_\pm]\,dp\le C l .
 \end{aligned}                                                       \tag{4}
$$
中间用了 $|\sin((2m+1)p/2)|\le(2m+1)|\sin(p/2)|$，末步是 (3)。这里不用依赖第三轴长度的局部方差。

下面列出将 (4) 用于[奇部收回有界项](frequency.md#奇部可全收进有界项)的参数。低转移段 $\lambda<e^{-1/l}$ 总质量 $O(l^2)$，故 $|k|\ge m$ 的这份 Fourier 尾及其一阶导数分别为 $O(l^3),O(l^4)$。高转移段 $\lambda\ge e^{-1/l}$，$\lambda^{-m}\le e^2$，在 $|p|\ge c/l$ 的 Poisson 项按 (4) 至多 $C_c l^3$。该域内 $W(\xi)[F_\pm]$ 本身按 (2) 第二式也至多 $C_c l^3$。分别减掉长距离谱和低转移段后，短程三角多项式在该域有相同上界，选小的固定 $c$ 后由 Bernstein 不等式延至全轴。由于奇部的 Poisson 项前为负号，在 $p=0$ 取值即得
$$
                \int_{\lambda\ge e^{-1/l}}
                        (1-\lambda)^{-1}\,d\nu_-\le C l^3 .
$$
再按同一页 (10) 对交叉谱作 Cauchy，短多项式及交叉项分别付 $O(l^3)$ 及 $O(l^{3/2}\sqrt{U_+})$，其中 $U_+$ 为高转移段偶部的正 Poisson 项。于是 $U_+\lesssim W(\xi)[F]+l^3$。短多项式的导数付 $O(l^4)$，高转移段核微分由谱锥多付 $O(1/r)$，得到 (2) 末式。

## 每层只取一份

写 $f=\sum_j\tau_{(j,m_j,0)}F_j$，
$a(\xi)=\sum_j e^{\mathrm i(ju+m_jp)} F_j$。由 (2) 首式对第一频率作 Parseval，得
$$
             M:=\int\sum_j J(t)[F_j]\,dt\le\|f\|_2^2 .
$$
记 $d=(1,-s,0)$。同一积分还给
$$
   \int J(t)[a(\xi)]\,du=\sum_j J(t)[F_j],\qquad
   \int J(t)[a(\xi+h d)-a(\xi)]\,du
                                   \le h^2\sum_j J(t)[F_j] .
$$
现在照[斜面上的法向移动](oblique.md#法向移动一小段频率)，在 (1) 的频带中取 $0\le h\le1/(4n)$。由 (2) 得
$$
 \begin{aligned}
     W(\xi+hd)[a(\xi+hd)]\ge{}& c W(\xi)[a(\xi)]\\
      &-C l^4(h/r)J(t)[a(\xi)]
       -C l r^{-2}J(t)[a(\xi+hd)-a(\xi)] .
 \end{aligned}
$$
该带有 $r\ge1/n$。用 $r^{-1}\le(|p|\vee n^{-1})^{-1}$，先积 $u$，后积 $p,t$。误差总计至多 $C l^4 M\log(2n)/n$。再以 $h$ 作均匀平均即得 (1)。有限和逼近、均值及闭包同整格柱的证明。
