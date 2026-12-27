# 在一个实场方向最强的辅助图上同时检测场路的步数和两端

研究推导，待复核。有限图实配对，实场 $h Z$ 齐次，$h>0$。本页的熵估计独立于[角扭转检验](entropy.md)，容许比较不同的各向同性逆温。还给出沿有序点临界线变动时全部有界衰减测试的传递。

## 一份辅助图

令 $\mathbb R$ 为参考图的归一化实配对律。各轴相互作用为非负对角阵，$Z$ 轴逐边最强。另取一根 $X$，满足 $J_{X,e}=e^{-\sigma_e}J_{Z,e}$，$\sigma_e\ge0$。单点为均匀球面先验。场路是两枚场腿所连的链。对 $|f|,|g|\le1$ 的实顶点表，定义
$$
    W_\sigma(f,g)=\frac12\sum_{\text{无向场路 }\omega:a\leftrightarrow b}
      (f_a g_b+g_a f_b)\exp\left(-\sum_{e\in\omega}\sigma_e\right)
$$
按副本计步，包括零步。$\mathbb Q$ 可以是同一图空间上的另一份概率，令
$$
       F_{\mathbb Q}(f,g)=\frac2{hV}E_{\mathbb Q}W_\sigma(f,g),\quad
       m_{\mathbb Q}=\frac2{hV}E_{\mathbb Q}\#\{\text{无向场路}\},
       \qquad d=V^{-1}\operatorname{Ent}(\mathbb Q\mid\mathbb R).
$$
真实图取同一场 $hZ$ 时，$m_{\mathbb Q}$ 就是被动磁化的空间平均。只需相对熵在**忘色的配对图**上定义，保留颜色或更多记录的相对熵也可作上界。存在绝对常数使
$$
 \boxed{\qquad
      |F_{\mathbb Q}(f,g)-F_{\mathbb R}(f,g)|
            \le C\left[\sqrt{(m_{\mathbb Q}+m_{\mathbb R})d/h}
                                               +d/h\right].
        \qquad}                                                    \tag{1}
$$
特别在两律均为空间齐次时，取正余弦相加，可传递任意格频率的场路两端位移特征函数，同时保留步数上的指数权。

由极化只须证 $f=g$。在参考图上另加 $w h f_i X_i$，记相应配分与原配分的比为 $R(w)$。则逐路求色给
$$
      R(w)=E_{\mathbb R}\prod_{\omega:a\leftrightarrow b}
               (1+w^2 f_a f_b e^{-\sum_{\omega}\sigma_e}).
