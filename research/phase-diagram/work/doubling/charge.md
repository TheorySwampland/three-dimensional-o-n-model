# 根点荷数增加时入射副本的余量

研究推导，待复核。有限零场铁磁图，$N\ge3$，写 $J$ 为已含逆温的边强，$\alpha=N/2$，$z_j=X_j+\mathrm iY_j$。给非负端点权 $f$，记 $W=\sum_j f_j z_j$，$G_{ij}$ 为真实点积二点，$\chi_i=\sum_j G_{ij} f_j$。选定根 $i$，设 $\chi_i>0$。令
$$
     u_k=\mathbb E_{\rm Haar}|z_i|^{2k}=\frac{k!}{(\alpha)_k},
   \quad C_k=\frac{\langle z_i^k\overline W^k\rangle}{u_k},
   \quad B_{jk}=\frac{\langle z_i^{k-1} z_j\overline W^k\rangle}{u_k}.
$$
$C_0=1,\ C_1=\chi_i,\ B_{j1}=\chi_j$。由配对，$C_k>0$，可将 $k$ 枚同号标签分别沿正权路径接到 $f$ 的支撑上。给定 $S_i$ 后，由绕该轴的转动对称，
$\langle W^k\mid S_i\rangle=C_k z_i^k$。确实条件张量只含 $S_i$ 与成对缩并，后者与零平方方向相乘都消失。故 $C_k$ 也是固定 $S_i=e_X$ 时的 $W^k$ 均值。

## 逐阶比较

记
$$
   e_0=\sum_j J_{ij}G_{ij},\qquad
   e_k=\frac{\sum_j J_{ij}B_{jk}+(N+2k-2)f_i C_{k-1}}{C_k}
                                 -(N+2k-2)\quad(k\ge1).
$$
则
$$
   \boxed{\qquad e_0\ge e_1\ge e_2\ge\cdots\ge0,\qquad
                           C_{k+1}/C_k\le C_k/C_{k-1} .\qquad}       \tag{1}
$$
在 $f_i=0$ 时，$e_k$ 是带同号 $k$ 荷的图上，点 $i$ 的入射副本数超过 $k$ 的平均值。在 $f_i>0$ 时还要计端点权在 $i$ 选中的次数。

只把根的全部星边和 $f_i$ 乘 $\sqrt t$，改动后的配分为 $Z(t)$，相应读数为 $C_k(t)$。下面先证
$$
            e_k=2\left.\partial_t\log
                       [Z(t) C_k(t)t^{-k/2}]\right|_{t=1}.            \tag{2}
$$
右侧非负。事实上 $Z(t)C_k(t)$ 的展开中，每个阶数的系数由配对非负，根的同号标签不相互配对，故星边数与根处端点次数之和至少为 $k$。$k=0$ 时 (2) 直接成立。

对 $k\ge1$，以 $H_i=\sum_j J_{ij} S_i\cdot S_j$，$\zeta=e_X+\mathrm i e_Y$。在根的球面上用切向量场 $z_i^{k-1}(\zeta-z_i S_i)$ 分部，对应散度是 $-(N+k-2)z_i^k$。从而
$$
 \begin{aligned}
 \frac{\langle H_i z_i^k\overline W^k\rangle}{u_k}
    &=\sum_jJ_{ij}B_{jk}-(N+k-2) C_k\\
    &\quad+k f_i
       \frac{\langle z_i^{k-1}(2-|z_i|^2)\overline W^{k-1}\rangle}{u_k}\\
    &=\sum_jJ_{ij}B_{jk}-(N+k-2) C_k
                          +(N+k-2) f_i C_{k-1}.
 \end{aligned}
$$
末步用条件均值及 $k(2u_{k-1}/u_k-1)=N+k-2$。直接微分 (2) 括号，根处端点的伸缩另给 $k f_i C_{k-1}$，扣幂给 $-k C_k$，代入即证 (2)。

## 只改变一种荷源

固定根沿 $X$，其余图加实场 $\sqrt t\,J_{ij}$。令 $\mathcal Z(p,q)$ 为其余图加两种源 $\sum_{j\ne i}(p_j z_j+q_j\bar z_j)$ 的配分。用总荷平衡，
$$
    Z(t) C_k(t)t^{-k/2}
        = \left.\partial_w^k
           \left[e^{f_i w}
             \mathcal Z\left(
                 (tJ_{ij}/2+w f_j)_{j\ne i},(J_{ij}/2)_{j\ne i}
                       \right)\right]\right|_{w=0}.                 \tag{3}
