# 通过真实割边的反向比较与两侧势覆盖

**研究推导，待复核。** 取有限自由零场铁磁 XY，$G$ 为复二点。非负源 $w,h$ 分别放在不交两侧 $D,E$，暂时去掉所有割边后记二点为 $B,C$。令 $\Lambda=(J_{ij})_{i\in D,j\in E}$ 是可用的割边强度。以下下界不付割边总数、真空配分比或两个响应乘积的迹范数。

## 单边导数

在任意当前图上记 $m_i=G(i,w),n_i=G(i,h)$，不必有分区。对每条边 $ij$ 有
$$
  \boxed{\quad
     2\partial_{J_{ij}}G(w,h)
         \ \ge\ \frac{(m_i n_j-m_j n_i)^2}{m_i n_j+m_j n_i}
         \ \ge\ \big(\sqrt{m_i n_j}-\sqrt{m_j n_i}\big)^2 .
  \quad}                                                           \tag{1}
$$
分母为零时取零。确实对点腿 $w=\delta_x,h=\delta_y$，按[两副本定向数](../../switch/identity.md#定向数)，在同一编号边表上写
$$
       p=N_{x+j-i-y},\qquad q=N_{x+i-j-y},\qquad r=N_{x+y-i-j}.
$$
以 $[\,\cdot\,]$ 表该文的正加权。直接微分和两副本公式给
$$
  2\partial_{J_{ij}}G(x,y)=[(p-q)^2],\qquad
              m_i n_j-m_j n_i=[(p-q)r].
$$
又 $[r^2]=\mathbb E z_x z_y\bar z_i\bar z_j\le m_i n_j+m_j n_i$，由复 Wick 界，亦可用三种配对的 $r\le p+q$。将点腿的非负权也放进方括号，Cauchy–Schwarz 给 (1)。同址点无需分离。

## 接合两张图

记
$$
  M=B w,\quad N=C h,\quad X=B(w,w),\quad Y=C(h,h),\qquad
  a=\frac{M^{\mathsf T}\Lambda N}{\sqrt{XY}},\quad
  \sigma=\|B^{1/2}\Lambda C^{1/2}\|_{\rm op}.
$$
只看非零源，$0\le a\le\sigma$。有
$$
 \boxed{\quad
  \frac{G(w,h)}{\sqrt{XY}}\ge
             \frac5{18}\min\{a,(a/\sigma)^{3/2}\}.
       \quad}                                                      \tag{2}
$$
$\sigma=0$ 时右端约定为零。另有一个直接的逐点形式。若
$$
                  B\Lambda N\le M,\qquad C\Lambda^{\mathsf T}M\le N
                            \quad\text{逐项},
$$
则
$$
                 G(w,h)\ge \frac{25}{234}\, M^{\mathsf T}\Lambda N. \tag{3}
$$
在 (2) 或 (3) 中都可先逐边降低 $\Lambda$，再使左端恢复原图。

令 $G_t$ 用割边 $t\Lambda$，$0\le t\le1$，$m=G_t w,\ n=G_t h$。在 $D,E$ 上分别用一次[Simon–Lieb 上界](../../large-charge/schursimon.md#结论)，丢掉该文的扣项且把边系数放到边强的一半，
$$
   m_D\le M+(t/2)B\Lambda m_E,\qquad
   m_E\le(t/2)C\Lambda^{\mathsf T}m_D .
$$
$n$ 满足交换两侧的式子。记 $A_t=m_D^{\mathsf T}\Lambda n_E$，$B_t=n_D^{\mathsf T}\Lambda m_E$。由 Ginibre 和 (1) 逐边加权再用 Cauchy，
$$
       A_t\ge a\sqrt{XY},\qquad
       2\partial_t G_t(w,h)\ge
                \frac{(A_t-B_t)^2}{A_t+B_t}\ge A_t-3B_t.           \tag{4}
$$

若 $t\sigma\le1$，置 $r=t\sigma/2$，迭代两个上界至无穷。所得正级数上界为
$$
 \begin{aligned}
 m_D&\le \widehat m_D
   = B^{1/2}\big(I-(t/2)^2 UU^{\mathsf T}\big)^{-1}B^{1/2} w,
      \qquad U=B^{1/2}\Lambda C^{1/2},\\
 m_E&\le \widehat m_E=(t/2)C\Lambda^{\mathsf T}\widehat m_D.
 \end{aligned}
$$
这里非负性在展开成 $B,C,\Lambda$ 的各项上用，未要求矩阵平方根逐项非负。于是 $\|C^{-1/2}\widehat m_E\|\le r\sqrt X/(1-r^2)$，同理 $\|B^{-1/2}\widehat n_D\|\le r\sqrt Y/(1-r^2)$。故
$$
      B_t\le\widehat n_D^{\mathsf T}\Lambda\widehat m_E
           \le\frac{\sigma r^2}{(1-r^2)^2}\sqrt{XY}
           \le\frac49\, t^2\sigma^3\sqrt{XY}.
$$
在 (4) 从零积至 $\min(1,\sqrt{a/\sigma^3})$ 即得 (2)。

逐点假设下，用两次 Simon–Lieb 代回第一式，$B\Lambda C\Lambda^{\mathsf T}M\le M$。只保留触及本侧正源的连通分量即可迭代。在 $M_i=0$ 的分量中，任何割边都只能接到 $N_j=0$ 的分量，后者反过来亦然，故在那里 $m,n$ 都为零。对 $t\le1$ 由几何级数得 $m_D\le4M/3,\ m_E\le2N/3$，以及 $n_E\le4N/3,\ n_D\le2M/3$。因此 $B_t\le4 A_t/9$，将 (4) 第一项下界用于整个单位区间即得 (3)。

## 由两份势覆盖全部割边

记 $I=\{i:M_i>0\}$，$J=\{j:N_j>0\}$。忽略 $I\times J$ 以外的割边。存在非负表 $p,q$ 分别支在 $I,J$，以及剩余割边集 $\mathcal E_0$，使
$$
 \boxed{\quad
    M^{\mathsf T} p+N^{\mathsf T} q+
             \sum_{ij\in\mathcal E_0}\Lambda_{ij} M_i N_j
        \ \le\ \frac{702}{25}G(w,h).
       \quad}                                                      \tag{5}
$$
每条非剩余割边 $ij$ 至少满足 $Bp(i)\ge M_i$ 或 $Cq(j)\ge N_j$。此处 $Bp(i)$ 表 $(Bp)_i$，$Cq(j)$ 同理。

确实，在 (3) 的逐点限制下，在 $0\le\lambda\le\Lambda$ 中最大化 $M^{\mathsf T}\lambda N$。改用边量 $l_{ij}=M_i N_j\lambda_{ij}$，行和与列和分别记为 $d_i,e_j$，则约束为
$$
    B(d/M)\le M,\qquad C(e/N)\le N,\qquad
    0\le l_{ij}\le\Lambda_{ij} M_i N_j ,
$$
除法在正支撑上逐点取。右侧两张图均用初始的 $B,C$。有限线性规划对偶给非负 $p_0,q_0,u$，使
$$
   (Bp_0)_i/M_i+(Cq_0)_j/N_j+u_{ij}\ge1,\qquad
   M^{\mathsf T} p_0+N^{\mathsf T}q_0+
               \sum\Lambda_{ij}M_iN_j u_{ij}\le 234G(w,h)/25.
$$
取 $p=3p_0,q=3q_0,\mathcal E_0=\{ij:u_{ij}\ge1/3\}$ 即得。

若两张图共享一批点，可先在两张图中分别留独立自旋，副本之间只按同址连边，强度取 $L$。令 $L\to\infty$，对应自旋被识别，内部边能量相加。此时 (5) 只需前两项，可使每个共用点 $i\in I\cap J$ 满足 $(Bp)_i\ge M_i$ 或 $(Cq)_i\ge N_i$。事实上各点有限，$L M_i N_i$ 趋于无穷而右侧有界，最终不再允许剩余边。$p,q$ 在各自正支撑上一致有界，取子列即可。这里两张图可以有不同的边和强度，接合后须按实际相加的边强读 $G$。
