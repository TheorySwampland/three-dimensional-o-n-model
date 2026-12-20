# 星图尖方向与分支权的比较

取整数 $N=2k\ge3$。沿用[不同叶权的两个正源](mixed-leaf.md)中星图的记号
$$
    A=\mathbf1\mathbf1^\top+\operatorname{diag}(a_i/k),\quad a_i>0,
    \qquad Q_0=Q_A(\mathbf1),\qquad
    m_*=\frac{\int_0^\infty z^k e^{-z}\prod_i(z+a_i)\,dz}
               {\int_0^\infty z^{k-1}e^{-z}\prod_i(z+a_i)\,dz}.
$$
固定一个窗口为 $\mathbf1$，另一窗口不要求超调和。结论为
$$
 \boxed{\qquad
     Q_A(\mathbf1,e_i)\ \succeq\
                \frac56\frac{a_i-m_*}{(a_i+m_*)^2}Q_0 .
 \qquad}                                                             \tag{1}
$$
特别地，若非负权 $d_i$ 满足
$$
          1+\sum_i d_i\,\frac{a_i-m_*}{(a_i+m_*)^2}\ge0 ,
$$
则有 $Q_A(\mathbf1,\mathbf1+d)\succeq Q_0/6$。这一条件允许某些 $d_i$ 非常大，并只要求一次标量检验。证明用到[公共高斯流的谱余项](../dimer-hit/flow.md)，无须两个一般窗口比较中的多项式展开。

## 删去一个叶点

固定 $i$，简写 $a=a_i$。记删去该点后的径向均值和方差为 $m,V$，相应协方差为 $A_-$。固定任意实测试列 $w$，用 $w_-$ 表示删去第 $i$ 项后的限制。记
$$
\begin{aligned}
 F&=m+a,\quad Q_-=Q_{A_-}(\mathbf1),\quad q=Q_-[w_-],\quad
    L=\mathbf1^\top Q_-w_-,\\
 M_-&=M(A_-),\quad \zeta=\mathbf1^\top M_-w_-,\qquad
      Y=w_i+\zeta/k .
