# 任意强度层次的连通区大分量比较

## 定理

固定顶点数上界 $n$ 和 $c>0$。在有限零场单位球面图上，作用为
$N\sum_{u<v}J_{uv}s_u\cdot s_v$，$J_{uv}\ge0$。设鞍点相关矩阵 $G$ 由
$$
 \operatorname{diag} G=\mathbf1,\qquad
 G\succ0,\qquad (G^{-1})_{uv}=-J_{uv}\quad(u\ne v)
$$
确定，并满足 $G_{uv}\ge c$ 对全部点对成立。对任意两个非自环点对 $e,f$，包括相同、重合一个端点、没有实际耦合的情况，记
$$
       C_{uv}=s_u\cdot s_v,\qquad
       L_{ef}=\partial_{J_f}G_e .
$$
则存在 $N_0,C$，只依赖 $n,c$，使
$$
 \boxed{\quad
    \left|N\operatorname{Cov}(C_e,C_f)-L_{ef}\right|
                                     \le\frac C N L_{ef}
                       \qquad(N\ge N_0).
             \quad}                                                \tag{1}
$$
因此分量数充分大时有两键正关联，严格性由[块路径判据](cubic/cross.md#主项何时为零)确定。实际上整个 $1/N$ 展开逐阶具有同样的一致相对余项。

这里的假设等价于有一棵每条边 $J_{uv}$ 都有固定正下界的生成树，允许改变依赖于 $n,c$ 的常数。向一个方向，在只保留 $u,v$ 的 Schur 补中有效耦合只会增大，所以 $G_{uv}/(1-G_{uv}^2)\ge J_{uv}$，再沿树用 $G_{uw}\ge G_{uv}G_{vw}$。反向，在任何非平凡割 $A,B$ 上有
$$
       G_{A B}=((G^{-1})_{A A})^{-1} J_{A B} G_{B B},\qquad
             0\le ((G^{-1})_{A A})^{-1}\le G_{A A}
$$
逐项成立。故割上有一条边强度至少为 $c/n^2$。结论没有最大强度限制，特别允许最强边形成不相连的若干团，每个团内还有任意多层强度。这里的常数仍依赖 $c$，不能直接用 (1) 处理所有生成树中最弱边都趋零的情形。

## 把指定边留在逆矩阵上

只须在所有 $J_{uv}>0$ 且 $G_{uv}>c/2$ 的开半代数域上证明每个固定阶系数的相对界。半代数性也可直接用 [Cholesky 参数](saddle-jet.md#紧化与固定切空间)中的有理表达式来理解。[逐阶到余项的定理](saddle-jet.md)给出一致相对余项，有限耦合边界由连续性补回。

令 $f=ab$，使用[局部空间](saddle-scale.md)与[半径方程](saddle-radius.md)的全部记号。以下 $s_i$ 改指局部权的平方根，自旋已记为 $t_i$。仍按[逐阶规则](saddle-radius.md#逐阶估计的约定)工作，范数及权固定在求值点。定义
$$
  X_{jl}=\frac{\partial_{k_{ab}}g_{jl}}{r_j r_l},
   \qquad U=Y X Y,\qquad
   A=r_a r_b(e_ae_b^{\mathsf T}+e_be_a^{\mathsf T})
                         -2\operatorname{diag}(r_u^2\partial_u g_{ab}).
$$
$X$ 是先微分再除以当时的 $r_jr_l$，故对角为零。由[半径恒等式 (1)](saddle-radius.md#改变半径)，
$\partial_{k_{ab}}\lambda_i=2\partial_i g_{ab}$。在该恒等式先作边导数再归一化，得
$$
          (\mathcal Q X)_{jl}+2\eta r_j^2\partial_j X_{jl}=(A M)_{jl}.
$$
用 $X=M U M$，消掉 $\partial_j M$ 落在左因子的项，再右乘 $Y$，得到精确递推
$$
        U_{jl}=A_{jl}-2\eta r_j^2
             \big\{(M\partial_j U)_{jl}-(X Y_j)_{jl}\big\}.         \tag{2}
$$
右边 $Y_j=\partial_j Y$。这个式子只须对 $U$ 控制一次自由位置的微分，两个及以上微分可以用迹合并。

要证逐阶有
$$
     |U_{jl}|\lesssim s_j s_l,\qquad
           \|\partial_i U\,e_l\|_{H^*}\lesssim s_i s_l.              \tag{3}
$$
首先 $A$ 自身满足 (3)。事实上 $g_{ab}=r_a r_b$，根、终点 $s_a,s_b$ 一致下有正界，而
$$
 |\kappa_{ja}|+|\kappa_{jb}|\lesssim s_j^2,\qquad
 |\kappa_{ij,a}|+|\kappa_{ij,b}|\lesssim s_i s_j
$$
由[半径表 (5)、(6)](saddle-radius.md#逐阶估计的约定)。对 $r_j^2$ 微分时用 $s_j|\kappa_{ij}|\lesssim s_i$ 即可。

## 第一项用迹

对 (2) 中显含 $\eta$ 的两项，可以使用较低次数的全部 (3)。此时
$|(M\partial_j U)_{jl}|\lesssim s_j s_l$。再求 $\partial_i$，用 $w\in H$ 测试 $j$。两个所得项分别是下列算子的迹，
$$
 h\longmapsto
       w\circ P_i\partial[h]U\,e_l,\qquad
 h\longmapsto
       w\circ M\partial[h]\partial_i U\,e_l .
$$
第一个用 $\partial[h]U\,e_l\in s_l B^*$ 及 $P_i:B^*\to s_i H$；第二个用 $\partial[h]\partial_i U\,e_l\in s_i s_l H^*$。故两者均为 $O(s_i s_l)$。[迹恒等式](saddle-scale.md#对角与迹的两个用法)只取固定维数的迹，未把任一标准基列当作有界 $H$ 方向。系数 $r_j^2$ 可直接并入 $w$，它的 $\partial_i$ 用 $s_j|\kappa_{ij}|\lesssim s_i$。

## 第二项用中心化平方

因 $X=M U M$ 对角为零，令 $m_j=M e_j$，则
$$
           X_{jl}=-\tfrac12(m_j-m_l)^{\mathsf T}U(m_j-m_l).          \tag{4}
$$
故 $X e_j\in C_j$，因为 $s_\alpha m_\alpha\in P$ 且有 (3) 首式。这里及下文，核在正规微分后仍有这些性质，使用乘积法则即可。于是由[半径表 (5)](saddle-radius.md#逐阶估计的约定)，$|(X Y_j)_{jl}|\lesssim s_j s_l$。

取 $w\in H$，只须证明
$$
               \partial_i\sum_j w_j Y_j X e_j\in s_i B^*.            \tag{5}
$$
仍可把 $r_j^2$ 的导数单独按已证的逐点估计处理。定义
$$
 \mathcal B(v,p)=
      \partial[w]Y(vp)-\partial[w v]Y\,p-\partial[w p]Y\,v,
$$
括号内的 $vp$ 表示向量点乘，方向导数只作用在 $Y$ 上。由 $Y_j\mathbf1=0$，对 $v,p$ 分别加任意常数不改变 $\mathcal B$。按 (4)，(5) 中被微分的向量等于
$$
       -\tfrac12\sum_{\alpha,\beta} U_{\alpha\beta}
                                      \mathcal B(m_\alpha,m_\beta).  \tag{6}
$$

### 导数落在系数矩阵上

写 $W=\partial_i U$。有 $W:H\to s_i B^*$，且 $W$ 对称。第一项需要
$$
                      d=\operatorname{diag}(M W M)\in s_i P.
$$
用 $Q$ 的乘积公式，
$$
   (Qd)_j=2(Q M W M)_{jj}-\mathbf1_{j=a}d_a
                  -\sum_l k_{jl}(m_j-m_l)^{\mathsf T}W(m_j-m_l).
$$
首项用 $Q M:B^*\to B^*$ 即有 $O(s_i s_j)$。最后的边差乘 $\sqrt{k_{jl}}$ 后，$H$ 范数有界，因为
$M:H^*\to H$ 且 $k_{jl}(e_j-e_l)^{\mathsf T}T(e_j-e_l)\le1$；其 $B$ 范数至多为 $C s_j$，因为每个 $s_\alpha m_\alpha\in P$。故得断言。于是 $\partial[w]Y\,d$ 确在 $s_i B^*$。

另两项由对称性只看一项。固定 $\beta$，先将 $\sum_\alpha W_{\alpha\beta}m_\alpha$ 合成 $M W e_\beta\in s_i s_\beta H$，再用 $s_\beta m_\beta\in P$。所以
$\partial[w\circ M W e_\beta]Y\,m_\beta$ 在 $s_i B^*$，有限求和即可。

### 导数落在双线性式上

由 (3) 首式，只须取 $v=M y,\ p=M z$，$y,z\in B^*$ 固定，估计
$\partial_i\mathcal B(v,p)$。计算导数时可将 $v,p$ 的值各减去它们在 $i$ 处的值，微分仍用 $P_i y,P_i z$。这由 $\mathcal B$ 对常数不敏感得到。因此把当前值写成
$$
              v=M y-(M y)_i,\qquad p=M z-(M z)_i .
$$
对含正规导数的同一说法，可把中心化写成函数恒等式，所有常数导数仍消失。

$\partial[w]Y(vp)$ 的指定微分中，导数落在 $Y$ 上给
$\partial[w]Y_i(vp)$，由 $Y_i C_i\subset s_i B^*$ 处理。导数落在乘积上，用 $p\,(P_i y),\,v\,(P_i z)\in s_i P$，见[半径逆矩阵估计 (8)](saddle-radius.md#逆矩阵与系数递推)。

对 $\partial[w v]Y\,p$，方向的微分给 $\partial[w\circ P_i y]Y\,p$，因 $P_i y\in s_i H$，结果在 $s_i B^*$。其余两项必须一起计算。令 $h=w v\in I_i$，所得正是
$$
           \partial[h]Y_i\,M z+\partial[h]Y\,P_i z .
$$
常数列部分由 $Y_i\mathbf1=0$ 消去。由[混合微分 (4)](saddle-contact.md#混合微分的目标)，上式在 $s_i B^*$。交换 $v,p$ 后处理最后一项，证明 (5)。

综上 (2) 右侧每个余项均保持 (3)，且下降一次 $\eta$ 次数。归纳从 $U^{[0]}=A^{[0]}$ 开始，不需关于次数的一致常数。

## 收尾

由 (4) 及 $M Q:B\to B$，有
$$
            |X_{jl}|\lesssim \|M(e_j-e_l)\|_B^2
                      \lesssim\|T(e_j-e_l)\|_B^2=\rho_{jl}^2
$$
逐阶成立。$M Q:B\to B$ 是 $Q M:B^*\to B^*$ 的对偶。因 $r_j$ 各阶有界，回到单位球面有
$$
     N\operatorname{Cov}(C_{jl},C_{ab})
       =G_{ja}G_{la}G_{aa}G_{ba}\, r_j r_l X_{jl}.
$$
固定归一化因子 $G_{\bullet a}$ 在从半径模型还原时不作微分。由[电流恒等式 (1)](saddle-current.md#公式)，右侧每一阶系数均为 $O(L_{jl,ab})$。最后应用[逐阶到余项的定理](saddle-jet.md)，得到 (1)。