$$
由[实铁磁图的锥管定理](../../../ising-to-o-n/work/continuity/cone-source.md#实铁磁图)，$|w|<1$ 时无零点。且在 $|w|\le3/4$，
$$
       |R(w)|\le E_{\mathbb R}(1+|w|^2)^{\#\{\text{场路}\}}
          = Z_{\mathbb R}(h\sqrt{1+|w|^2})/Z_{\mathbb R}(h)
                         \le \exp(C V h m_{\mathbb R}).
$$
最后用沿最强实轴的 Lee–Yang 乘积给 $M(t)/t$ 不增，$M$ 为相应场的均值。取 $\log R(0)=0$，由 Borel–Carathéodory 和 Cauchy 估计，实 $|t|\le c$ 时
$$
     \log R(\sqrt t)
          = t E_{\mathbb R} W_\sigma(f,f)
                               + O(t^2 V h m_{\mathbb R}) .
$$
负 $t$ 取虚平方根，此时配对图中的每个因子仍严格正。对这个乘积用熵变分，在 $\mathbb Q$ 下逐项展开对数，误差至多 $C t^2 V h m_{\mathbb Q}$。用 $t$ 的两个符号并在 $|t|\le c$ 优化，即得 (1)。实轴最强条件仅在参考图要求。

## 一个可以变化的测试

取最近邻偶周期，$\kappa\to\beta$，$h\downarrow0$。比较同一实场下各向同性 $\kappa$ 的 $\mathbb Q_0$ 与[易面图](profile.md)的 $\mathbb Q_1$，后者有 $q/h\to v\ge0,\ u/h\to l\ge0$，两个比值有界。先取周期体积趋于无穷。若 $\beta$ 有序且 $6 b_1 v+2a_2 l\le m$，则对每个常数 $C_0<\infty$，
$$
  \boxed{\quad
       \sup_{\substack{|f|,|g|\le1\\0\le\sigma_e\le C_0 h}}
               |F_{\mathbb Q_1}(f,g)-F_{\mathbb Q_0}(f,g)|
                              \longrightarrow0 .
        \quad}                                                     \tag{2}
$$
测试可随体积而变。相同结论允许 $\kappa$ 在两份图上相差 $O(h)$。此处 $F$ 保留 $m_{\mathbb Q}$ 这一质量，若 $\beta$ 无序则由质量趋零亦得 (2)，没有除以可能趋零的磁化。

确实先取 $\mathbb Q_0$ 上各 $X$ 键单独乘 $e^{-\sigma_e}$ 的参考图 $\mathbb R$，其余键不动。令 $L_\sigma=\sum_e \sigma_e n_{X,e}$，其中 $n_{X,e}$ 是实配对图该边的 $X$ 副本数。保留颜色，必要时如[单点势的共同参考](site.md#用半径变量保留共同参考图)另保留各点半径。则
$$
   V^{-1}\operatorname{Ent}(\mathbb Q_i\mid\mathbb R)
      =V^{-1}\operatorname{Ent}(\mathbb Q_i\mid\mathbb Q_0)
            +V^{-1}[E_{\mathbb Q_i}L_\sigma+
                         \log E_{\mathbb Q_0}e^{-L_\sigma}].
$$
首项为 $o(h)$，原因是[同一选向](profile.md#任意固定比例的极限)及[两份实配对的熵](entropy.md#一份未加活动标签的图)，另有 $O(h)$ 共同变温时所有相应的均值之差仍趋于零。第二项的均值从 $\mathbb Q_i$ 换成 $\mathbb Q_0$ 只差 $o(h)$，因为每个副本数均值为该键强乘对应两点且两份图均齐次。

剩下的两项合成中心化副本数的对数矩。为在任意 $\sigma$ 上一致得到 $o(h)$，用副本计数的原自旋式
$$
   \log E_{\mathbb Q_0}e^{-L_\sigma}
       = \log E_{\rm spin,0}
          \exp\left(\kappa\sum_{e=ij}(e^{-\sigma_e}-1)X_iX_j\right).
$$

这里须控制非齐次改动。令 $U_e=-X_iX_j$，$0\le t_e=\kappa(1-e^{-\sigma_e})\le C h$。以 $\mu'$ 记给原自旋律乘 $e^{\sum t_e U_e}$ 后归一的概率。按凸性，对数介于原图与 $\mu'$ 各自的 $\sum t_e E U_e$ 之间。以下证明
$$
                   V^{-1}\sum t_e(E_{\mu'}U_e-E_0 U_e)=o(h).        \tag{3}
$$
左侧非负。将 $\mu'$ 下的自旋与确定性有界表 $(t_e/h)$ **一起**做均匀平移，再取任意两次极限的局部聚点。其自旋边缘为各向同性 $\beta$ 的平移不变 Gibbs 态，给定表后也满足同一 Gibbs 规范，因各点原扰动一致趋于零。按[同温分类](../../../ising-to-o-n/work/continuity/sphere.md#定理)，自旋边缘是方向纯态 $\nu_n$ 的混合，方向 $n$ 由自旋的无限空间平均读出，故是尾变量。在给定表和 $n$ 后仍满足同一 Gibbs 规范，而仅给定 $n$ 时是[全 Gibbs 凸集中的纯态](../../../ising-to-o-n/work/continuity/face.md)，所以再给定表后的条件自旋律几乎处处仍为 $\nu_n$。零磁化时直接用唯一平移不变边缘的纯性。

由于 $b_1\ge0$，有 $\nu_n U_e=\nu_Z U_e-b_1 n_X^2\le\nu_Z U_e$。将此式乘非负表再平均，三方向求和，(3) 除以 $h$ 的上极限至多为零，因原 $\mathbb Q_0$ 选向 $+Z$。这对任意表列成立。结合 $e^{-\sigma_e}-1=-\sigma_e+O(h^2)$ 得所需熵结论，代回 (1) 即证 (2)。

同一论证也适用于三维固定任意 $N\ge3$，只需一根单独测试的横轴。此处没有推断任意非齐次小扰动都选取确定方向。对 (3)，方向混合下每一方向具有同一个单侧界已经足够。