\end{aligned}
$$
空集时 $m=V=k,\ \zeta=L=q=0$。由[公共方向公式](gamma-star.md#消去公共方向)和[星图正性](star-positive.md)，
$$
          q\ge0,\qquad L^2\le(m^2/k-V)q,\qquad m_*=m+V/F .
$$
对每个测试列有等式
$$
  Q_A(\mathbf1,e_i)[w]=
       \frac{(k+1)mY^2-LY+a q}{F^2}.                                 \tag{2}
$$
事实上，令 $r=(Mw)_i,\ \zeta_*=\mathbf1^\top M w$。由[加一点的 Schur 补](../dimer-hit/cubic/minor.md#一阶余子式的-schur-补)，
$$
     r=kY/F,\qquad M[w]=M_-[w_-]+(kY^2-q)/F,\qquad
     \zeta_*=\zeta+(mY-L)/F.
$$
末式是中式与全一向量的极化，因 $m=k+\mathbf1^\top M_-\mathbf1$。再由对角合同的微分公式，
$$
 Q_A(\mathbf1,e_i)[w]
   =r\left(w_i+\zeta_*/k-a r/k\right)+a q/F^2 .
$$
代入即得 (2)。

## 公共方向增标的上界

需要的是与 (2) 同时成立的估计
$$
 \boxed{\quad
 Q_0[w]\le
  \left(1+\frac{2m}{kF}-\frac V{F^2}\right) q
    +\frac{(mY-L)^2/k+k VY^2}{F^2}+\frac{2YL}{F}.
 \quad}                                                              \tag{3}
$$
给删标后的协方差 $A_-$ 加 $t\mathbf1\mathbf1^\top$，记零处的时间导数为点。下面用到
$$
          \dot q\le 2(m/k-1)q+2\zeta L/k .                            \tag{4}
$$
先设 (4)。在全星图上也加同一公共方差，令 $\lambda=1+t$，删标后的径向均值记为 $m(t)$，径向密度中的指数变为 $e^{-z/\lambda}$，因而 $\dot m=V$。加点时跨块列变为 $\lambda\mathbf1$，故
$$
 M(t)[w]=M_-(t)[w_-]
   +\frac{k(w_i+\lambda\zeta(t)/k)^2-\lambda^2 q(t)}{a+m(t)} .
$$
这里 $m(t)=k\lambda+\lambda^2\mathbf1^\top M_-(t)\mathbf1$，由径向行和公式得到。用 $\dot\zeta=(m/k-1)\zeta-L$ 和 $Q_0[w]=\zeta_*^2/k-\dot M[w]$ 微分上式，得
$$
 Q_0[w]=q+\frac{2q+\dot q-2\zeta L/k+2YL}{F}
                 +\frac{(mY-L)^2/k+V(kY^2-q)}{F^2}.
$$
这就由 (4) 推出 (3)。

## 对数热流

为证 (4)，取 $A_-+t\mathbf1\mathbf1^\top$ 为每列协方差的实高斯场 $X$，写
$$
   H(y,v,t)=\log\mathbb E\prod_{j\ne i}
                           \frac{|X_j+y+w_j v|^2}{2},\qquad z=|y|^2/2.
$$
在 $v=0$ 记 $\nabla_y H=f(z)y,\ \nabla_v H=g(z)y,\ T(z)=\Delta_v H/2$，略去 $t$。由高斯协方差微分，
$$
    \partial_t H=(\Delta_y H+|\nabla_y H|^2)/2,\qquad
    g(0)=\zeta/k,\quad f(0)=m/k-1,\quad T(0)=M_-[w_-]
$$
后三式取 $t=0$。沿 $v$ 求一次导数或取半个 Laplace 算子，得
$$
 \begin{aligned}
    \dot g&=z g''+(k+1+2zf)g'+fg,\\
    \dot T&=zT''+(k+2zf)T'+kg^2+2zgg'+2z^2(g')^2 .
 \end{aligned}
$$
最后三项是矩阵 $g I+g'yy^\top$ 的 Hilbert–Schmidt 范数平方的一半。由第一式和 $\dot\zeta$ 的表达式，$k(k+1)g'(0)=-L$。由第二式，$q=-k T'(0)$，且此等式在附近的所有 $t$ 成立。因此
$$
     \dot q=-k(k+1)T''(0)+2(m/k-1)q+2\zeta L/k .
$$

这里 $T''(0)\ge0$。事实上 $T$ 是沿 $w_-w_-^\top$ 的对数协方差导数减 $zg^2$，故[谱余项公式 (2)](spectral-residue.md#一阶极点)给
$$
     T(z)=\sum_\nu
       \left[\frac{k b_\nu^2+E_\nu}{z+r_\nu}
                  -\frac{z b_\nu^2}{(z+r_\nu)^2}\right],
 \qquad
  \tfrac12 T''(0)=\sum_\nu\frac{(k+2)b_\nu^2+E_\nu}{r_\nu^3}.
$$
$r_\nu$ 是删标后平移配分的正根参数，按递增序排列，$b_\nu,E_\nu$ 用方向 $w_-$。由于 $A_-$ 是独立叶点加公共方差，[谱余项前缀非负](../dimer-hit/flow.md#前缀保持)。按递减权求和即证，重根用不同叶权逼近，$T''(0)$ 连续。空集时 $T=0$。这完成 (4)。

## 标量比较

记 $x=a/m$，$t=m/F=1/(1+x)$。下文 $t$ 仅作标量，$q_*=Q_0[w]$。

**当 $a\ge m_*$。** 此时 $x\ge1,\ 0<t\le1/2$。在 (3) 中用 $|L|/m\le\sqrt{q/k}$ 和 $V/m^2\le1/k$，给出
$$
 q_*\le (1+t/k)^2 q+(1+1/k)t^2 Y^2
                       +2t(1-t/k)|Y|\sqrt{q/k}.
$$
因 $(a-m_*)/(a+m_*)^2\le(a-m)/F^2$，由 (2) 只需
$$
   (k+1)Y^2-|Y|\sqrt{q/k}+xq-\tfrac56(x-1)q_*\ge0.
$$
代入上界。$Y^2$ 的系数至少为
$5/2-(25/18)t(1-2t)\ge2$。$q$ 的系数至少为
$$
   x-\tfrac56(x-1)(1+2t/3)^2
    =\frac1{6t}-\frac49+\frac{50t}{27}+\frac{20t^2}{27}
    \ge\frac23 .
$$
混合项 $|Y|\sqrt q$ 的系数绝对值至多 $(8/3)\sqrt{2/3}$，平方小于 $4\cdot2\cdot(2/3)$，故成立。

**当 $a<m_*$。** 写 $H=r(w_i+\zeta_*/k-a r/k)$。由 (2) 的配方，
$$
   H\ge-\frac{L^2}{4(k+1)mF^2}\ge-\frac{m q}{4k(k+1)F^2}.
$$
因此 $Q_A(\mathbf1,e_i)[w]$ 的负部至多为 $H$ 的负部乘
$[1-4k(k+1)x]_+$。另由[公共方向的恒等式 (4)](mixed-leaf.md#公共方向的余量)，
$$
   H=\frac{(m_*+a R_i/k)r^2-r(Q_0w)_i}{k-R_i},\qquad
                  R_i=(M\mathbf1)_i\le1.
$$
同一节证明了 $(Q_0)_{ii}\le1+1/k$，故
$$
   H\ge-\frac{(1+1/k)q_*}{4(k-1)m_*}
                          \ge-\frac56\,\frac{q_*}{m_*}.
$$
因 $4k(k+1)\ge15$，置 $s=a/m_*\le x$，有
$$
        [1-4k(k+1)x]_+\le [1-3s]_+
                                  \le\frac{1-s}{(1+s)^2}.
$$
两界相乘就是 (1) 在所余范围的结论。

## 一个谱块

若部分参数 $a_i$ 是同一径向配分 $\Phi(z)$ 的正根参数，且
$$
       \Phi(|y|^2/2)=\mathbb E\,B(y+\sqrt{\delta}\,G)
                =C\prod_{i\in I}(|y|^2/2+a_i),
$$
其中 $\delta>0$，$G$ 为标准实高斯，$B$ 是非零非负多项式，$C>0$，则
$$
     1+\delta\sum_{i\in I}\frac{a_i-z}{(a_i+z)^2}\ge0
                       \qquad(z\ge0).
$$
左侧是 $\log\Phi$ 在 $y$ 方向单位向量上的二阶导数乘 $\delta$ 再加一，等于用 $B(y+\sqrt{\delta}\,G)$ 重权后该方向 $G$ 分量的方差。零点选任意方向即可。取 $z=m_*$ 得
$$
           Q_A(\mathbf1,\mathbf1+\delta\mathbf1_I)\succeq Q_0/6 .
$$
该结论直接作用于由谱根构成的星图。用它处理原来的多层树时还需保留从原树到谱根的有符号余项。
