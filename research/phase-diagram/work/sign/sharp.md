# 全自旋边缘的逐点比较保留横向指数率

**研究推导，待复核。** 取[中层交比](annulus.md)的记号和假设，$\pi$ 是相应唯一 Gibbs 态，$T(i,j)=\pi(X_i X_j)$。这里先允许非齐次有界垂直场。对非空有限 $A,B\subset\mathbb Z^3$，令
$$
 \begin{gathered}
       r=d_\infty(A,B),\qquad
       S_A(w)=\{x:d_\infty(x,A)=w\},\qquad
       S_B(w)=\{y:d_\infty(y,B)=w\},\\
       D(A,B)=
          \left\|\frac{d\pi_{A\cup B}}{d(\pi_A\otimes\pi_B)}-1
          \right\|_\infty.
 \end{gathered}
$$
若整数 $w$ 满足
$$
             C_1 s_L\log(2+w+|A|+|B|)\le w<r/2-1,                  \tag{1}
$$
则
$$
 \boxed{\quad D(A,B)\le
         C\sum_{x\in S_A(w),\,y\in S_B(w)} T(x,y).\quad}            \tag{2}
$$
因而在齐次场或可和零场，写 $m$ 为横向轴质量，有
$$
           D(A,B)\le C |A||B|(1+w)^4 e^{-m(r-2w)}.                \tag{3}
