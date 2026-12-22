# 圈通量四阶和的线性上界

取零场单位球面铁磁有限图，任意有限整数 $N\ge3$。按[三分量的圈通量](../../continuity/third-loop.md)作实坐标配对，每枚环独立均匀上 $N$ 色，另取独立公平定向。给定任意实边表，按边的正反方向取符号，记第 $\ell$ 枚环的代数和为 $w_\ell$。置
$$
       S=\sum_\ell w_\ell^2,\qquad U=\sum_\ell w_\ell^4,\qquad
       \Phi(f)=\log\mathbb E\prod_\ell f(w_\ell)
$$
并写 $P_p(t)=\Phi(1-p+p\cosh(t\,\cdot))$，$0\le p\le1$。这是逐环以概率 $p$ 启用定向的对数矩母函数。$p_0=2/N$ 时恰为单个旋转平面的增压。以下为研究推导，待复核。

## 结论

记 $k=P_{p_0}^{(4)}(0)$。则
$$
    \boxed{\qquad
        \operatorname{Var} S\ \ge\ \frac{4}{N+4}\,\mathbb E U,\qquad
        k\ \ge\ \frac{2(N-2)}{N(N+4)}\,\mathbb E U .
    \qquad}                                                         \tag{1}
$$
因此
$$
     P_p^{(4)}(0)\ge p\left(1-\frac{3Np}{N+4}\right)\mathbb E U .      \tag{2}
$$
特别 $N=3$ 时 $\mathbb E U\le(21/2)k$，且在 $p\le7/9$ 时四阶累积量非负。第一条将[四阶分散 (1)](../../continuity/loop-spread.md#一有限图比较)中的平方根误差去掉。对所有 $N\ge3$，$(N+4)/(3N)>2/N$。这里 $p$ 是逐环选择概率，不是配对图中的圈权。

## 一　只在未用的颜色上读条件方差

记 $z=p_0$，$b=1-z$，以 $S_1,S_0$ 表第一、二色合并和其余诸色上的平方和。给定两块的逐点半径后，两个方向图独立。第一块是变边权圆周图，另块是 $N-2$ 维球面图。这与着色后读两块相同，因为两块配对数为 $j,l$ 时，单点长度积分给
$$
         \frac{(1)_j ((N-2)/2)_l}{(N/2)_{j+l}} ,
$$
恰消去两块各自分母中的升阶乘，剩下全图分母。可同时在余块中保留所有闭环及其方向，记这些资料连同半径为 $\mathcal C$。

按定向角流的[条件四阶正性 (2)](../../continuity/cumulant.md#四阶张量)及零条件均值，
$$
                         k\ge3\operatorname{Var}
                                      \mathbb E[S_1\mid\mathcal C].
$$
现在 $S_0$ 本身已是 $\mathcal C$ 可测，不需用它的定向和的平方替代。故
$$
             3\operatorname{Cov}(S_1,S_0)^2
                               \le k\,\operatorname{Var} S_0 .        \tag{3}
$$
这一选择消掉宏观平方均值项。

设 $A=\mathbb E U,\ V=\operatorname{Var} S$。逐环着色及定向给
$$
 \begin{aligned}
    \operatorname{Cov}(S_1,S_0)&=zb(V-A),&
           \operatorname{Var} S_0&=b^2 V+zb A,\\
                   P_p^{(4)}(0)&=3p^2 V+p(1-3p)A .
 \end{aligned}
$$
代入 (3) 消掉 $V^2$，得 $(1+2z)AV\ge2z A^2$。$A=0$ 时所有读数为零。代入 $z=2/N$ 得 (1)、(2)。

## 二　任意一份额外的环权

还有一个带权版本。取偶函数 $f>z$，假设 $f$ 至多指数增长且 $f-z$ 一致离零。写
$$
          H(w)=w^2,\qquad
        W(w)=(f(w)-z)/b,\qquad d(u)=D\Phi_f[u],\quad
                                     B(u,v)=D^2\Phi_f[u,v] .
$$
导数按逐因子的一、二次变分，$u,v$ 可取至多指数增长的实偶函数。此处即便邻域内有因子改变符号，配分在原点附近仍非零，解析性由总副本数的指数矩得出。记
$$
                      A=d(H^2),\qquad A_W=d(H^2/W).
$$
若 $A>0$，则
$$
 \boxed{\qquad
       B(H,H)\ge-\frac{A A_W}{3z A_W+bA} .
       \qquad}                                                       \tag{4}
$$
为说明系数，使用更一般的
$$
      B(u,u)\ \ge\
        -\frac1b d\big((u-\lambda H)^2/W\big)
                         -\frac{\lambda^2}{3z}d(H^2),
                    \qquad \lambda\in\mathbb R .                    \tag{5}
$$

在剩余诸色上逐环加因子 $W$，归一化后无色权正是 $f$。给定 $\mathcal C$ 的平面图不变。对平面仍用 $S_1$，对余块用 $B_0(u)=b^{-1}\sum_{\ell\text{ 余块}}u(w_\ell)/W(w_\ell)$。微分配分 $\Phi(f+z(\cosh(t\,\cdot)-1)+s u)$，即得
$$
  k_f=z A+3z^2 B(H,H),\quad
      \operatorname{Cov}(S_1,B_0(u))=z B(H,u),\quad
          \operatorname{Var}B_0(u)=B(u,u)+b^{-1}d(u^2/W) .
$$
$k_f$ 是此时平面流的四阶累积量。因此
$$
   0\le\operatorname{Var}(B_0(u)-\lambda S_1^{\rm cond}/z)
      \le B(u,u)+b^{-1}d(u^2/W)-2\lambda B(H,u)
                                  +\lambda^2 k_f/(3z^2)
$$
其中 $S_1^{\rm cond}=\mathbb E[S_1\mid\mathcal C]$。换 $u$ 为 $u+\lambda H$ 并合并各项即得 (5)，其中 $\lambda$ 可变号。取 $u=H$ 优化得相应的标量界。

三分量下若能把大于 $2/3$ 的某个 $p$ 上的四阶正性加强为对全部 $t$ 的 $P_p(t)\ge p\,t^2\mathbb E S/2$，则[分块符号与零偏移曲率](../../continuity/third-loop.md#一每个圈都定向)直接排除零磁化下的正刚度。这里仅得原点的四阶和一族逐背景的二次型比较。(4) 在 $f$ 很大时允许损失，不足以把它当成任意偏移下 $P_p$ 的凸性。
