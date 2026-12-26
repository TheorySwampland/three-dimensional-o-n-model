# 一枚正时间收缩怎样检验所有局部制备

**条件定理，研究推导待复核。** 用[真空磁点的共同向量](../match/packet.md#输入和强收敛的含义)，只在此页先假定固定的互离中性纯单位点核匹配。记观察长度 $R$、真空 $\Omega_R$、时间生成元 $D_R=R H_R^{\rm phys}$ 和有界开集中的代数 $\mathfrak F_R(O)$。真空向量态另写 $\omega_R$。取稠密的共同磁准备 $v^k$ 和相应 $v_R^k$，即用严格分时的有限单位点词，含真空。选成每个有限前缀在极限空间线性独立。$P_R^m$ 是前 $m$ 枚在第 $R$ 份的张成空间的正交投影。

## 两项真空检验

对每个有界盒 $C$，使用以下两个输入。

* **单收缩的磁逼近。** 存在固定 $a_C>0$ 使
    $$
       \lim_{m\to\infty}\limsup_R
       \sup_{\substack{B\in\mathfrak F_R(C)\\\|B\|\le1}}
                \|(1-P_R^m)e^{-a_C D_R}B\Omega_R\|=0 .
                                                                    \tag{1}
    $$
    时间可以依盒改变。
* **有缓冲的两处正测量。** 存在严格较大的固定盒 $C'$，对任意有限组 $X_i\in\mathfrak F_R(C)$、$X_i\ge0$、$\sum_i X_i\le 1$，及 $Y_i\in\mathfrak F_R(C')'$、$0\le Y_i\le1$，有
    $$
       \lim_{\delta\downarrow0}\limsup_R\
         \sup_{\sum_i\omega_R(X_i)\omega_R(Y_i)\le\delta}
                           \sum_i\omega_R(X_iY_i)=0 .               \tag{2}
    $$
    先在内盒作有标签的正测量，再按标签选取外部检验。外部取大盒代数的交换子，不预设等于类空补网。一个充分条件是这类实验中，联合读数相对乘积读数的二值相对熵有统一上界，因 $D(p\|q)\ge p\log(1/q)-\log 2$。不在本页假设有界局部代数的类型。

则对任意固定 $E<\infty$ 和 $C$ 有
$$
 \boxed{\quad
    \lim_{m\to\infty}\limsup_R
        \ \sup_{(B_i)}
                      \sum_i\|(1-P_R^m) B_i\Omega_R\|^2=0 .
 \quad}                                                            \tag{3}
$$
上确界遍历同一 $\mathfrak F_R(C)$ 中有至多可数项的列，
$$
           \sum_i B_i^* B_i\le1,\qquad
                 \sum_i \|D_R^{1/2}B_i\Omega_R\|^2\le E .
$$
未限制标签数、精确电荷和各列的时间导数。

## 用符号随机化代替列

只需证所有有限长度的共同上界，随后对截断取上确界。取独立公平号 $\zeta_i$，写 $T=\sum_i\zeta_i B_i$、$\psi=T\Omega_R$、$\nu_\zeta$ 为 $\psi$ 在 $\mathfrak F_R(C')'$ 上的向量泛函。记 $\mathbb E$ 为符号平均，则
$$
       \mathbb E T^*T\le1,\qquad
       \mathbb E\|\psi\|^4\le3 .
$$
后一式展开后按三个配对上界，每份至多为 $(\sum_i\|B_i\Omega_R\|^2)^2$。对 $M>1$，令 $Y_\zeta$ 为 $\nu_\zeta-M^2\omega_R$ 在外部代数上的 Jordan 正部支撑。于是
$$
   \omega_R(Y_\zeta)\le\|\psi\|^2/M^2,\qquad
   \mathbb E\big[\omega_R(T^*T)\omega_R(Y_\zeta)\big]\le 3/M^2 .
$$
将 $X_\zeta=\Pr(\zeta)T^*T$ 和 $Y_\zeta$ 代入 (2)。两处可交换，所以
$$
 \lim_{M\to\infty}\limsup_R\sup_{(B_i)}
          \mathbb E\,\|(\nu_\zeta-M^2\omega_R)_+\|
       \le \lim_{M\to\infty}\limsup_R\sup_{(B_i)}
                              \mathbb E\,\nu_\zeta(Y_\zeta)=0.       \tag{4}
$$
本步甚至不需能量上界。

按[从 Jordan 正部回到局部收缩](../shell/success.md#回到单一局部收缩)，可取 $L_\zeta\in\mathfrak F_R(C')$ 满足
$$
    \|L_\zeta\|\le M,\qquad
     \|\psi-L_\zeta\Omega_R\|^2
                             \le\|(\nu_\zeta-M^2\omega_R)_+\|.
$$
为明确此处的放缩，写右方正泛函为 $\varpi$，取其循环向量 $\eta$、表示 $\pi$，以 $Y$ 遍历外部。映射
$$
                MY\Omega_R\oplus\pi(Y)\eta\longmapsto Y\psi
$$
由 $\nu_\zeta\le M^2\omega_R+\varpi$ 为收缩。在闭包的正交补上延零仍交织外部作用。限制到第一分量后乘 $M$ 即得 $L_\zeta$，误差由第二分量给出。因此按 (1) 在 $C'$ 使用 $a=a_{C'}$，先令 $m$ 大，再让 $M$ 大，有
$$
 \begin{aligned}
   &\lim_{m\to\infty}\limsup_R \sup_{(B_i)}
                   \sum_i\|(1-P_R^m)e^{-aD_R}B_i\Omega_R\|^2\\
   &\qquad =\lim_{m\to\infty}\limsup_R \sup_{(B_i)}
                  \mathbb E\|(1-P_R^m)e^{-aD_R}\psi\|^2=0.
 \end{aligned}                                                     \tag{5}
$$
这里没有把 $T$ 当作逐样本有统一算子范数的元。

## 撤去正时间

取 $L>1$，$\chi_L\in C_c([0,\infty))$ 在 $[0,L]$ 为一，值在 $[0,1]$。舍去 $(1-\chi_L(D_R))B_i\Omega_R$ 后，所有标签的误差平方和至多 $E/L$。取 $f_L(s)=e^{as}\chi_L(s)$。对每份固定 $m_0$，
$$
          \lim_{m\to\infty}\limsup_R
                 \|(1-P_R^m)f_L(D_R)P_R^{m_0}\|=0 .               \tag{6}
$$
因[时间传播的强传递](../match/packet.md#先用远侧点词作公共核心)使 $f_L(D_R)v_R^k$ 趋于相应磁向量，有限组的 Gram 逆一致有界。先用 (5) 将 $e^{-aD_R}B_i\Omega_R$ 压到足够大的固定 $m_0$，再乘 $f_L(D_R)$，取 (6) 并用所有输入的平方范数和至多一。最后让 $L\to\infty$ 即得 (3)。

在已知 (3) 的场合，取单个 $e^{-aD_R}B\Omega_R$ 也能以局部制备逼近。具体可将 $e^{-a|x|}$ 的 Poisson Fourier 核光滑截断到有限实时间，代价按核的一范数尾控制。按时间作用平均 $B$，扩大盒后仍为收缩，能量由核导数的一范数控制。若 (3) 对所有盒成立，则在 (1) 可任选正时间。
