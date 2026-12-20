# 任意图上平面荷的极点与方差差

## 结论

设 $N\ge2$，在任意有限零场铁磁单位球面图中取非零非负窗口 $U$。测试列 $V$ 是支撑在 $\{U>0\}$ 上的任意实列。仍写 $S_V=\sum_i V_i s_i$。以 $\mathbb E_z$ 表示加场 $\sqrt{2z}\,S_U^1$ 后的期望，$z\ge0$。置
$$
   F(z)=\mathbb E e^{\sqrt{2z}S_U^1},\qquad
   g_V(z)=\frac{\mathbb E_z S_V^1}{\sqrt{2z}},\qquad
   B_V(z)=\frac{\operatorname{Var}_z S_V^2-
                       \operatorname{Var}_z S_V^1}{2z}.
$$
上标一、二为两个不同分量；在 $z=0$ 取连续延拓。$B_V$ 是关于 $V$ 的二次型。

**定理。** 存在正数 $r_j$、实线性泛函 $a_j$ 和半正定矩阵值测度 $\mathcal M$，使
$$
 \begin{gathered}
   \sum_j r_j^{-1}<\infty,\quad F(z)=\prod_j(1+z/r_j),\qquad
          g_V(z)=\sum_j \frac{a_j(V)}{z+r_j},\\
   \min_{U_i>0}\frac{V_i}{U_i}\le a_j(V)
                \le \max_{U_i>0}\frac{V_i}{U_i},\qquad a_j(U)=1,\\
   \boxed{\quad
     B_V(z)=\sum_j\frac{a_j(V)^2}{(z+r_j)^2}
            +\int_0^\infty\frac{d\mathcal M[V](s)}{(z+s)^2}.
   \quad}                                                            \tag{1}
 \end{gathered}
$$
根按重数列入，重根采用相同的 $a_j$。测度支撑在 $[\min_j r_j,\infty)$，$s^{-2}$ 对其迹可积，且 $\mathcal M[U]=0$。特别地 (1) 的余项及其任意阶导数按完全单调的符号控制。这里只用实稳定性及双曲多项式的根和，无需图有层次构造。

