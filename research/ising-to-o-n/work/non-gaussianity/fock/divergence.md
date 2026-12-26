# 一次空间散度与带实轴的停步

**研究推导，待复核。** 延续[可见旋转流](current.md)。热项有一份空间散度。由此可在中间尺度少付一次距离幂，只余一枚归一磁腿供调号。以下既不假设 W，也不把各距离档的热项当作非负数。

## 一端取散度

在有限图沿用 $A_{ij},L_i,K^X_{ij},q$。若 $i\ne j$ 且 $w_i=0$，有
$$
 \boxed{\quad
       A_{ij}=\tfrac12\sum_k J_{ik}
          \mathbb E\left[L_j\big(
                   K^X_{ij}\partial_j L_k-K^X_{kj}\partial_j L_i\big)\right].
       \quad}                                                        \tag{1}
$$
事实上 $G_j=F_j+w_j X_j$ 满足[局部伴随 (2)](current.md#有限图恒等式)。将它与 $F_i$ 配对时 $\mathbb E X_j F_i=0$。直接对
$F_i=\sum_kJ_{ik}(X_iL_k-X_kL_i)$ 作 $D_j$，得
$$
 \mathbb E F_iF_j=-J_{ij}\mathbb E L_iL_j
         -2\sum_k J_{ik}\mathbb E[
                 L_j(K^X_{ij}\partial_jL_k-K^X_{kj}\partial_jL_i)] .
$$
与该页 (3) 比较即得 (1)。这里不需要单独对 $q$ 的 Beta 密度求导。

## 每枚远腿的价格

现在取该页的三维零场最近邻球面、固定有限 $N\ge3$、周期磁化率端点 $\beta_*$ 及宽二荷纪录。每个 $R$ 先送偶周期热力学极限，涉及条件角图量时右侧上界均指这一顺序下的上极限。磁窗 $w$ 支在 $R e_1$ 周围充分小的固定比例盒内，非负，逐点至多 $C/(R^3\sqrt{g_R})$。取
$$
      a_d=X_d/d^3,\qquad B_d=\max_{l\le d}(l/d)^3 b_l,\qquad
                \theta_d=B_d/a_d,\qquad A=\sqrt{a_R}.
$$
$X_d$ 是复二点的盒和。$\lesssim_*$ 允许任给小幂 $R^\epsilon$，常数可依赖 $\epsilon$。设 $|i|_\infty\le R/3$，$k\sim i$，$8\le r\le |i-j|_\infty<2r\le R/4$。对任一固定正整数 $h$ 和 $m=(h+2)(h+3)$，有
$$
 \boxed{\qquad
    \mathbb E \big[K^X_{ij} L_j\partial_j L_k\big]
      \lesssim_* A^{1+(2h+2)/m}\, a_r^{2-1/m}
                                        \theta_r^{3+2h/m}.
      \qquad}                                                        \tag{2}
$$
交换 $i,k$ 后同样成立，距离可作固定倍数改变。证明使用[逐边磁权及逐处多荷权 (1)](../returnpath/pair.md#结论)。下述参数 $h$ 来自一维对称游走，负端点的位置可以独立选择。以和差比较迭代至停步的做法来自对[热项](current.md#热项的一份三荷)保留两根磁腿时的调号。

### 角图化

在给定 $q$ 后，有
$$
  0\le\partial_jL_k\lesssim
       \sum_{l\sim j}\sum_u w_u
                  \sqrt{q_k q_u q_l/q_j}\, C_q(j+l-k-u).
$$
$C_q$ 表不带半径的角荷平均。确实 $k,u$ 与 $j$ 不同，微分只落在星作用上。用[能量协方差 (1)](../../embedding/energy.md#精确比较)且指定两正荷放在 $j,l$。对每一 $l$，将 $i,k,j,l$ 上 $q$ 提至一，记新表 $q'$。按[四点升半径](current.md#热项的一份三荷)，角分子含 $q_j^{1/2}$，再把 $l$ 移至 $j$、$k$ 移至 $i$，每个 $l$ 的和不超过
$$
                  C\widehat{z_i\bar z_j^2 z_w}_{q'} .
$$
此式用共轭调了方向。$L_j$ 也可由单调性改用 $q'$。$K^X_{ij}$ 保留在原表上。

### 在同一 $j$ 反复添一荷

给定 $q'$。为使下式适用于正负整数，单点 $z^{-a}$ 表 $\bar z^a$。记
$$
  T(t,b,c)=\widehat{z_i z_j^{-t} z_w^b\bar z_w^c}_{q'},\qquad
  b,c\ge0,\qquad b-c=t-1,\qquad L=\widehat{\bar z_j z_w}_{q'} .
$$
起点 $(2,1,0)$。每步将 $t$ 加一并增 $b$，或将 $t$ 减一并增 $c$。由[同一张角图上的和差比较](../continuation/budget/response.md#同一张角图上的递推)，
$$
    T(t,b,c)L
       \le\big[T(t+1,b+1,c)T(t-1,b,c+1)\big]^{1/2}.
$$
这里 $q'_j=1$，窗腿仍在原位相乘。特别不把共轭两腿当作已消失。

各给半概率，在 $t$ 首次到达 $3,-h$ 时停。另在固定步数 $D$ 截断，停时记为 $\tau_D$，$\ell_D=\mathbb E_{\rm walk}\tau_D$。迭代得
$$
        T(2,1,0) L^{\ell_D}
              \le \prod_{\omega}
                  T(t_\omega,b_\omega,c_\omega)^{p_\omega},
$$
乘积按终枝及其概率。$\ell_D\ge1$，故再与 $T(2,1,0)$ 插值把左侧 $L$ 改成一次。每个因子乘 $K^X_{ij}$ 后用 Hölder 取真实振幅平均。对任何固定终枝，
$$
 \begin{aligned}
       \mathbb E K^X_{ij} T(t,b,c)
         &\lesssim_{D,h}
            \langle X_i X_j z_i z_j^{-t} z_w^b\bar z_w^c\rangle\\
         &\lesssim_*
              \begin{cases}
                  a_r^2\theta_r^{1+t}A^{t-1},&t\ge1,\\
                  a_r\theta_r^{1+|t|}A^{1+|t|},&t\le0 .
              \end{cases}                                           \tag{3}
 \end{aligned}
$$
首步同[热项 (4)](current.md#热项的一份三荷)，逐项固定窗标签，只改动四颗星，局部重数控制常数允许依赖 $D,h$。次步把每份物理矩写成非负配对之和。$X_i,X_j$ 只能彼此配对，$z_i$ 在 $t\ge1$ 时还能与 $j$ 上的一根腿配对。所有未在 $i,j$ 间接好的腿都必须去窗。令中间接好 $m_0$ 对，则[逐边估计](../returnpath/pair.md#结论)给 $a_r^{m_0}$，并因两处总次数 $2,1+|t|$ 而得 $\theta_r^{1+|t|}$。每条去窗的边按 $a_R$ 及窗归一，合付 $C A$。两枚窗标签相配可以直接对位置求和，代价有界，因
$\sum_{l\le R,\ {\rm 二进}}l^3 a_l\lesssim X_R$，见[向内增长](../twoplane/regular.md#结论)。用 $A^2\lesssim a_r$ 即得所示最宽松一项。这一计算也适用于起点 $t=2$。

未截断时的期望时长为 $h+2$，停在 $-h$ 的概率为 $1/(h+3)$，由一次、二次鞅或一维差分方程即得。停时尾趋零，截断末层各项的 $t$ 均在固定区间内，所以在允许任意小幂时，可先固定充分大的 $D$，按上述估算再送体积。具体地，(3) 的三个底数及其倒数均有固定多项式上界，故指数误差随 $D$ 趋零即可。极限指数为起点 $1-1/(h+2)$、正终点 $1/(h+3)$、负终点 $1/m$。相乘得 (2)。

## 除去一段距离

令 $\eta$ 是支在 $[1,2]$ 的固定 Lipschitz 函数。对[远磁窗的截断](current.md#远磁窗给一份正底)令
$$
               P_{ij}=\eta(|i-j|_\infty/r)(\psi_i-\psi_j)^2 .
$$
用 (1) 沿 $i,k$ 反向配对。有 $|P_{ij}-P_{kj}|\lesssim r/R^2$，且该差非零时 $i,k,j$ 均与磁窗相隔 $\asymp R$。取 $2r\le R/16$，用 $N\ge3$ 任意固定有限，得
$$
  \boxed{\quad
       \left|\sum_{i\ne j} P_{ij} A_{ij}\right|
           \lesssim_* R r^4
                  A^{1+(2h+2)/m} a_r^{2-1/m}\theta_r^{3+2h/m}.
       \quad}                                                       \tag{4}
$$
和式的绝对值是在求和之后取。事实上 (1) 的两项在交换 $i,k$ 后正好反号，不需要对两项分别假定空间正则性。位置对只有 $O(R^3 r^3)$ 个。靠近支撑的 $i$ 都有 $w_i=0$。固定有界的 $r$ 还可直接用[有界距离](current.md#体窗可碰到待估的点)给 $C_r R(g_R b_R)^{1/3}$。

例如有额外磁上界 $X_l\lesssim_* l^{9/8}$ 于 $1\le l\le R$，则 $h=2$ 时 (4) 至多
$$
               C_* R^{-7/32}r^{11/32}
$$
乘任给小幂。事实上 $A^{13/10}\lesssim_* R^{-39/32}$，$a_r^{39/20}\lesssim_* r^{-117/32}$，$\theta_r\lesssim1$。所以在任一固定 $\delta>0$ 下，$r\le R^{7/11-\delta}$ 的平滑二进档合计趋零。为用二进单位分解，可把 $\eta$ 的支撑统一扩大到 $[1/2,2]$，各式不变。这个例子尚未处理更大的中间距离，也不从二荷的上幂直接推断所用的磁上界。
