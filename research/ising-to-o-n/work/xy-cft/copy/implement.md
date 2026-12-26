# 整楔间的局部光向位移有交织算子

**条件定理，研究推导待复核。** 取[半轴恢复界](loss.md)的 W 和二进压强前缀均值条件。不需要角向群。给两个独立的正间距 $a,b$，置
$$
   D=e^{i(bp-aH)},\quad \mathcal N=D\mathcal M'D^*,\quad
   \pi_g(X\otimes Y)=\alpha_g(X)D YD^*,\quad
   \omega_g(A)=\langle\Omega,\pi_g(A)\Omega\rangle,
       \qquad X\in\mathcal M,\ Y\in\mathcal M' .
$$
$g\ge0$ 时两槽对易，仍在最大 $C^*$ 张量积上读数。记 $d_B$ 为两态在共同表示中的实现向量距离下确界。

## 除掉平均及已有的位移

令 $f\ge0$ 连续，支在长 $w$ 的一段内，$m=\|f\|_\infty$。若 $m\le b/8$，则
$$
 \boxed{\qquad
    \tfrac14\|\omega_f-\omega_0\|^2
       \le d_B(\omega_f,\omega_0)^2
       \le C\,\frac{wm}{b\sqrt{ab}} .\qquad}                         \tag{1}
$$
只要 $f$ 的总变差至多 $b/8$，还可将 $wm$ 换作 $\int f$。这里的两整楔横向无限长，无需把位移近似成紧时空算子。另有收缩
$$
 \boxed{\qquad
         V\in\mathcal N',\qquad W_1\in\mathcal M',\qquad
         V=U_f W_1,\qquad
         1-\Re\langle\Omega,V\Omega\rangle
           \le C\,\frac{wm}{b\sqrt{ab}} .\qquad}                     \tag{2}
$$
有总变差条件时同样可以换成积分。特别 $V X=\alpha_f(X)V$ 于整个右楔。不声称 $V,W_1$ 为酉。作为代价可将右端乘二来上界 $V,V^*,W_1,W_1^*$ 各作用于真空后与真空之差的范数平方。

## 先前的各段只用一半间距

