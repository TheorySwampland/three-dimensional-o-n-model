# 有序点纵向响应的幂次上界

三维最近邻单位球面铁磁，固定有限整数 $N\ge2$ 和有序逆温度 $\beta$，$m=m_*(\beta)>0$。在[小正场环面 (1)](torus.md)取纵轴 $T$，$V=|\Lambda|$，最短边为 $L$，长宽比有界。令
$$
      M_\Lambda(h)=\mu T_0,\qquad
      \chi_{\parallel,\Lambda}(h)=M'_\Lambda(h)
                       =V^{-1}\operatorname{Var}_\mu\sum_i T_i .
$$
以下为研究证明，待复核。

**结论。** 有 $h_0,\gamma,C>0$，允许依赖 $N,\beta$ 和长宽比上界，使得
$$
 \boxed{\quad
       h\,\chi_{\parallel,\Lambda}(h)\le C h^\gamma
             \qquad(L^{1/2}\le hV,\quad 0<h\le h_0).
       \quad}                                                        \tag{1}
$$
因而对[正场体磁化](../../continuity/warm.md) $M(h)$，
$$
      0\le M(h)-m\le C h^\gamma,\qquad
      0\le h M'(h)\le C h^\gamma.                                    \tag{2}
$$
常数对 $m\downarrow0$ 未作统一控制。[后续电阻论证](goldstone.md)给出了 $\gamma=1/2$ 的体上界，并进一步[确定首项系数](coefficient.md)。

## 一　隐去纵向符号

沿用[两枚条件腿](anchor.md)的 $z_i,r_i,m_i,M_{ij}$。令
$$
             F(z)=\sum_i m_i,\qquad b_i=m_i\partial_{z_i} F .
$$
$\operatorname{Var}_\mu\sum_i T_i-\operatorname{Var}_\mu F$ 是平均条件方差，按[条件符号界 (3)](torus.md)至多 $CV$。条件均值只依赖整张半径表。在有限图它是 $r_i^2$ 等变量的光滑函数，由展开约掉符号后所有半径的次数为偶可知。对 $r_i>0$，
$$
   b_i=c_i z_i,\qquad c_i=-\frac{m_i}{r_i}\partial_{r_i}F,\qquad
   \left\|c_i\right\|_p+
   \left\||b_i|/\sqrt{m_i}\right\|_p\le C_p\quad(1\le p<\infty).       \tag{3}
$$
事实上按单点更新有 $0\le m_i\le(6\beta+h)r_i^2$。只在条件符号律内微分有
$$
 \partial_{r_i}F=\langle\sigma_i\rangle+
      \operatorname{Cov}\left(\sum_j r_j\sigma_j,\,
                  h\sigma_i+\beta\sum_{k\sim i}r_k\sigma_i\sigma_k\right).
$$
后一项绝对值至多 $C\sum_j(C^\sigma_{ij}+\sum_{k\sim i}C^\sigma_{kj})$，用 $\sigma_i+\sigma_k\pm\sigma_i\sigma_k$ 递增及正关联。由 $0\le C^\sigma\le1$ 和指数尾可在任一固定 $L^p$ 中对 $j$ 求和，证明 (3)。

## 二　横向的抵消

记 $K(i,j)=\mu(Y_iY_j)$ 为一个横向分量的二点。对于边长在 $[\ell,2\ell]$ 中的块 $B$，$\ell\le\sqrt L$，有
$$
         \mu\left|\sum_{i\in B} b_i\right|^2
                          \le C |B|^2\ell^{-1/2}.                    \tag{4}
$$
关键是 $c_i$ 只依赖半径，即使它读到整张图，也可条件于除了 $Y$ 符号之外的一切。此时 $c_i,c_j$ 已定，$Y_iY_j$ 的条件期望属于 $[0,1]$，故由 Cauchy 和 (3)，
$$
                      |\mu(b_i\cdot b_j)|\le C\sqrt{K(i,j)} .
$$
对横向块和，非零频率按[周期高斯支配 (5)](torus.md)贡献至多 $C |B|\ell^2$，例如使用该页的散开流。零频率由全图旋转 $h\sum_j K(i,j)=M_\Lambda(h)$ 贡献至多 $|B|^2/(hV)$。因此 $\sum_{i,j\in B} K(i,j)\le C |B|^2/\ell$，再用 Cauchy 得 (4)。

## 三　用边上的项控制块内差

对任一光滑 $\psi(z)$ 写 $w_i=\partial_{z_i}\psi$。由[真实场的单符号投影](../center/ghost.md#有实际场的单符号投影)及[分部和平方恒等式 (4)–(5)](../center/sign.md)，
$$
 \begin{aligned}
    \mu(F\mathcal L\psi)&=\mu\sum_i b_i\cdot w_i,\\
    \|\mathcal L\psi\|_2^2
       &\ge \mu\left[h\sum_i m_i |w_i|^2
                   +\beta\sum_{\langle i,j\rangle}M_{ij}|w_i-w_j|^2\right].
 \end{aligned}                                                       \tag{5}
$$
$\mathcal L$ 的像稠密于零均值空间。只用第一项和 (3) 会损失整个 $1/h$。

将环面铺成上述大小的长方体，取 $\ell=\lfloor h^{-\epsilon}\rfloor$，$\epsilon>0$ 稍后选小。块的好事件为
$$
       \sum_{i\in B}m_i\ge (m/2)|B|,
          \qquad \min_{\langle i,j\rangle\subset B}M_{ij}\ge h^{1/4}.
$$
由[块均值 (2)](torus.md)和[边负矩 (1)](anchor.md)，坏概率至多
$$
                 C e^{-c\ell}+C\ell^3 h^{\eta/4}=:\delta_h .
$$
好块中记 $w_B=(\sum_B m_i w_i)/\sum_B m_i$。常数部分对 $\mu\sum_i b_i\cdot w_i$ 的贡献取绝对值，由 (4)、加权 Cauchy 和 (5) 至多
$$
        C\left(\frac{V}{h\sqrt\ell}\right)^{1/2}\|\mathcal L\psi\|_2 .
$$
这里先对每块用 $|\sum_B b_i|\,|w_B|$，允许事件与 $w_B$ 相关。由 $m_i\le1$ 和好块的总权下界，算术平均改成 $w_B$ 至多改变常数，故
$$
        \sum_{i\in B}|w_i-w_B|^2
           \le C\ell^2\sum_{\langle i,j\rangle\subset B}|w_i-w_j|^2 .
$$
对这部分用 (3)、(5)，贡献至多 $C(V\ell^2 h^{-1/4})^{1/2}\|\mathcal L\psi\|_2$。坏块中用 (5) 的质量项和 (3) 在 $p=4$ 的界，贡献至多 $C(V\sqrt{\delta_h}/h)^{1/2}\|\mathcal L\psi\|_2$。

取像的稠密极限并补回平均条件方差，得到
$$
      h\chi_{\parallel,\Lambda}
             \le C\left(h+\ell^{-1/2}+h^{3/4}\ell^2+\sqrt{\delta_h}\right).
$$
取 $0<\epsilon<\min(1/6,\eta/12)$，则由 $hV\ge\sqrt L$ 得 $\ell\le\sqrt L$ 对充分大尺寸成立，各项均有正幂，证明 (1)。

固定 $0<a<b\le h_0$，先积分 (1)，再取环面极限，由[正场唯一性](../../continuity/face.md)得 $0\le M(b)-M(a)\le C(b^\gamma-a^\gamma)$。取差商并用正场可微性，再送 $a\downarrow0$，得 (2)。这里不需要将局部收敛直接用于全图方差。
