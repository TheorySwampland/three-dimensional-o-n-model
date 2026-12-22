# 纵向磁化率在有序相的平方根阶

取三维最近邻单位球面铁磁，固定任意有限整数 $N\ge2$ 和有序点 $\beta$，$m=m_*(\beta)>0$。齐次场为 $h\sum_i T_i$，$M(h)$ 是[正场体磁化](../../continuity/warm.md)，$M(0+)=m$。以下为研究证明，待复核。

## 结论

存在依赖 $N,\beta$ 的 $c,C,h_0>0$，使得
$$
 \boxed{\qquad
         \frac c{\sqrt h}\le M'(h)\le\frac C{\sqrt h},
        \qquad c\sqrt h\le M(h)-m\le C\sqrt h
                              \qquad (0<h\le h_0).
       \qquad}                                                       \tag{1}
$$
下界由[纵向的下一阶 (4)](../../continuity/next-square.md#三齐次场的下界)。本页证明上界。它把[第一份正幂次](longitudinal.md)提高到同阶，极限系数由[扣除块平方](coefficient.md)进一步确定。

长宽比有界的周期长方体 $\Lambda$，体积 $V$，最短边 $L$。固定任意 $0<\delta\le1/2$，若 $hV\ge L^\delta$，则
$$
      h\chi_{\parallel,\Lambda}(h)
          \le C_\delta\left(\sqrt h+\frac1{hV}\right),
            \qquad \chi_{\parallel,\Lambda}
                         =V^{-1}\operatorname{Var}_\mu\sum_i T_i .    \tag{2}
$$
常数也可依赖长宽比上界。

## 一　分离块常数

沿用[纵向响应 (5)](longitudinal.md#三用边上的项控制块内差)的 $F=\sum_i m_i$，$b_i=m_i\partial_{z_i}F$，$w_i=\partial_{z_i}\psi$。对向量表 $w$ 记
$$
      \mathcal D(w)=h\sum_i m_i|w_i|^2+
                   \beta\sum_{\langle i,j\rangle}M_{ij}|w_i-w_j|^2.
$$
给定振幅，$m_i$ 读一枚腿到场，$M_{ij}$ 读两枚腿分别到场。只需估计
$$
        \mu(F\mathcal L\psi)=\mu\sum_i b_i\cdot w_i,
             \qquad \mu\mathcal D(w)\le\|\mathcal L\psi\|_2^2.        \tag{3}
$$
取 $P$ 严格介于一和 $3/2$，采用[局部电阻 (1)–(2)](resistance.md)的 $D_i,p_i,K$。置
$$
     \ell=\left\lfloor\frac1{64}\min\{h^{-1/2},hV,L\}\right\rfloor,
              \qquad u_i=w_{p_i},\qquad
     \mathcal E_i=\sum_{\langle x,y\rangle\subset Q_K(i)}
                                 M_{xy}|w_x-w_y|^2 .
$$
$\ell$ 与 $\min(h^{-1/2},hV)$ 可比，因为 $V\asymp L^3$。下文尺寸充分大，$\ell\ge1$。铺成各边在 $[\ell,2\ell]$ 内的不交块 $B$。称块为好，若
$$
     m(B):=\sum_B m_i\ge m|B|/2,\qquad D_i\le h^{-10}\quad(i\in B).
$$
坏概率至多 $C e^{-c\ell}+C\ell^3 h^{10P}\le C h^3$。第一项由[块与全图 (4)–(5)](torus.md#二块与全图之差)及条件均值估计，块尺度只需 $\ell\le L/32,\ \ell\le hV$，全图代价 $Ce^{-c hV}$ 即够。$\ell$ 至少是 $h^{-1}$ 的一个正幂乘固定常数，因 $hV\ge L^\delta$。坏块用[力的矩 (1)](force.md)和 (3) 直接得
$$
     \left|\mu\sum_{B\text{ 坏}}\sum_{i\in B} b_i\cdot w_i\right|
                         \le C(Vh^{1/2})^{1/2}\|\mathcal L\psi\|_2 .  \tag{4}
$$
这是把 $b_i/\sqrt{m_i}$ 的四阶矩用在坏事件上。

置 $\sigma=1/2$。由[块抵消 (3)](force.md)，对以下所有边长 $\asymp n\le 2\ell$ 的小块 $C$ 有
$$
                  \|b(C)\|_p\le C_p |C| n^{-\sigma},
                 \qquad b(C)=\sum_{i\in C} b_i .                    \tag{5}
$$

在好块上令 $\lambda_B=b(B)/m(B)$，坏块上置零。有 $\|\lambda_B\|_p\le C_p\ell^{-\sigma}$。好块的常数项由加权 Cauchy 给出
$$
    \left|\mu\sum_B \lambda_B\cdot\sum_{i\in B}m_i w_i\right|
                    \le C(V h^{-1}\ell^{-2\sigma})^{1/2}
                                                   \|\mathcal L\psi\|_2 .
                                                                    \tag{6}
$$
剩下的系数 $f_i=\mathbf1_{\{B\text{ 好}\}}(b_i-m_i\lambda_B)$ 在每个块上和为零，且
$$
       \|f_i/m_i\|_p\le C_p,\qquad
          \|f(C)\|_p\le C_p |C| n^{-\sigma}\qquad(C\subset B),        \tag{7}
$$
对相应的同阶边长小块成立。这里只用 $m_i\le1$ 和 (5)，不要求好事件独立。

## 二　沿各尺度分散零和源

在好块上 $m_i^2|w_i-u_i|^2\le D_i\mathcal E_i$。由[局部电阻尾 (2)](resistance.md)，
$$
        \sup_i\mu\left[D_i^p\mathbf1_{\{D_i\le h^{-10}\}}\right]
                              \le C_p\qquad(1<p<P).
$$
与 (7) 用 Hölder，再在空间和概率上用 Cauchy。因为 $\sum_i\mathcal E_i\le C_K\mathcal D(w)$，
$$
          \left|\mu\sum_i f_i\cdot(w_i-u_i)\right|
                              \le C\sqrt V\|\mathcal L\psi\|_2 .      \tag{8}
$$

在每个块内将各轴等分为两段，遇奇长时长度差一，递归到单点。长度一的轴不再切。每级大块 $C$ 的边长都与同一个 $n$ 可比，$n$ 逐级约减半。子块 $C'$ 至多八个。记 $\overline u_C$ 为算术平均。在块内将 $\sum_i f_i\cdot u_i$ 望远镜展开，各级贡献为
$$
            \sum_{C}\sum_{C'\text{ 为 }C\text{ 的子块}}
                              f(C')\cdot(\overline u_{C'}-\overline u_C).
$$
无最外层项，因为 $f(B)=0$。依次替换三个区间均值，沿每条线用前缀和，即可将两平均之差写为 $C$ 内格边差的线性组合，每个系数至多 $C_* n^{-2}$。所以这一级是 $\sum_{e=ij}g_e\cdot(u_i-u_j)$，边取正向，由 (7) 有
$$
                 \|g_e\|_p\le C_p n^{1-\sigma} .
$$
若所在块坏，则 $g_e=0$。因此可用 $|u_i-u_j|^2\le D_i\mathcal E_i$ 以及与 (8) 相同的 Hölder，得到
$$
   \left|\mu\sum_e g_e\cdot(u_i-u_j)\right|
                    \le C\sqrt V n^{1-\sigma}\|\mathcal L\psi\|_2 .
$$
各级几何求和至多将 $n$ 换成 $\ell$ 并乘常数。这里若直接在最大块用一次 Poincaré，就会损失小块抵消给出的幂次。

## 三　合并

用 (3) 至 (8) 和像的稠密性，再加上由[条件符号尾 (4)](force.md)给出的 $O(V)$ 平均条件方差，得
$$
       h\chi_{\parallel,\Lambda}(h)
           \le C\big(h+\ell^{-2\sigma}+h\ell^{2-2\sigma}\big)
           \le C'\ell^{-2\sigma}.
$$
这证明 (2)。对任意 $0<a<b\le h_0$，将 (2) 积分再令尺寸趋于无穷，得 $M(b)-M(a)\le C\int_a^b h^{-1/2}\,dh$。取差商及撤场极限即得 (1)。

特别地，在[无质量的下一阶磁窗](../../continuity/massless-square.md)中，严格零场沿 $T$ 的纯态满足该文要求的纵向紧性上界。[后续联合极限](scale.md)排除了独立余项，并传递了严格零场的全部混合矩。这些有序点估计未提供当 $m\downarrow0$ 时相同的常数。
