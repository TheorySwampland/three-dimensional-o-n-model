# 在内盒中允许许多不同的参考半径

**研究推导，待复核。** 三维最近邻、固定整数 $N\ge3$、偶周期磁化率端点 $\beta_*$ 的平移不变态，先取热力学极限。这里把[带权反射](uniform.md)和[任意固定次增腿](../summable/branch.md)代入[内盒比较](../summable/pivot.md)，允许参考根是许多球壳的混合，比较常数也可缓慢增大。本页仍以一个未证的内盒比较为条件。

## 只在有质量的事件上比较跨向

给定内盒及邻点支在 $Q_a$，$P$ 为盒内概率。记 $U=v_r,\ W=v_s,\ D=W-U$，$s\ge r\ge C a$，均取二进半径。记 $d\pi=A(P,P)d\omega$，$A,B$ 为[净二荷盒缝](../arrival/weight.md#结论)两侧读数。对任一记录事件 $E$，令
$$
          X_r(E)=\int_E B(U,U)\,d\pi,\qquad
          m_{r,s}=\mathcal E(r,s)+r_r ,
$$
其中 $\mathcal E$ 为[单桥通量](prefix.md#结论)，$r_r$ 为[带权反射 (1)](uniform.md#结论)中取 $t=r$ 的费用，包括 $(a/r)^{1/4}$。则
$$
   \boxed{\quad
     \left|\int_E B(U,D)\,d\pi\right|
          \lesssim \sqrt{m_{r,s}}\sqrt{X_r(E)+r_r}.
      \quad}                                                        \tag{1}
$$
因此 $\int_E B(U,W)\,d\pi\lesssim X_r(E)+m_{r,s}$。对任一 $0\le h\le1$ 同样成立，将事件换为筛选、$X_r(E)$ 换成 $\int hB(U,U)\,d\pi$ 即可。对指示公式按 $E_\alpha=\{h>\alpha\}$ 在 $[0,1]$ 上积分，再用 Cauchy 得到这一点。

若 $s\ge C_1 r$，先在 $U$ 和 $v_{C_1r}$ 之间比较，$C_1$ 为固定充分大二的幂。$v_{C_1r}$ 和 $W$ 之间用[局部通量 (6)](../arrival/weight.md#读出盒缝的局部函数)，读数
$L_{\mathbf1_E} z_P^2\bar z_U$
在距原点 $C_1r/2$ 的反射平方由[带权反射 (1)](uniform.md#结论)至多为 $C r^{-1}(X_r(E)+r_r)$。有
$\mathcal E(C_1r,s)\lesssim\mathcal E(r,s)+r_r$，因 $F$ 不增，两个端点的 $E_{C_1r}^2$ 也由 $r_r$ 控制。

剩下 $r$ 至 $C_1 r$ 内任意固定半径比的壳差。按[一枚差窗的费用](iterate.md#一枚差窗的费用)的 $k=2$ 分面论证，把 $U/\sqrt r$ 看作唯一一枚普通反端，差窗除以 $\sqrt r$ 后分到各个有间隙的 Laplace 片上。含内盒的一侧，按[带权反射 (1)](uniform.md#结论)可直接用
$C\sqrt{X_r(E)+r_r}/r$，无论是否还带这一枚普通反端。两枚反端同号，没有内部配对。远环余尾同所引论证，最后的费用是
$$
              C\sqrt{X_r(E)+r_r}\sum_{t\ge r}(r/t)\eta_t^*
                       \lesssim \sqrt{X_r(E)+r_r}\sqrt{r_r}.
$$
这证明 (1)。

## 多尺度参考根

以 $\nu_j$ 记[稀疏比较](../summable/reset.md#合并任意数目的段)中的非负可和列，再加上[带权反射](uniform.md#结论)的双侧几何卷积及所需固定几何常数。这里不将 $(a/r)^{1/4}$ 计入可和列，它随内盒改变。取整数段 $J=[i,j)$，$L_*\ge \log(2+j-i)$，并令
$$
         m=\sum_{l=i}^{j}\nu_l,\qquad m\le C L_*^{-4}.
$$
设 $P$ 支在 $Q_{2^i/1000}$。给 $0<\epsilon<1$，在[任意固定次增腿](../summable/branch.md#结论)中固定足够大的深度和比例 $r/R_0$，允许常数都依赖 $\epsilon$。要求
$$
         2^i\le R_0\le r\le s=2^j,
               \qquad \Lambda\text{ 及其邻点在 }|x|\le R_0/1000
                      \text{ 内}.
$$
内盒 $\Lambda$ 含 $P$ 的支撑。取概率混合
$$
      Q=\sum_{\ell} \alpha_\ell q_\ell,\qquad
      \alpha_\ell\ge0,\quad\sum_\ell\alpha_\ell=1 ,
$$
每个 $q_\ell$ 也是盒内格点概率，有自己的二进半径 $T_\ell\in[2^i,R_0]$，满足
$$
          \operatorname{supp}q_\ell\subset Q_{T_\ell/1000},
                    \qquad\|q_\ell\|_\infty\le C_*T_\ell^{-3} .
$$
$C_*$ 固定。允许混合项个数任意，$P$ 与每一个这样的尺度都相容。则
$$
      \boxed{\quad
       \int A(P,Q)|B(D,D)|\,d\omega
                                      \lesssim_\epsilon m^{1-\epsilon}.
              \quad}                                                \tag{2}
$$

确实先处理单个 $q_\ell$。该增腿结论允许第二根也是任意概率，只另需在 $R_0$ 级选择一枚普通参考窗 $\sigma$，可放在小内球内，不需位于 $\Lambda$。按[小亏损预算 (2)](budget.md#结论)，从 $\log_2R_0$ 处开始，
$$
             S_\sigma(W,W)\lesssim m+L_*^4 m^2\lesssim m .
$$
将固定高度几何常数按需要放宽，故该文 $\gamma\lesssim m$。从 $\log_2 T_\ell$ 处开始，同一预算给出
$$
             S_{q_\ell}(U,U)+S_{q_\ell}(W,W)\lesssim m.
$$
还需带一枚 $P$ 的 $S(P,q_\ell;D,D)$。对 $Z=U,W$ 按[一枚真根的平移平均](../arrival/amplify.md#一枚真根的平移平均)操作，只需将平移的尺度改为 $T_\ell$。具体说，在 $Q_{T_\ell}$ 内共同平移两根，用 $S(P,q_\ell;\cdot,\cdot)$ 的半正定性把壳平移所致的误差平方交给该文的 $b_r$ 或 $b_s$。每一份平移后的 $q_\ell$ 及平移平均后的 $P$ 都受同一个高度 $C T_\ell^{-3}$ 的普通盒窗上控。固定非负 $Z$ 时 $S_Z$ 逐项非负，故所余的平均至多为常数乘两根均取该普通盒窗的平方项。可将平移范围缩小为固定比例 $T_\ell$，或把预算的起始尺度固定推后若干步，使普通盒窗满足该页支撑要求。$r/R_0$ 也预先放宽相应固定倍数。因此
$$
             S(P,q_\ell;U,U)+S(P,q_\ell;W,W)\lesssim m .
$$
负源上的半正定性给 $d=S_{q_\ell}(D,D)+S(P,q_\ell;D,D)\lesssim m$。于是[任意两内根的估计](../summable/branch.md#结论)给 (2) 的单项版，常数不含 $R_0/T_\ell$。按 $\alpha_\ell$ 求和得到原式。

## 允许随段长放大的比较系数

记
$$
     e_K(P,Q;r)=\int (A(P,P)-K A(P,Q))_+ B(U,U)\,d\omega,\qquad K\ge1 .
$$
只要 $\Lambda$ 及邻点同时支在 $Q_a$ 内，$r\ge C a$，就有
$$
      \boxed{\quad
         S_P(D,D)
                 \lesssim_\epsilon K m^{1-\epsilon}
                            +e_K(P,Q;r)+(a/r)^{1/4}.
               \quad}                                               \tag{3}
$$
按[负部的局部比较](../summable/pivot.md#用正端比较控制负部)，取筛选
$h=(A(P,P)-K A(P,Q))_+/A(P,P)$。因 $B(D,D)_-\le 2 B(U,W)$，被 $K A(P,Q)$ 覆盖的部分由 (2) 上控，其余部分由 (1) 的筛选形式至多付
$C[e_K(P,Q;r)+m+(a/r)^{1/4}]$。用 $|V(P,D)|^2\lesssim m$ 即得 (3)。

所以[稀疏比较的充分条件 (1)](../summable/reset.md#假设与结论)可以改为如下版本。固定任意 $0<\delta<1$，取 $\epsilon<\delta/4$，并使用上述固定深度和比例。对每个长段 $J$，在其最前 $\lceil\exp(C\sqrt{L_*})\rceil$ 步以内允许先保留一段作[短段收费](../summable/reset.md#在每段内挑一枚参考窗)，然后让 $r$ 位于余段的起点。只须能选一份上述多尺度窗和内盒，使
$$
            a/r\le L_*^{-12},\qquad
            1\le K\le L_*^{1-\delta},\qquad
                         e_K(P,Q;r)\le C L_*^{-3}.                  \tag{4}
$$
这里 $L_*$ 取原待合并的整段长度加二的对数。确实 $K m^{1-\epsilon}\lesssim L_*^{-3}$，于是 (3) 给余段的相同费用。前段的费用为 $O(L_*m)$，恢复两端的紧支势也只需同层的可和量。原来至多 $C(1+L_*^4 m_{\rm all})$ 段的合并论证不变，仍得到[对数折半费用 (2)](../summable/reset.md#假设与结论)。此处每段末项 $\nu_j$ 可以由预先增大一项的原列计费。尚未由本页证明 (4) 本身。
