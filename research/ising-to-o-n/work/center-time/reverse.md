# 同一真实层出发的两个方向的相对熵

沿用[自耦合](concave.md#真实端点和共同斜率)和[真实边缘的路径变分](../center-kernel/action.md)记号。物理转移 $T$ 按首值归一，$Z=\langle b,T^{2L}b\rangle$。以下对 $-L\le i\le L$ 均置
$$
    a_i=T^{L-i}b/\sqrt Z,\qquad d_i=T^{L+i}b/\sqrt Z,\qquad
    p_i=a_i d_i,\qquad \psi=a_0=d_0 .
$$
于是 $p_{-i}=p_i$ 是第 $i$ 层相对于先验的边缘密度。$V_i=V_T(p_i)$，$2jR_j=V_{T^{2j}}(p_j)=p_j\log(a_j/d_j)$，并约定 $0R_0=0$。为避免与 $a_i$ 混淆，将一步的路径代价写为 $A_j=j R_j-(j-1)R_{j-1}$。令 $H_j=R_j-V_0$，$j\ge1$。这里 $H_j$ 是数。推导待复核。

## 同一对路径的两个相对熵

从第 $j$ 层出发，$j\ge1$。取向内连续走 $k$ 步的真实路径律 $P$ 和向外走 $k$ 步的真实路径律 $Q$，其中 $1\le k\le L-j$。向内路径允许越过中心。记
$$
        D_{\rm c}=D(P\Vert Q)-D(p_{j-k}\Vert p_{j+k}).
$$
这是给定终点后两份路径条件律的相对熵，以第一份终点律平均。则
$$
 \boxed{\qquad
 \begin{aligned}
   D_{\rm c}
        &\ge
          \begin{cases}
           2\displaystyle\sum_{i=j-k+1}^j (A_i-V_0),& k\le j,\\
           2jH_j,& k\ge j,
          \end{cases}\\
   D(Q\Vert P)&\le V_{T^{2j}}(p_{j+k})-2j R_j
                          \le 2j(V_{j+k}-R_j).
 \end{aligned}
 \qquad}                                                            \tag{1}
$$
特别在 $k=1$，$D_{\rm c}\ge2(A_j-V_0)$。对 $k\le j$，因 $A_i\ge R_i$ 且 $R_i$ 不减，末 $k$ 个 $A_i$ 的平均不小于全部 $j$ 个的平均，故第一行也给 $2k H_j$。

**证明。** 给定起点 $x$ 和终点 $y$ 后两条路径中间的桥相同。两份端点密度依次为
$$
              a_j(x)T^k(x,y)d_{j-k}(y),\qquad
              d_j(x)T^k(x,y)a_{j+k}(y).
$$
因而
$$
 \begin{aligned}
     D_{\rm c}&=2jR_j-p_{j-k}\log(a_{j-k}/d_{j+k}),\\
     D(Q\Vert P)&=p_{j+k}\log(a_{j+k}/d_{j-k})-2jR_j .                \tag{2}
 \end{aligned}
$$
由 $T^{2j}a_{j+k}=d_{j-k}$ 及[自耦合检验 (2)](concave.md#联合凸性)，第二行直接给 (1) 对应的界。$V_{T^{2j}}(p)\le2j V_T(p)$ 也可直接把一步自耦合重复 $2j$ 次。

对任意整数 $n\ge0,\ s\ge0,\ n+s\le L$，在真实层上有
$$
 \frac{d_{n+s}(X_n)}{d_n(X_n)}
   =\mathbb E\left[\left.\frac{d_s(X_0)}{\psi(X_0)}\right|X_n\right],
 \qquad
 p_n\log\frac{d_n}{d_{n+s}}\le p_0\log\frac{\psi}{d_s}
                         \le V_{T^s}(p_0)\le s V_0 .                 \tag{3}
$$
$s=0$ 时右端代价取零。第一式用 $X_0,X_n$ 的联合密度 $\psi(x) T^n(x,y)a_n(y)$；第二式用条件 Jensen 及同一自耦合检验。$k\le j$ 时在 (2) 第一行拆出
$p_{j-k}\log(a_{j-k}/d_{j-k})=2(j-k)R_{j-k}$，余项用 (3) 的 $n=j-k,\ s=2k$。$k\ge j$ 时 $a_{j-k}=d_{k-j}$，直接用 $n=k-j,\ s=2j$。这也证明 (1) 下界中每个 $sV_0$ 可换成 $p_0\log(\psi/d_s)$。

## 真实条件倾斜

置 $F_j=\tfrac12\log(d_j/a_j)$。用 $\mathcal J(Z\mid Y)=\mathbb E\log\mathbb E(e^Z\mid Y)-\mathbb E Z$。有
$$
                   D_{\rm c}=\mathcal J(2F_j(X_j)\mid X_{j-k}).      \tag{4}
$$
确实，固定终点后，$Q$ 的条件路径律是对 $P$ 乘以 $e^{2F_j(x)}$ 再归一，直接来自两端密度。这一倍数为二，不能由[单侧变分](../center-plane/contraction.md#只看半柱对数比)中一次的 $\mathcal J$ 上界直接控制。例如在 $2\le j<L,\ k=1$ 时，两份界合起来给
$$
 \mathcal J(F_j(X_j)\mid X_{j-1})\le\Delta_j,\qquad
 \mathcal J(2F_j(X_j)\mid X_{j-1})\ge2(A_j-V_0),
                   \qquad\Delta_j=A_j-R_{j-1}.
$$

## 同时选出一段层距

在三边同阶自由柱的任一中心交换异常子列上，按[一步插入](../center-kernel/action.md#四读出中心插入)及[端部对数配分](../ising-ii/center.md)有
$$
     0<c\le H_1\le H_j\le C\log^2(2L)\quad(1\le j\le\lfloor L/2\rfloor),
             \qquad 0\le V_j-R_j\le2\Delta_j\quad(j\ge2).
$$
这里异常指某个固定受控插入的交换差绝对值有正下界。取 $0<\epsilon\le1$。在 $2\le j\le\lfloor L/6\rfloor$ 中，除掉 $1/j$ 权之和至多 $C\epsilon^{-1}(1+\log\log L)$ 的集合，其余 $j$ 均满足
$$
              V_{3j}-R_j\le C\epsilon H_j .
$$
事实上令 $u_i=\log(H_i/H_{i-1})$，则 $\sum u_i\le C+2\log\log L$。每个 $u_i$ 在 $\sum_j j^{-1}\sum_{i=j+1}^{3j}u_i$ 中的总系数有绝对上界，故可在所述例外集外要求 $H_{3j}/H_j\le e^\epsilon$。又由
$u_{3j}=\log(1+\Delta_{3j}/(3j H_{3j-1}))$，可用相同的例外集估计要求 $\Delta_{3j}\le\epsilon H_{3j-1}$。合并即可。

现在固定 $0<\theta<1$，取上述同一个 $j$，对全部 $\theta j\le k\le2j$ 同时有
$$
 \boxed{\qquad
     D(P\Vert Q)-D(p_{j-k}\Vert p_{j+k})\ge2\theta j H_j,\qquad
     D(Q\Vert P)\le C\epsilon jH_j .
 \qquad}                                                             \tag{5}
$$
第一式用 (1)，第二式只需对 $2j$ 步用 (1) 再投影到 $k$ 步。因此不必在每个长度上另选 $j$。取 $\epsilon=(\log L)^{-\alpha}$，$0<\alpha<1$，则例外集的权之和为 $o(\log L)$。

式 (5) 在同一对实际路径上要求相对熵的两个方向有很大的比例差，且下界已经扣掉终点边缘的差异。它和[与共同参考路径的比较](../center-kernel/window.md)所用方向不同。尽管给定全部外部后单点条件密度比有固定界，逐点使用相对熵链式法则时，两种方向以不同的已读记录律作平均；不能由单点界立刻排除 (5)。
