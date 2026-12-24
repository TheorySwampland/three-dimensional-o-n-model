# 两次点积插入的局部方程与空间衰减

研究推导，待复核。三维最近邻单位球面铁磁，$\beta\in\mathcal D_N,\ \beta\le N G_0$，$N$ 充分大。沿用[加权迭代](bootstrap.md)的无限体积零场周期极限。这里用[保留一条远腿的全阶估计](cumulant.md)代替在改动边上作解析插值，因而每个测试都可以在原平移不变态中计算，并使用[三标签平均](average.md)。

## 结论

记 $m=g(a)\ge N^{-20}$，$a\ne0$，$H=\min(\sqrt N,|a|_\infty)$，$L=\log(2N)$。以下 $\langle j\rangle=1+|j|_\infty$。取 $H\ge L^{10}$，置
$$
     r=\lfloor H/L^3\rfloor,\quad d_j=\min(\langle j\rangle,r),
     \quad \phi_j=1/d_j,\quad b=\beta/N.
$$
用 $C_{ij}=s_i\cdot s_j$，定义
$$
 \begin{aligned}
 R_{pq}&=\frac N m\operatorname{Cov}(C_{0a},C_{pq}),&
 D_p&=\mathbf1_{p=0}+b\sum_{l\sim p}R_{pl},\\
 B^{jk}_{pq}&=\frac{N^2}m\kappa(C_{0a},C_{jk},C_{pq}),&
 W_p^{jk}&=b\sum_{l\sim p} B^{jk}_{pl}.
 \end{aligned}
$$
有绝对常数 $c>0$，当所有移动指标 $p,q,j,k\in Q_{cH}$ 时，
$$
 \boxed{\begin{aligned}
  |R_{pq}|&\le C L^{20}(\phi_p+\phi_q),\\
  |D_p|&\le C L^{21}\phi_p^2,\\
  |W_p^{jk}|&\le C L^{22}(\phi_p+\phi_j+\phi_k).
 \end{aligned}}                                                       \tag{1}
$$
下文先得到这些空间界。再代回原点可得[多对数窗口](mass.md)。

## 两次求导

所有下式可先在有限偶环面用普通参数求导，再对各个局部读数取极限。分母 $m$ 在求导中固定不动。写
$$
 \delta=N-6\beta(1-g(\mathbf e_1)),\quad
 A^{jk}_{pq}=N\operatorname{Cov}(C_{jk},C_{pq}),\quad
 \lambda^{jk}_p=b\sum_{l\sim p} A^{jk}_{pl}.
