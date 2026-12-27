# 含任意平方可和误差的稳定矩 Wick 界

**研究推导，待复核。** 这里把[薄层的 Wick 平方和](../fock/layer.md#结论)中控制二点的条件放宽，允许有逐元很大的 Hilbert–Schmidt 误差。用处是在带实或虚纵向场的条件表中，再作一次 Hermite 展开。条件表可以有号。

## 结论

用三维固定有界盒，格点坐标按 $1/R$ 缩放，有限位置集记为 $D$，测度 $d\mu$ 给每个格点质量 $1/n$，$n=R^3$。令
$$
        d(x,y)=R^{-1}+|x-y|_\infty,\qquad
        K(x,y)=d(x,y)^{-\rho},\qquad 3/2<\rho<2.
$$
允许取子集。每点有固定有限份实变量 $S_{x,b}$，用归一的实线性泛函 $\pi$ 计算多项式，$\pi(1)=1$。变量可以先在各点作同一个固定可逆实线性变换。假设在变换后的坐标中，对任意标号 $1,\ldots,k$ 选取 $Z_i=S_{x_i,b_i}$，允许重号位置，有

* $\pi\prod_i(1+t_i Z_i)$ 是实稳定多项式。
* 存在对称非负核 $E$ 使
  $$
    \left|\operatorname{Cov}_\pi(Z_i,Z_j)\right|
      \le C_0\big(K(x_i,x_j)+E(x_i,x_j)\big),\qquad
            \iint E^2\,d\mu\,d\mu\le C_0^2 .
  $$

令 $U$ 为全部原坐标除以 $\sqrt n$ 后的列，$m=\pi U$，$A=\pi[(U-m)(U-m)^\top]$。冒号表示按 $A$ 作 Wick 排序，亦即在矩生成式中乘 $\exp(-z^\top A z/2)$。则对每个整数 $k\ge0$，
$$
 \boxed{\qquad
       \left\|\pi\big[{:}(U-m)^{\otimes k}{:}_A\big]\right\|_{\rm HS}^2
                            \le k! C^k .
         \qquad}                                                    \tag{1}
$$
范数按计数。常数只依赖盒、$\rho,C_0$、坐标数及变换的逆矩阵范数。特别不需要 $A$ 半正定，也不要求余核 $E$ 的每一行都有统一界。

## 换测度

取 $0<\epsilon<\min(3-\rho,6-3\rho)$。记 $L$ 为在 $\mu$ 下以核 $d^{-3+\epsilon}$ 积分的正算子。逐壳求和知它在一次空间的范数一致有界。取足够小的固定 $c>0$，定义
$$
      r^2=(I-cL)^{-1}\left(1+\int E(\cdot,y)^2\,d\mu(y)\right).
$$
于是 $r\ge1$，$\int r^2\,d\mu\le C$，$L r^2\le c^{-1}r^2$，并且 $r(x)^2\ge\int E(x,y)^2d\mu(y)$。改用
$$
       d\nu=r^2 d\mu,\qquad
       H(x,y)=\frac{K(x,y)}{r(x)r(y)},\qquad
       B(x,y)=\frac{E(x,y)}{r(x)r(y)},\qquad
       M(x,y)=\frac{K(x,y)}{r(x)^2}.
$$
$H,B$ 对称，$M$ 允许有向。以下各核的第一变量都是一根箭的起点。

对 $T=H,B,M$ 都有
$$
        \sup_y\int T(x,y)\,d\nu(x)\le C,\qquad
                  \|T\|_{\mathfrak S_3(L^2(\nu))}\le C .
                                                                    \tag{2}
$$
其中 $\mathfrak S_3$ 是奇异值的三次和开三次方。$B$ 的列积分由 $r(y)$ 的定义及 Cauchy 得到，还有 $\iint B^2d\nu d\nu\le C_0^2$。$M$ 的列积分直接约去 $r(x)^2$。$H$ 的列积分用
$$
      \int K(x,y)r(x)\,d\mu(x)
        \le \bigg(\int K(x,y)d\mu(x)\int K(x,y)r(x)^2d\mu(x)\bigg)^{1/2}
        \le C r(y).
$$
最后一步因 $3-\epsilon>\rho$，在固定盒内可用 $L$ 的核支配 $K$。

对 $H,M$ 以乘 $r$ 酉变换到 $L^2(\mu)$，得到 $K$ 和核 $K(x,y)r(y)/r(x)$。按 $s\le d<2s$ 分成二进壳，相应算子记为 $T_s$。两种核都满足
$$
         \|T_s\|_{\rm HS}^2\le C s^{3-2\rho},\qquad
         \|T_s\|_{\rm op}\le C s^{3-\rho-\epsilon}.
$$
前式对第二种核用 $r(x)\ge1$，先积 $x$ 再积 $r(y)^2$。后式对第一种核用行和，对第二种核用 Schur 权 $r$。具体地以 $K_s$ 记壳内核，
$$
      r(x)^{-1}\int K_s(x,y)r(y)^2\,d\mu(y)
                             \le C s^{3-\rho-\epsilon}r(x),
      \qquad
             r(y)\int K_s(x,y)\,d\mu(x)\le C s^{3-\rho}r(y).
$$
于是 $\|T_s\|_{\mathfrak S_3}^3\le\|T_s\|_{\rm op}\|T_s\|_{\rm HS}^2
\le C s^{6-3\rho-\epsilon}$，开三次方后仍可求和，得 (2)。

## 在新测度下消去近对

固定 $k\ge2$，可先在变换后的各色上逐词证明。定义
$$
     Y_i=\frac{Z_i-\pi Z_i}{r(x_i)},\qquad
     C_{ij}=-\pi(Y_iY_j),\qquad N_{ij}=H(x_i,x_j)+B(x_i,x_j)
                   \quad(i\ne j).
$$
则 $P(t)=\pi\prod_i(1+t_iY_i)$ 实稳定。先在倒数变量中取 $\pi\prod_i(v_i+Z_i)$，实系数允许在上、下半平面互换，随后逐个作实平移和正伸缩，再回到原变量即可。由二元实稳定及一次项为零得 $0\le C_{ij}\le C_0 N_{ij}$。在 $\nu^k$ 下积 $Y$ 的 Wick 矩平方正好给 $\mu^k$ 下原表的 Wick 矩平方。

各标号在普通空间距离 $d$ 下选一个最近标号，按固定顺序破同距。互选的两枚组成一块，其余作单点块。置
$$
               L_i=\sum_{j\text{ 与 }i\text{ 不同块}} N_{ij}.
$$
在[稳定式的块谱上界 (1)](../fock/pencil.md#结论)中令 $d_i=\sqrt{L_i}$，有零值时先加正数再取极限。因
$(d_i d_j)^{-1}\le(d_i^{-2}+d_j^{-2})/2$，跨块之和至多 $Ck$。于是全表 Wick 矩平方至多
$$
      C^k \prod_{i\text{ 单点}} L_i
          \prod_{\{a,b\}\text{ 双点块}}
             \left(L_a L_b+N_{ab}(L_a+L_b)\right).                 \tag{3}
$$
这里直接用 $2\sqrt{L_a L_b}\le L_a+L_b$，无需 $L_a,L_b$ 可比。

展开 (3)，每个标号指向另一个标号，付一份 $N_{ij}$，双点块内至多一根箭指向自己的伙伴。对固定的位置表，每个容许的箭头表至多出现一次。二阶 $k=2$ 时 (3) 为零。

## 同时改变二圈的两份权

对展开后每个二圈 $i\leftrightarrow j$，先用 $N_{ij}^2\le2B_{ij}^2+2H_{ij}^2$。第一项原样保留。对第二项，利用
$$
       H_{ij}^2=M(x_i,x_j)M(x_j,x_i).
$$
因 $i,j$ 不是初始互选的一对，存在第三枚标号 $p$，它到其中一端的距离不超过 $d(x_i,x_j)$。故它到任一端的距离都至多 $2d(x_i,x_j)$。依次处理这些二圈，把两端中未被 $p$ 此刻的箭头指向的一端改指 $p$。若该端是 $i$，则
$$
        M(x_i,x_j)M(x_j,x_i)
               \le 2^\rho M(x_i,x_p)M(x_j,x_i).
$$
分母只随箭头起点走。若只改写一份权，直接把 $H_{ij}$ 换成 $H_{ip}$ 会多出无界的 $r(x_p)/r(x_j)$。处理时按固定的二圈顺序及选端规则，新的箭不可能构成二圈，后续步骤也一样。

给定原有 $q$ 个二圈，包括那些保留 $B^2$ 的，箭头表及每圈附带一枚额外标号的总数至多
$$
      \frac{k!}{(k-2q)!\,2^q q!}\,k^{k-2q}\,k^q
                     \le k^k\,\frac{k^q}{2^q q!}.
$$
求和并计入选择 $B^2,H^2$ 的费用，至多 $C^k k!$。这里初始最近标号只用于保证第三枚标号存在。按原箭头表、二圈类别及这批额外标号分别求和后，新箭头只由上述资料决定，故可以去掉所有位置限制。

对最后得到的表，先积所有无入箭的标号，逐次用 (2) 第一式。剩余二圈只有 $B^2$，直接用平方积分。长 $\ell\ge3$ 的圈是各箭头核相乘的迹，按 Schatten Hölder 用 (2) 的三份三阶范数和其余算子范数，至多 $C^\ell$。于是每张表的积分至多 $C^k$。这证明 (1)，因为 $k=0,1$ 直接成立，拼回原坐标及对颜色求和也只付常数的 $k$ 次幂。

特别地，在带格点及颜色的计数坐标中，若协方差能写成逐元至多 $C K(x,y)/n$ 的表加任意 Hilbert–Schmidt 范数至多 $C$ 的表，即满足本页的二点条件。对误差表取每个位置对的颜色块范数再乘 $n$ 即可。