[逐极点迹方差下界](pole-energy.md#结论)与 (1) 共享同一个平方和。两式左侧不同，(1) 不直接推出一般图的迹方差结论。

## 平面荷与普通实稳定性

置 $Z_i=(s_i^1+\mathrm i s_i^2)/\sqrt2$，$\bar Z_i$ 为共轭。令
$$
       P(p)=\mathbb E\exp(p\cdot Z+U\cdot\bar Z).
$$
只在窗口支撑上设变量，其余外场为零。由[两种独立荷源的无零性与逼近](../../continuity/cone-source.md#两个独立荷源及定向作用)，$P$ 可由实稳定、系数非负的实多项式在复紧集上一致逼近。为说明半平面约定，逼近的每个单项式两组荷总次数相同，故先将 $p$ 乘 $-\mathrm i$，第二组源乘 $\mathrm i$，值不变。此时 $p$ 在上半平面给出第一组右半平面，第二组由右半平面趋于边界。零场变量也可由内部趋于边界。所得多项式若不恒零则仍稳定，常数项由极限为一保证充分靠后的近似非零。可将常数项归一化到一。

同样的荷平衡给
$$
  P(zU)=F(z),\qquad
  \partial_V\log P(zU)=g_V(z),\qquad
  -\partial_V^2\log P(zU)=B_V(z).                                     \tag{2}
$$
事实上把第一组源除以 $\sqrt z$、第二组乘 $\sqrt z$，得到实场 $\sqrt{2z}\,S_U^1$。一次源微分插入 $Z_V/\sqrt z$，二次对数微分给其双线性方差。场下第二分量的反射对称消去混合项，得到 (2)。

## 有限多项式

本节暂以 $P$ 表示一个非负系数的实稳定多项式，$P(0)=1$，次数 $L\ge1$。因 $U$ 在变量集合上严格正，$P(zU+tV)$ 对 $z$ 的首项系数 $c$ 严格正，与 $t$ 无关。对实 $t$ 写
$$
          P(zU+tV)=c\prod_{j=1}^L(z+r_j(t)),
                  \qquad r_1(t)\le\cdots\le r_L(t).
$$
稳定性保证这些根参数全实，且 $r_j(0)>0$。

**根和的凹性。** 对每个 $k$，最小 $k$ 个 $r_j(t)$ 的和凹。为证，引入齐次化
$$
            w^L P((zU+tV)/w).
$$
它关于 $z$ 方向双曲，$w=0$ 由首项及连续性处理。记根参数为 $r_j(t,w)$。再造多项式
$$
            Q(z,t,w)=\prod_{|I|=k}
                      \left(z+\sum_{j\in I}r_j(t,w)\right).
$$
对称多项式原理保证这是齐次多项式，显然仍沿 $z$ 方向双曲。其含 $(1,0,0)$ 的非零连通分支正是
$z>-\sum_{j\le k}r_j(t,w)$。该分支为凸锥。确实，由[双曲方向沿分支移动](../../continuity/cone-heat.md#三个实根事实)，分支内任一点 $b$ 都是双曲方向。任一点 $a$ 沿分支从 $b$ 移到其位置时，$Q(a+\lambda b)$ 的全部实根从 $-1$ 出发，不能穿过零且最高项不变，所以 $\lambda\ge0$ 时始终不为零。故 $a+b$ 仍在分支内，再用正比例不变性即得凸性。限制 $w=1$ 得到所述凹性。

## 重根与二阶余项

将 $t=0$ 时参数相同的根合成簇 $I_\ell$，其参数依次为 $R_1<\cdots<R_M$，重数 $m_\ell$。置
$$
  S_\ell(t)=\sum_{j\in I_\ell}r_j(t),\qquad
  T_\ell(t)=\sum_{j\in I_\ell}(r_j(t)-R_\ell)^2 .
$$
这些函数在零附近解析，由分离各簇的小圆上的对数导数积分即可得出。这也说明 $S_\ell'(0)$ 依赖 $V$ 线性，$S_\ell''(0),T_\ell''(0)$ 为二次型。因 $T_\ell\ge0,\ T_\ell(0)=0$，各根的移动为 $O(|t|)$。于是对 $\log P(zU+tV)$ 展开至二阶有
$$
 \begin{aligned}
   \partial_V\log P(zU)
       &=\sum_\ell \frac{S_\ell'(0)}{z+R_\ell},\\
   -\partial_V^2\log P(zU)
       &=\sum_\ell\frac{T_\ell''(0)/2}{(z+R_\ell)^2}
                     -\sum_\ell\frac{S_\ell''(0)}{z+R_\ell} .
 \end{aligned}                                                        \tag{3}
$$
令每簇各 $a_j(V)=S_\ell'(0)/m_\ell$。对 $V\ge0$，对数导数 $\partial_V\log P(zU)$ 在 $\operatorname{Im}z>0$ 时虚部非正。因为作为 $t$ 的函数，$P(zU+tV)$ 在 $\operatorname{Im}t\ge0$ 无零点，取其根式对数导数即可。因此所有残数非负。又 $a_j(U)=1$，由线性得到 (1) 中的上下界。

由 Cauchy 有 $T_\ell(t)\ge (S_\ell(t)-S_\ell(0))^2/m_\ell$，所以
$$
     \frac12 T_\ell''(0)\ge\frac{S_\ell'(0)^2}{m_\ell}
                              =\sum_{j\in I_\ell}a_j(V)^2 .
$$
多出的部分成为 $R_\ell$ 处的非负原子。对另一组二阶项，取
$$
              W_\ell=-\sum_{j\le\ell} S_j''(0).
$$
由根和凹性，$W_\ell\ge0$，而 $W_M=0$，因为全部根之和仿射。故
$$
       -\sum_\ell\frac{S_\ell''(0)}{z+R_\ell}
               =\sum_{\ell<M} W_\ell
                         \int_{R_\ell}^{R_{\ell+1}}\frac{ds}{(z+s)^2}.
$$
这证明有限多项式的 (1)。所有不等式对任意实列同时成立，因而各个原子与区间密度都是半正定矩阵。对 $V=U$，全部根参数都平移 $t$，所以余项为零。

## 通过极限

取上述稳定逼近。根参数有共同的正下界，有限处的根按重数收敛，在零点以外取极限即可。给每个根参数质量 $1/r_j$，总质量为 $(\log P(zU))'|_{z=0}$，一致有界。取无穷远紧化的弱极限。有限处的权重由 $F$ 的零点和重数确定，可能的无穷远质量等于
$\lim_{z\to\infty}g_U(z)$，因为
$$
            g_U(z)=\lim\sum_j\frac1{r_j}\,\frac{r_j}{z+r_j}.
$$
真实模型中 $\sqrt{2z}\,g_U(z)$ 有界，故无穷远质量为零。由积分得出 $F$ 的乘积。

对残数线性泛函取共同的收敛子列，因其界一致，(3) 第一个式子通过极限给 $g_V$ 的展开，平方和项也收敛。极限中重合的根可改用平均残数，原平方和多出的非负项放入余项测度的相应原子。

最后，有限逼近的 $s^{-2}d\mathcal M$ 总质量由 (3) 在 $z=0$ 的二阶项一致控制，因而可在无穷远紧化上取矩阵值弱收敛子列。无穷远质量给出 $B_V(z)$ 中的非负常数项。但 $B_V(z)=O(z^{-1})$，因为自旋有界。故此质量也为零，(1) 成立。由共同正下界及可积性，式中各项可在 $z\ge0$ 作任意阶逐项微分。

## 四点亏损与一个离散方差恒等式

在 $z=0$ 由 (2) 有
$$
       B_V(0)=\langle Z_V\bar Z_U\rangle^2
                             -\tfrac12\langle Z_V^2\bar Z_U^2\rangle .
$$
一次插入要从 $\exp(U\cdot\bar Z)$ 中取一次项，二次插入则取二次项，故出现 $1/2$。更一般地，对 $k\ge0$，
$$
     \frac{(-1)^k}{(k+1)!}\partial_z^k B_V(z)
          \ge\sum_j\frac{a_j(V)^2}{(z+r_j)^{k+2}}
          \ge
      \frac{\left(\sum_j a_j(V)/(z+r_j)^{k+2}\right)^2}
           {\sum_j (z+r_j)^{-k-2}} .                                  \tag{4}
$$
以上最后一个比值只含 $g_V,g_U$ 的 $k+1$ 阶导数。因此去掉中间的逐根下界后，也允许 $V$ 的支撑超出 $U$，只须在缺失位置给 $U$ 添加趋于零的正权，再用原配分各阶导数的连续性。

对支撑在 $U>0$ 上的 $V$，置 $v_i=V_i/U_i$，$\pi_j(i)=U_i a_j(\mathbf e_i)$，这是点集上的概率。令 $B_{il}$ 为 $B_V$ 对原测试坐标的矩阵元。各元非负，因为对实稳定非负系数多项式，在正实点 $\partial_i\partial_l\log P\le0$，例如由上一节对数导数的虚部符号在第二个变量的上半平面取边界导数即得。在零处用连续性。则
$$
 \boxed{\quad
       \sum_{i<l} B_{il}(z)U_i U_l(v_i-v_l)^2
           +\int_0^\infty\frac{d\mathcal M[V](s)}{(z+s)^2}
         =\sum_j\frac{\operatorname{Var}_{\pi_j} v}{(z+r_j)^2}.
       \quad}                                                        \tag{5}
$$
这是因为 $B[U,V]=-g_V'$。令 $L_i=U_i v_i^2$，左侧第一项为 $B[U,L]-B[V,V]$。代入 (1) 及 $a_j(V)=E_{\pi_j}v$ 即得等式。这样每个极点给出一个实际点集上的条件方差，控制同荷亏损作为边权的离散能量。