$$
由[点积累积量 (2)](cumulant.md#结论)及 $g(a-j)\le Cm$ 在 $Q_{2c_0 H}$ 中成立，所有 $R,D,B,W,A,\lambda$ 在 $Q_{c_0H}$ 一致有界。$A,\lambda$ 甚至有全局界。以下 $c_0$ 固定充分小，$w_q=g(a-q)/m$。由[局部方程](../../../ising-to-o-n/work/phase-diagram/leg.md#二允许插入长边的局部方程)，也可在[加权迭代式 (2)](bootstrap.md#有限图输入)中直接展开三阶项，
$$
 b\mathcal L_p R_{pq}
    =\mathbf1_{p=0}w_q-D_p g(p-q)
       +\frac{1-\delta-\mathbf1_{p=0}}N R_{pq}
       -\frac1N W_p^{pq}.                                            \tag{2}
$$
此处使用 $p\ne a$。$p=q$ 时两侧仍相等，因为 $R_{pp}=0$，$W_p^{pp}=0$。

将指数另加 $t N C_{jk}$，$j\ne k$。在 $t=0$ 求一次导数，$R$ 变为 $B^{jk}$，按本页定义 $D$ 变为 $W^{jk}$。$\delta_p=N-6\beta+\beta\sum_{l\sim p}g_{pl}$ 变为 $N\lambda^{jk}_p$。对 $W_p^{pq}$ 求导得到 $b$ 乘六项四点积累积量，各带 $N^3/m$，由全阶估计一致有界。于是
$$
 \begin{aligned}
 b\mathcal L_p B^{jk}_{pq}
   ={}&-W_p^{jk}g(p-q)-D_p A^{jk}_{pq}-\lambda^{jk}_p R_{pq}\\
      &+O(\mathbf1_{p=0}+N^{-1})
           +\mathbf1_{p=j}U^{k}_{pq}+\mathbf1_{p=k}U^{j}_{pq},\\
 U^l_{pq}={}& R_{lq}-g(p-l)R_{pq}-g(p-q)R_{pl}-N^{-1}B^{pq}_{pl}.
 \end{aligned}                                                        \tag{3}
$$
第一行以外的两项 $U$ 来自显式附加边，见前引加权迭代的 $U$。由于分母固定，微分前在源项保留 $w_q(t)-w_0(t)g_{pq}(t)$，其中 $w_v(t)=g_{av}(t)/m$。除已经计入 $-D_p A^{jk}_{pq}$ 的一项外，显式 $O(\mathbf1_{p=0})$ 为 $\mathbf1_{p=0}(N\operatorname{Cov}(C_{aq},C_{jk})/m-R_{jk}g(p-q))$，仍一致有界。若 $j=k$ 则相应的 $B,W$ 为零，以下可略去。

## 对角测试的权

取[紧支撑对角测试](../../../ising-to-o-n/work/phase-diagram/diagonal.md)，中心 $z$，半径 $r$，记 $T=T^z$。置 $K(x)=\mathbf1_{|x|_\infty\le 4r}\langle x\rangle^{-2}$。记 $G=(b\mathcal L)^{-1}$，即全格格林核。用到
$$
 \begin{gathered}
 \sum_q T_{pq}G(p-q)=\mathbf1_{p=z},\qquad
       \sum_q |T_{pq}|\le C K(p-z),\\
 \sum_q |T_{pq}|\phi_q\le C K(p-z)\phi_z,\qquad
       \sum_{pq}|T_{pq}|(\phi_p+\phi_q)\le C L,\\
 K*\phi\le C L,\qquad K*\phi^2\le C\phi .                            \tag{4}
 \end{gathered}
$$
这里的 $\phi$ 用一次倒数。第一行见原测试。第二行第一式按[加权测试 (5)](bootstrap.md#两个测试)逐环带求和，改为一次倒数仍可用 Cauchy，因为 $\sum_{|q-z|\le 2s}\phi_q^2\le Cs$ 对 $s\le 2r$ 成立。再用 $K*\phi\le CL$ 控制第一指标，或交换两指标使用同一逐点估计
$$
       |T_{pq}|\le C s^{-4}\langle p-q\rangle^{-1},\qquad
                  s=\max(\langle p-z\rangle,\langle q-z\rangle).
$$
最后两条卷积式直接用三维幂次求和。对于任意对称零对角表 $U$，有
$$
 \left|\sum_{pq}T_{pq}\mathcal L_p U_{pq}\right|
    \le
    \begin{cases}
      C/r,&|U_{pq}|\le1,\\
      C/r^2,&|U_{pq}|\le\phi_p+\phi_q .
    \end{cases}                                                     \tag{5}
$$
第二行在[加权测试 (7)](bootstrap.md#两个测试)的证明中用 $\sum_{p\in Q_{r+1}(z)}\phi_p\le Cr^2$ 即可。

以下用 $\varepsilon=\|g-G\|_\infty\le C L N^{-3/4}$，见[加权迭代的初始估计](bootstrap.md#有限图输入)。先证明全局界
$$
    |\lambda_p^{jk}|\le C\big(r^{-1}
              +\langle p-j\rangle^{-2}+\langle p-k\rangle^{-2}\big).
                                                                      \tag{6}
$$
对 $A^{jk}_{pq}$ 直接写 (2) 的未归一版，同时保留两端，得
$$
 b\mathcal L_p A^{jk}_{pq}
    =-\lambda^{jk}_p g(p-q)+O(\mathbf1_{p=j}+\mathbf1_{p=k}+N^{-1}).
$$
这里所有三阶项只用未归一的 $O(N^{-2})$。用 (4)–(5) 在任意 $z$ 取测试得到
$$
 |\lambda_z^{jk}|
   \le C\left[r^{-1}+K(z-j)+K(z-k)+\varepsilon(K*|\lambda^{jk}|)_z\right].
$$
将 (6) 右侧不含常数的权记为 $\eta$，则 $K*\eta\le C\le Cr\eta$。以 $\eta$ 除后取上确界，原粗界保证此上确界有限，$\varepsilon r=o(1)$ 完成吸收。

还会用
$$
              \sum_{pq}|T_{pq}|\,|\lambda_p^{jk}|(\phi_p+\phi_q)
                                                     \le C L\phi_z . \tag{7}
$$
对 $\phi_q$ 由 (4) 及 $K*\eta\le C$ 直接成立。对 $\phi_p$ 只须另看 $d_p<d_z/4$，此时 $K(p-z)\le C d_z^{-2}$。由 (6) 在 $|p|\lesssim d_z$ 求和得到 $\sum_p |\lambda_p^{jk}|\phi_p\le C(d_z^2/r+L)$，足够。格点位置均采用最大范数。

## 同步迭代

令 $A=L^{20}, B=L^{21}, C_*=L^{22}$。对 $0\le n\le\lceil 6L\rceil$ 定义 $a_n\ge1$ 为以下三式在所有指标都属于 $Q_{c_0 H-6n(r+2)}$ 时的最小共同常数，
$$
 \begin{aligned}
 |R_{pq}|&\le a_n A(\phi_p+\phi_q),\\
 |D_p|&\le a_n B\phi_p^2,\\
 |W_p^{jk}|&\le a_n C_*(\phi_p+\phi_j+\phi_k).
 \end{aligned}                                                       \tag{8}
$$
由粗界有 $a_0\le C N$，末盒仍含 $Q_{c_0 H/2}$。下面证明
$$
                     a_{n+1}\le\max(1,a_n/2).
$$
向内缩小后，用到的测试与求和都在上一步的范围内。

**三点积项。** 以 $T^z$ 对 (3) 求和，$B^{jk}_{pq}$ 的粗界已使左端至多 $C/r$。在右边 $W$ 所乘二点换成 $G$，由 (4) 提取 $W_z^{jk}$。令 $\Phi=\phi_z+\phi_j+\phi_k$。其余项给出
$$
 |W_z^{jk}|\le C\Big[
 r^{-1}+\varepsilon a_n C_*(L+r(\phi_j+\phi_k))
       +a_n B\phi_z+a_n A L\phi_z
       +\phi_z+a_n A\Phi\Big].
$$
这里 $D_p A^{jk}_{pq}$ 用 $K*\phi^2$，$\lambda R$ 用 (7)。对 $p=j$ 的 $U^k$ 项用
$\sum_q|T_{jq}|\le CK(j-z)$ 与 (4) 的 $\phi_q$ 加权版本，且 $K(j-z)\phi_j\le C\phi_z$。在 $p=k$ 同理。除以 $a_n C_*\Phi$ 所得一致为 $o(1)$，用 $\varepsilon Lr=o(1)$。

**对角项。** 以同一测试对 (2) 求和，源项用 $|w_q|\le C$。利用 (4)–(5)，
$$
 |D_z|\le C\left[
       a_n A/r^2+\phi_z^2+\varepsilon a_n B\phi_z
                    +a_n(A+C_*)L/N\right].
$$
在 $N^{-1}$ 项中保留了 $W_p^{pq}$ 里的两个不同位置的权。除以 $a_n B\phi_z^2$ 后仍为 $o(1)$，因为 $r^2/N\le L^{-6}$。

**二点积项。** 令 $d=\min(d_p,d_q)$。若 $d\le 4L^4$，粗界已给下一步。否则取 $s=\lfloor d/L^3\rfloor$，在两个变量上先后用[三标签平均 (1)–(2)](average.md#结论)。平均后的主项至多为 $C L^6/s\le C L^9/d$。为估计其中一次平均的误差，让 $q'$ 为另一点或该点的平均窗内位置。第一个窗内位置 $l$ 不碰原点，$\phi_l+\phi_{q'}\le C/d$，且
$$
   \sum_{l\in Q_s(p)}\frac{g(l-q')}{\langle l-p\rangle}\le C s .
$$
这是由 $g(l-q')\le C/\langle l-q'\rangle$ 及 Cauchy 不等式得到。因此由 (2)，这次平均的误差至多为
$$
              C a_n\left(\frac{B s}{d^2}
                      +\frac{(A+C_*)s^2}{Nd}\right).
$$
另一次相同，因为 $R$ 对称且平均权绝对和有界。主项和误差之和除以 $a_n A/d$ 至多为 $O(L^{-2})$。这就完成了收缩。经过 $\lceil6L\rceil$ 步，(8) 给出 (1)。