$$
这里常数保留[参考图假设](../response/reach.md#参考图假设)中的范围。只用 (2) 时不需要反射正性。这个界适用于任意自旋构形的两端密度，测试没有被限制在横向分量上。

## 平均的绝对对数

对任意不交有限集 $D,E$ 有
$$
 \boxed{\qquad
 \mathbb E_\pi\left|\log\frac{d\pi_{D\cup E}}{d(\pi_D\otimes\pi_E)}\right|
             \le C\sum_{x\in D,y\in E} T(x,y).
          \qquad}                                                   \tag{4}
$$
这里不必先有指数尾。只需 $\pi$ 是有空轴的普通有限图沿固定格点的局部极限。内边强度取 $\beta$，近点作用有统一上界。先在有限图证明。

将 $D,E$ 分别排成点列。把对数密度比先沿 $D$ 的条件密度展开，再将每项读入 $E$ 的影响逐点展开。所得项是
$$
     \log\frac{p(s_x,s_y\mid s_H)}
                    {p(s_x\mid s_H)p(s_y\mid s_H)} ,
$$
$x\in D,y\in E$，$H$ 是各自排在这两点之前的全部已读点。对每项先取绝对值再平均。按[两点的条件密度 (3)](../../../ising-to-o-n/work/continuity/noisy-path.md#两个点的条件密度)的直线插值，其绝对值至多为
$$
      C\left[\mathbf1_{\{x\sim y\}}+
         \sum_{\substack{u\sim x,\ v\sim y\\u,v\notin H'}}
                   K^\circ_{uv}(s_{H'})\right],
                   \qquad H'=H\cup\{x,y\}.
$$
这里 $K^\circ$ 是给定这些自旋后的实向量标记核，不要求给定后还留空轴。原图有任意垂直场也适用。确实只须改变 $x,y$ 各自入射作用，标记核的每份实削弱配分比也只改变固定倍，见[中间点的逐路比较](bridge.md#条件于中间点)。

按真实记录积分，最后的核只数原图中完全避开 $H'$ 的标记路，故均值至多为 $T(u,v)$。原图有 $X$ 空轴，给定垂直投影后符号二点非负，沿最近邻移动一个端点只变固定倍，见[单点移动](../response/rooted.md#把一处的条件传给所有固定点)。有界垂直场仍给所需的单点振幅下界。因此该项均值至多为 $C T(x,y)$，包括相邻及 $u=v$ 的情形。这证明 (4)。传固定有限窗极限时，各密度在球面先验下有正下界且一致收敛，可直接用给定外邻的有限 Gibbs 核验证。

若 $p$ 为联合密度，$q$ 为乘积密度，则
$$
         \|p-q\|_{\rm TV}
                \le \int_{\{p\ge q\}}p\log(p/q).
$$
因此 (4) 控制总变差时保留 $T$ 的一次方。这里只用平均界，还未取端点的上确界。

## 在两端各留一条缓冲

对固定 $A$ 内构形 $\alpha$，令
$$
    f_\alpha(s_{S_A})=
               \frac{p(\alpha\mid s_{S_A})}{p_A(\alpha)} ,
$$
其中 $S_A=S_A(w)$。对 $B$ 内构形 $\zeta$ 同样定义 $g_\zeta$。由[中层交比 (2)](annulus.md#中层的交比)，(1) 取 $C_1$ 充分大时
$$
                       0\le f_\alpha,\ g_\zeta\le 2 .
$$
说明任意形状也可用。绕 $A$ 的各层改用 $d_\infty(\cdot,A)$ 的距离层。取整数厚度时普通格边跨至多一层，且一张这样的层至多 $C |A|(1+w)^2$ 个点。固定 $A$ 和 $S_A$ 的两份构形后，中层到两面均有 $cw$ 的间距；若有封闭空腔不触另一侧，配分交比中该部分自行消去。其余各层上的小盒、两侧辅助号、同时强场和完整中层的 Hellinger 比较与所引证明相同，只须用 (1) 吸收 $|A|,|B|,w$ 的固定幂。因 $S_A$ 隔开内部和外侧，$p(\alpha\mid s_{S_A})$ 是该有限域内的真实条件密度，再对 $S_A$ 平均就得分母。

两份缓冲互不接触。按 Gibbs 条件独立，
$$
    \frac{p(\alpha,\zeta)}{p_A(\alpha)p_B(\zeta)}-1
          =\int f_\alpha\,g_\zeta\,
               d\big[\pi_{S_A\cup S_B}-\pi_{S_A}\otimes\pi_{S_B}\big].
$$
用 (4) 即得 (2)。在齐次场或可和零场，$T(x,y)\le e^{-m|x-y|_\infty}$，由[轴向正谱](annulus.md#齐次模型的指数率)，计层上点数得到 (3)。

## 任意外自旋下的最坏总变差

现在取齐次场或可和零场。设 $A\subset Q_R$ 含原点，$B=\partial Q_{R+1}$，$r=d_\infty(A,B)$。由 Gibbs 核，给定 $B$ 上任意 $\tau$ 后 $A$ 的律恰为 $\mu^\tau_A$。因此按 (1) 选 $w$ 时，
$$
      \sup_\tau
       \left\|\frac{d\mu^\tau_A}{d\pi_A}-1\right\|_\infty
            \le C |A| (1+R)^2(1+w)^4 e^{-m(r-2w)} .              \tag{5}
$$
对任意 $A_R\ni0$、$A_R\subset Q_{o(R)}$，在固定的温度与场下可以取 $w=O(\log R)$。于是
$$
 \boxed{\quad
      -\lim_{R\to\infty}\frac1R\log
               \sup_{\tau,\tau'}
               \|\mu^\tau_{A_R}-\mu^{\tau'}_{A_R}\|_{\rm TV}
                           =m .
       \quad}                                                       \tag{6}
$$
上界已见 (5)。为证反向，令 $y=(R+1)e_1$，按 $\pi$ 给定 $B$。则
$$
        K(R+1)=\pi(X_0X_y)
                 =\mathbb E_\pi[X_y\,\mu^{s_B}(X_0)]
                 \le \sup_\tau |\mu^\tau(X_0)|.
$$
外界关于 $X$ 的反号给相反均值，$|X_0|\le1$，所以最坏总变差至少为 $K(R+1)$。该下界也说明最坏密度差有同一指数率。若 $A_R=Q_{\lfloor aR\rfloor}$，固定 $0<a<1$，把测试点沿轴移至内盒边界即可在 (6) 右端取得 $(1-a)m$。本页的两组均完整给定；没有对任意第三批已有固定自旋再作相同的逐点比较。