用模推进将 $(a,b)$ 同时改为 $(\sqrt{ab},\sqrt{ab})$。光向剖面及 $b$ 同倍变化，横坐标不变。于是以间距 $(a/2,b/2)$ 用[恢复代价 (1)](loss.md#两整楔的读数)，右端为 $C l/\sqrt{ab}$，其中 $l$ 是相邻试验的横向距离。

暂记 $\rho_t=\omega_{tf}$，$\bar\rho_t=\int_1^\infty \rho_{ts}\,ds/s^2$。取 $0<t\le 3/2$，用剖面 $t f$。不妨设 $m>0$。若 $l=4twm/b$，先前的总位移为
$$
       g(y)=\sum_{j\ge1} t f(y+jl)\le tm(1+w/l)\le b/2.
$$
若 $\operatorname{Var}(f)\le b/8$，可用 $l=4t\int f/b$，因为每个网格段用右端点代替平均值的误差至多是本段变差。仍有 $g\le b/2$。

将试验的第一槽先施 $\alpha_{b/2-g}$，第二槽先施 $\operatorname{Ad}e^{-iaH/2}$。对第一槽有非负剖面故在右楔内，第二槽保持在反楔内。于是两槽前方已有的位移合为常数 $b/2$，在真空配对中移至第二槽正好把两份间距补为 $(a,b)$。恢复后的额外位移 $s t f$ 保留。因此对任一单个自伴元的谱读数作有限连续随机化，记所得概率向量为 $p_\rho$，有
$$
           D(p_{\rho_0}\Vert p_{\bar\rho_t})\le Ct\,q,
       \qquad
           q=\frac{wm}{b\sqrt{ab}}
              \quad\text{或}\quad\frac{\int f}{b\sqrt{ab}} .         \tag{3}
$$
具体地，这里允许任意有限组 $\chi_i(T)\ge0,\ \sum_i\chi_i(T)=1$。在[一步恢复](loss.md#一步的恢复通道)里，用 $T$ 的交换代数的测量相对熵，再作经典随机化即有同一个上界。后续的横移、求和和强星逼近对整张有限表同时进行，故不限于二值。

## 取出确切的位移

对两个概率向量记 $h(p,q)=\|\sqrt p-\sqrt q\|_2$。有 $h^2\le D$ 及 $h^2\le\|p-q\|_1$，前者由 $-2\log r\ge2(1-r)$。令
$$
      d(\rho,\eta)=\sup h(p_\rho,p_\eta),\qquad d(t)=d(\rho_0,\rho_t),
$$
上确界只用上节的有限读数。三角不等式、沿保幺同态的收缩性及平方对态对的联合凸性都是直接的，最后一项由几何平均的凹性。又 $\|\rho-\eta\|\le2d(\rho,\eta)$，因二值读数的总变差至多 $2h$，以及 $\|\rho-\eta\|$ 是二值读数的 $\ell^1$ 距离上确界。由 (3)，$\bar\rho_t\to\rho_0$ 按范数。每份 $\bar\rho_t$ 沿 $\alpha_{rf}\otimes{\rm id}$ 的右平移在 $r=0$ 按范数连续，因为它是用可积密度 $t\,s^{-2}\mathbf1_{s\ge t}$ 对 $\rho_s$ 的平均，试验范数至多一时可直接用两份密度的 $\ell^1$ 积分差。于是 $\rho_0$ 也有同样的连续性，故 $d(t)\to0$。

记 $\lambda=3/2$，把恢复积分限制在 $1\le s\le\lambda$ 并归一得到 $\eta_t$。于是
$$
             \bar\rho_t=(1-1/\lambda)\eta_t
                                   +(1/\lambda)\bar\rho_{\lambda t}.
$$
由 (3) 有 $d(\rho_0,\eta_t)\le C\sqrt{tq}$，$0<t\le1$。为说明相减时的开方，在一个结果上记 $\bar\rho_t,\bar\rho_{\lambda t},\eta_t,\rho_0$ 的概率为 $x,y,z,u$。则
$$
  |\sqrt z-\sqrt u|
       =\frac{|z-u|}{\sqrt z+\sqrt u}
       \le C_\lambda\big(|\sqrt x-\sqrt u|+|\sqrt y-\sqrt u|\big).
$$
当 $y\le4(z+u)$ 时，$x$ 同样有此上界，将 $z-u$ 写成 $x-u,y-u$ 的线性组合即可。若 $y>4(z+u)$，单用第二项已足够。四数全零时直接取零。各结果取 $\ell^2$ 范数得所述估计。

因 $\rho_{\lambda' t}$ 与 $\rho_t$ 是在 $\rho_{(\lambda'-1)t},\rho_0$ 上共同施一次同态，$1\le\lambda'\le3/2$，有
$$
         d(t)\le C\sqrt{tq}+d(\rho_t,\eta_t)
               \le C\sqrt{tq}+\sup_{0\le r\le t/2}d(r).
$$
在 $0\le t\le t_0$ 取上确界，再逐次减半，几何求和及零端连续性给 $d(1)\le C\sqrt q$。这一步避免了把恢复通道的平均直接当作指定的一项。

## 共同表示和收缩交织

给出所用的[态转移概率公式](https://www.physik.uni-leipzig.de/~uhlmann/PDF/Uh83a.pdf#page=2)的简证，以明确不需要因子性。对含幺 $C^*$ 代数 $\mathcal A$ 上两态 $\rho,\eta$，取
$$
            m_0=\inf_{L>0}\frac{\rho(L)+\eta(L^{-1})}2 ,
$$
其中 $L$ 正且可逆。则 $m_0\ge1-d(\rho,\eta)^2/2$。事实上在 $L$ 的谱上以连续非负单位分解将 $L,L^{-1}$ 同时一致逼近为取样值 $\lambda_i,\lambda_i^{-1}$ 的平均。以 $p_i,q_i$ 记两份读数，逐项用 $(\lambda_i p_i+\lambda_i^{-1}q_i)/2\ge\sqrt{p_i q_i}$ 即得。

在矩阵的对角元任意、非对角元只取标量的算子系统上，取对角泛函 $\rho,\eta$，两非对角泛函都取 $m_0$ 倍。该泛函为正。确实对正矩阵且第一对角元为可逆 $L$，非对角元为 $z$ 时，第二对角元至少为 $|z|^2 L^{-1}$，再对 $L/|z|$ 用定义即可。不可逆时先加 $\epsilon$，再取极限。按保范数延拓，在 $M_2(\mathcal A)$ 上得到正泛函。由 GNS 及矩阵单位，可写成同一表示的两个单位向量给出的矩阵泛函，两个向量的内积为 $m_0$。因此 $d_B(\rho,\eta)^2\le 2-2m_0\le d(\rho,\eta)^2$。反向 $\|\rho-\eta\|\le2d_B$ 直接展开。取 $\rho_0,\rho_1$ 得 (1)。

在同一表示内，两个向量的循环子空间分别与 $(\pi_0,\Omega),(\pi_f,\Omega)$ 等同，因为两表示的第二槽都已使真空循环。将前者正交投影到后者，搬回原空间得到收缩 $V$，满足
$$
             V\pi_0(A)=\pi_f(A)V,\qquad
             \langle\Omega,V\Omega\rangle=m_0 .
$$
用第二槽得 $V\in\mathcal N'$，用第一槽得 $U_f^* V\in\mathcal M'$。这证明 (2)。$V$ 仅对指定的两份间距构造，未要求不同间距的选择构成群。
