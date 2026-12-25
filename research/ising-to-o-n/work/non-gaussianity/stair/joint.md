# 标签与第二轴频率一起移动

**研究推导，待复核。** 采用[标签频率](phase.md#结论)的支撑条件、原态与记号。以下把该处的估计加强到允许所选频带还依赖真实第二轴频率 $\eta$，同时把所比较的右侧平均放到离开零点的区间。这两点用于不同坐标同时移动的检验。

## 结论

仍记 $G(p)=\sum_j e^{\mathrm i jp}G_j$，各 $G_j$ 支在有限 $y$ 区间 $I_j$，每个 $b\in I_j$ 都满足 $|j-s b|\le D$。不再预先加谱投影。取 $0<r\le1$，$0<\delta<1/4$，整系数 $n,k,m$ 满足
$$
                   r|n-s k|\ge c_0>0 .
$$
记
$$
       E_p=\big\{(\xi,\eta,t):
             |1+e^{\mathrm i(n p+k\eta+m t)}|<\delta\big\},
       \qquad
       A_r=\{|\xi|\vee|\eta|\vee|t|\ge a r\},\qquad a>0.
$$
对任意 Borel 频域 $A$ 用 $P_A$ 表示实际平移的谱投影。则
$$
 \boxed{\quad
     \int_{|p|\le 4r}
         \|P_{E_p\cap A_r}G(p)\|^2\,dp
          \ \le\ C_{D,a,c_0}\delta
                  \int_{r}^{2r}\|G(p)\|^2\,dp .
       \quad}                                                       \tag{1}
$$
$|p|\le4r$ 表示在 $(-\pi,\pi]$ 代表区间内取交。两边的 $dp$ 可同时采用归一化或未归一化积分。任意关于 $\xi,t$ 的公共谱投影都可预先施加到所有 $G_j$。

## 各段的正交分解

先减去各 $G_j$ 的常数项，它们对左侧无贡献。再取 $|\xi|\ge\epsilon>0$ 的公共谱投影，最后令 $\epsilon\downarrow0$。因第一轴混合，此极限在所有中心化读数上为恒等。这个截断仅使[第二轴区间分解](phase.md#按第二轴的区间分解)中有限个单层之和闭，下面的估计均与 $\epsilon$ 无关。

对每个长度 $l\ge1$，把不同区间 $[b,b+l]$ 的正交空间 $\mathcal R_{[b,b+l]}$ 一起看。写 $G_j$ 在其上诸分量的和为
$$
               \sum_b V^b h_{b,j},\qquad
                         h_{b,j}\in\mathcal R_{[0,l]} .
$$
另一种贡献是单层之和，此时取 $h_{b,j}\in\mathcal H_0$。两种情形只要 $h_{b,j}\ne0$ 都有 $b\in I_j$。各个长度的贡献和单层贡献分别取所有 $b\in\mathbb Z$ 的闭线性张成后，在 $U,V,Z$ 下都为约化空间，彼此正交。

在每种贡献中先作第二轴 Fourier 变换。对给定的 $p$，所用向量为
$$
                   H(p,\eta)=\sum_{b,j}
                         e^{\mathrm i(b\eta+jp)}h_{b,j}.
$$
在正长度的区间部分，各 $b$ 的平移正交，故关于 $\eta$ 的密度就是 $\|H(p,\eta)\|^2$。在单层部分，按[转移公式 (2)](phase.md#按第二轴的区间分解)，密度是 $\langle H,P_T(\eta)H\rangle$，$T$ 是第二轴正转移。两式先对各整数步 $V^d$ 作内积，再用 Fourier 唯一性即得。

接着对 $U,Z$，单层部分还加上 $T$，作联合谱分解，写 $\lambda$ 为 $T$ 的谱值。以上两种情形的权各为 $1$ 和 $P_\lambda(\eta)$，其余都是纤维中的 Hilbert 范数。这里可以直接在有限多个向量所生成的可分谱空间中计算。

## 在斜线上比较权

令 $p=r u$，$q=\eta+s p$，则所用向量写作
$$
      H_u(q)=\sum_b e^{\mathrm i b q}h_b(u),\qquad
      h_b(u)=\sum_j e^{\mathrm i(j-s b)r u}h_{b,j}.
$$
各固定联合谱值下，$q$ 是新的圆周变量。给正长度区间取 $M(q)=1$、$m_0=1$。单层取
$$
      M(q)=\frac{1-\lambda^2}
                      {(1-\lambda)^2+|q|_{\mathbb T}^2+r^2},
                  \qquad m_0=1-\lambda^2 .
$$
两种情况都有
$$
                 c\,m_0\le M(q)\le r^{-2}m_0 .                      \tag{2}
$$
记原权为 $W(\eta)$。在 $|u|\le4$ 上，
$$
   M(q)\lesssim W(q-s r u),\qquad
       W(q-s r u)\lesssim_a M(q)
       \quad\text{若 }(\xi,q-s r u,t)\in A_r .                      \tag{3}
$$
确实单层的原分母与 $(1-\lambda)^2+|\eta|_{\mathbb T}^2$ 可比。两角的距离至多 $4r$。在 $A_r$ 上，要么 $|\eta|_{\mathbb T}\ge ar$，要么由[谱锥](../../ward/flux/cone.md#联合谱的下界)有 $1-\lambda\ge c_a r$。这就给出反向比较。正长度区间的两式显然成立。

## 一阶导数和窄频带

固定除了 $q$ 以外的联合谱值。用 $d=\lceil 2D\rceil+2$，记 $Q_b$ 为 $h_b$ 在 $u=0$ 的 $d$ 次 Taylor 多项式。按[有界个频率的近似](phase.md#有界个频率的近似)，现在取插值点于 $[1,2]$，余项另求一次导数，得
$$
  \sup_{|u|\le4}\big(\|h_b(u)-Q_b(u)\|^2+
                    \|h'_b(u)-Q'_b(u)\|^2\big)
           \le C_D r^2\int_1^2\|h_b(v)\|^2\,dv .
$$
这里频率 $j-s b$ 在同一段平移后的整数内，且模至多 $D$。Vandermonde 逆矩阵仍只用 $C_D r^{-d}$，指数余项及其导数在所给区间仍为 $O_D(r^{d+1})$。

用 $Q_u(q)=\sum_b e^{\mathrm i bq}Q_b(u)$。由 (2) 两次配合 Parseval，
$$
 \begin{aligned}
   &\sup_{|u|\le4}
      \int M(q)\big(\|H_u-Q_u\|^2+
                 \|\partial_u(H_u-Q_u)\|^2\big)dq \\
   &\qquad \le C_D m_0\sum_b\int_1^2\|h_b(v)\|^2\,dv
       \le C'_D\int_1^2\!\int M(q)\|H_v(q)\|^2\,dq\,dv .
 \end{aligned}
$$
对 $Q_u$ 本身，视为 $L^2(M\,dq)$ 中取值的有界次数多项式，其在 $[-4,4]$ 上的二阶范数和一阶导数的二阶范数均由 $[1,2]$ 上的二阶范数控制。用上式收回余项，再在每个 $q$ 处对 $u$ 使用一维 Sobolev 不等式，
$$
       \int M(q)\sup_{|u|\le4}\|H_u(q)\|^2\,dq
             \le C_D\int_1^2\!\int M(q)\|H_v(q)\|^2\,dq\,dv .
                                                                    \tag{4}
$$
在 $q,t$ 固定时，$E_p$ 的条件为
$$
      |1+\exp(\mathrm i[(n-s k)r u+k q+m t])|<\delta .
$$
由 $r|n-s k|\ge c_0$，它在 $[-4,4]$ 中所占的长度至多 $C_{c_0}\delta$。用 (3) 第二式和 (4) 对左侧积分，之后用 (3) 第一式收回右侧原权。最后积分其余联合谱值，按正交性相加，再放开第一轴的辅助截断，即得 (1)。