$$
这是先在实场处加 $w W/\sqrt t$，再把正源乘 $\sqrt t$、反源除以 $\sqrt t$。由[两荷源稳定逼近](../../../ising-to-o-n/work/continuity/cone-source.md#两个独立荷源及定向作用)的平衡形式，固定非负反源，正源是上半平面稳定多项式的极限。也可参照[同号源的逐次插入](../anisotropy/harmonic.md#改变场强的两个界)。因子 $e^{f_i w}$ 用 $(1+f_i w/n)^n$。每次对 $w$ 微分后，$w$ 方向的对数导数随 $t$ 或 $w$ 单独增加而不增。这是同一实稳定二阶符号，允许 $w$ 在零处取值。由此分别得 $e_k-e_{k-1}\le0$ 及 (1) 的第二式。

## 均匀两枚端点标签

在三维最近邻偶周期立方盒取 $f_j=1$。记 $\chi$ 为点积磁化率，$C=C_2$。对[两枚标签的横向二次型](../../../ising-to-o-n/work/phase-diagram/quadratic.md#二两种剪接)的精确系数，有
$$
 \boxed{\qquad
  3\beta\ \le\ \lambda_1\ \le\
     1+3\beta+\frac{N}{2\chi}-\frac{(N+2)\chi}{2C}
                 \ \le\ 1+3\beta-\frac1\chi .
             \qquad}                                                \tag{4}
$$
事实上该系数是
$3\beta\,\langle\bar X^2(X_i X_j-Y_iY_j)\rangle/
  \langle\bar X^2(X_i^2-Y_i^2)\rangle$，其中 $j$ 为固定近邻，$\bar X$ 为整盒均值。按共同转角只保留荷平衡项，得到 $\lambda_1=3\beta B_{j2}/C$。用 $e_2\le e_1$ 及 $C\le\chi^2$ 即得上界。下界是[同一二次型的非零频率比较 (4)](../../../ising-to-o-n/work/phase-diagram/quadratic.md#三正二次型的下界)。此处上界只对两枚端点标签使用，(1) 的 $k$ 是根的同号荷数，未把它当作全盒端点对的数目。

## 实场中的同号荷

给原图加非负场 $h_j X_j$。在图上增加一个外点 $o$，用 $h_j$ 接至 $j$，在扩充图上只取 $f_o=1$。按 $S_o=e_X$ 条件化可知 $C_k=\langle z_i^k\rangle_h$，且 $B_{jk}=\langle z_i^{k-1}z_j\rangle_h$，外点项取 $z_o=1$。这次 $J$ 指原有物理边。例如 $m_i=\langle X_i\rangle_h>0$ 时，(1) 给
$$
 \boxed{\quad
   m_i\left(\sum_j J_{ij}\langle z_i z_j\rangle_h+h_i m_i\right)
     \le\langle z_i^2\rangle_h
                         \left(2m_i+\sum_j J_{ij}m_j+h_i\right).
           \quad}                                                    \tag{5}
$$

在齐次三维偶周期上令 $C_1=M$，场为常数 $h>0$，$j\sim i$。则
$$
 \begin{gathered}
   \frac{h}{2k-2+h/M}\ \le\ \frac{C_k}{C_{k-1}}
                         \ \le\ \frac{6\beta M+h}{N+2k-2},\\
 \boxed{\qquad
        3\beta\le \lambda_h:=
               3\beta\frac{\langle z_i z_j\rangle_h}{C_2}
       \le 1+3\beta-\frac{h(M^2-C_2)}{2M C_2}\le1+3\beta .
             \qquad}                                                \tag{6}
 \end{gathered}
$$
确实 $C_k\le B_{jk}\le M C_{k-1}$。第二个比较用 (3) 中的同号源二阶符号在实际场下逐次插入，作用在 $z_j$ 的均值上。第一个比较用序列 $\langle z_i^l z_j^{k-l}\rangle_h$ 关于 $l$ 对数凹且两端相同。为证对数凹性，先对正荷源在 $i,j$ 分别取 $l-1,k-l-1$ 次导数。所得函数 $P$ 仍有[单侧荷源的对数凹性](../../../ising-to-o-n/work/phase-diagram/charge.md)。故 $\nabla^2P=P(\nabla^2\log P+\nabla\log P\,\nabla\log P^{\mathsf T})$ 至多有一个正特征值。限制到这两处，矩阵元为正，行列式非正即得所需不等式。代入 $0\le e_k\le e_1$ 得第一行，(5) 和 $C_2\le M^2$ 给第二行。送体积极限再撤去正场即有
$3\beta\le d/A\le 1+3\beta$，其中 $d,A$ 是[有序开迹极限](profile.md#结论)中的参数，此句限于有序逆温。
