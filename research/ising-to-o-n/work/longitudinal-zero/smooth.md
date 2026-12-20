# 光滑端面模型中的双对数和不等强度角代价

[两端因子](resonance.md)的饱和还可以保留三个性质。第一，真正使用两组单位球面点的乘积先验，联合密度光滑，所有单点条件密度一致趋于一。第二，强场时纵向协方差相对于实际横核还有额外衰减。第三，两组各自保持同向时，角度代价对每一个点位任意不同的非负强度都成立。这些结论仍只在一对端面上实现，没有三维最近邻内图。

## 结论

固定整数 $N\ge3$。令 $n$ 为趋于无穷的整数，$S=n^2$，$D=S/n=n$。两侧各有 $S$ 个单位球面点 $s_i,r_j$，各侧内部对换任意标号保持联合律。另有共同 $O(N)$ 对称性和两侧交换反射正性。以下配分都用这份概率归一。令
$$
 P(h,k,d)=\log\mathbb E
  \exp\left(\sum_i h_i e\cdot s_i+\sum_j k_j f\cdot r_j\right),
 \quad h_i,k_j\ge0,\quad |e|=|f|=1,\quad d=e\cdot f .
$$
有
$$
 \boxed{\begin{aligned}
 0\le P(h,k,1)-P(h,k,d)&\le C_N D(1-d)
                              &&(-1\le d\le1),\\
 0\le P(h,k,\cosh\theta)-P(h,k,1)&\le C_N D\theta^2
                              &&(\theta\in\mathbb R).
 \end{aligned}}                                                       \tag{1}
$$
第二行按内积变量的多项式延拓来读配分，再取对数。

对齐次 $h_i=t,\ k_j=u$ 直接把 $P$ 的前两个变量记成标量。取 $Y\perp e,f$ 为单位向量。则对任意跨组 $i,j$，
$$
 \begin{aligned}
 K_{ij}&=\mathbb E_{h,k,d}[(Y\cdot s_i)(Y\cdot r_j)]\ge0,\\
 \|\operatorname{Cov}_{h,k,d}(s_i,r_j)\|_{\rm op}
     &\le K_{ij},\\
 |\operatorname{Cov}_{h,k,d}(e\cdot s_i,f\cdot r_j)|
     &\le \frac{C_N K_{ij}}{(1+t)(1+u)} .
 \end{aligned}                                                        \tag{2}
$$
在任一个平面内取两个齐次源时，还有[四荷平衡稳定逼近](resonance.md#稳定性与混合协方差)，所有非零角核导数均在 $d\ge-1$ 上非负且对数凹。

但对于所有 $-1\le d\le1$，有
$$
 \boxed{\quad
         P(1,1,d)-P(1,0)-P(0,1)+P(0,0)\asymp_N D\log^2 n .
 \quad}                                                               \tag{3}
$$
当 $1,1$ 两个强度一同趋于无穷，(3) 的极限仍是这一量级。还有一段 $I_n\subset[1/n,1]$，对数长度至少 $c_N\log n$，使得
$$
                t^2 P_{tu}(t,t,1)\ge c_N D\quad(t\in I_n).
                                                                         \tag{4}
$$
(2) 与[强场端点估计](../ising-ii/cavity.md#强场端点的额外衰减)比较时尤需留意，这里只对两组各自齐次的实际场断言逐对协方差比较。没有把 (2) 和四荷稳定性扩大到逐点任选的场。

## 概率构造

取
$$
 \epsilon=n^{-1/32},\qquad m=\lfloor n^{3/4}\rfloor,\qquad
 \lambda_l=e^{l/n},
 \qquad n\log n/16\le l\le n\log n/8
$$
中的全部整数 $l$，集合记为 $\mathcal L$。有 $m|\mathcal L|\le S$，以下只考虑充分大的 $n$。先固定两组各自互不相交的有标号大小 $m$ 的块，每个 $l$ 配一对块。对一个块内的向量 $x_a$ 定义
$$
    b(x)=\frac1m\sum_a x_a,\qquad
    A(x)=\frac1{m(m-1)}\sum_{a\ne b}x_a\cdot x_b .
$$
这些公式对闭单位球上的向量也使用。相对于独立球面乘积先验，每对块放密度
$$
 \begin{aligned}
 W_l(x,y)
 &=1+\epsilon\lambda_l(A(x)+A(y))
                   +2\lambda_l b(x)\cdot b(y)+\lambda_l^2 A(x)A(y)\\
 &=1-\epsilon^2+
      (\epsilon+\lambda_l A(x))(\epsilon+\lambda_l A(y))
                   +2\lambda_l b(x)\cdot b(y).
 \end{aligned}                                                        \tag{5}
$$
其它点仍取独立先验。最后在两侧**独立**均匀打乱所有标号。

确实，若 $v=|b(x)|,w=|b(y)|$，则
$$
      v^2-\frac1{m-1}\le A(x)\le v^2,\qquad
                    \frac{\lambda_l}{m-1}\le\epsilon/2 .
$$
故 (5) 至少为
$$
      1-\epsilon^2+(\epsilon/2+\lambda_l vw)^2-2\lambda_l vw
                             \ge\epsilon-\epsilon^2 .
$$
先验下 $A,b$ 的均值均为零，给出归一化。第二行是正半定核，故独立乘积反射正，独立打乱相当于把同一个测试分别平均后代入该二次型，仍有反射正性。共同旋转不变显然。只动一个点时，改变所在块的 $A,b$ 至多 $C/m$，因此整份对数密度的单点振幅至多
$$
            C\max_l\frac{\lambda_l^2}{m\epsilon}
                                    =O(n^{-15/32}).
$$
这个界在打乱前对每种标号都成立，因而在混合后仍成立。给定其它全部点的单点条件密度相对于球面均匀概率介于 $\exp(\pm C n^{-15/32})$ 之间，包括完全给定另一侧。这些例子在两组的任意固定大小窗口上都趋于独立均匀。

## 齐次场

写
$$
          \chi(t)=\int e^{t X}\,d\sigma,\qquad
                    M(t)=(\log\chi)'(t),
$$
其中 $X$ 为单位球面点的一个坐标。先用外场分别倾斜独立先验。因为 (5) 在每个自旋上只有一次，求期望可直接将每个自旋换成其倾斜均值。齐次时打乱不起作用。因此
$$
 \begin{aligned}
    P(t,u,d)&=S\log\chi(t)+S\log\chi(u)
        +\sum_{l\in\mathcal L}\log F_{\lambda_l}(M(t),M(u),d),\\
    F_\lambda(v,w,d)&=1+\epsilon\lambda(v^2+w^2)
                                  +2\lambda vwd+\lambda^2 v^2w^2 .
 \end{aligned}                                                        \tag{6}
$$
$M(t)$ 从零严格增加到一，$M(t)\sim t/N$ 于零点。尤其 $M(1)$ 是一个固定正数。用 (6) 的每一个因子，在 $v=w=M(1)$、$d=1$ 时，相对两份单侧配分之积的倍数为
$$
 \frac{1+2(\epsilon+1)\lambda_l v^2+\lambda_l^2 v^4}
      {(1+\epsilon\lambda_l v^2)^2}
                     \asymp_N \epsilon^{-2}.
$$
这是因为 $\min_l\epsilon\lambda_l\to\infty$。在 $v=w=1$ 同样成立。$|\mathcal L|\asymp n\log n$，故得到 (3) 的同向情形，其余由下节的 (1) 得出。

对于 $P_{tu}$，(6) 中各项的同强同向混合导数非负，由单块 (5) 的反射正性施于同样的两端倾斜即得。当 $|\log(\lambda_l M(t)^2)|\le1$ 时，相应的对数强度混合导数有统一正下界。事实上按 $v,w$ 的对数求导，令 $\epsilon=0$ 后该量为 $2z/(1+z)^2$，其中 $z=\lambda_l M(t)^2$ 在固定正紧区间内，故可用连续性。由 $tM'(t)/M(t)\to1$，换回真实对数强度只损失固定因子。取
$$
         \log n/16+1\le -2\log M(t)\le\log n/8-1 ,
$$
满足条件的 $l$ 至少有 $n$ 个，给出 (4)。

## 不等强度的角度

记 $v_i=M(h_i)$、$w_j=M(k_j)$，分别在全侧取均值 $\bar v,\bar w$。给定打乱结果，一个块上的均值和二次读数记为 $v_l,A_l$ 及 $w_l,B_l$，计算时用数表 $v_i,w_j$。去掉与 $d$ 无关的单点因子后，配分为
$$
    Q(d)=\mathbb E_{\rm perm}\prod_l
      \{1+\epsilon\lambda_l(A_l+B_l)+
                   2\lambda_l v_l w_l d+\lambda_l^2 A_l B_l\}.
$$
每个因子在 $[-1,\infty)$ 上正且不减。记 $Q_0(d)=\prod_l F_{\lambda_l}(\bar v,\bar w,d)$。有
$$
 \begin{aligned}
       Q(d)&\le Q_0(d) &&(d\ge0),\\
        \log Q(d)&\ge\log Q_0(d)-o(n) &&(-1\le d\le1),
 \end{aligned}                                                        \tag{7}
$$
小量对任意两份数表一致。第一行在非负展开中逐项使用。每一侧都抽取若干不重复的均匀标号，该侧乘积均值至多为全侧均值的相应次幂，由初等对称均值的 Maclaurin 不等式即得。

为证明第二行，块均值的绝对偏差期望至多 $C/\sqrt m$，这是不放回抽样的方差界。因此 $A_l$ 距 $\bar v^2$ 的绝对偏差期望也至多 $C/\sqrt m$，另一端相同。从四个块读数向四个确定值走线段时，二次读数仍至少为对应均值平方减 $1/(m-1)$，由平方的凸性即可。每因子的下界 $\epsilon-\epsilon^2$ 在整段上成立。故由 Jensen，各因子对数的误差期望之和至多为
$$
       C|\mathcal L|\,\max_l\frac{\lambda_l^2}{\epsilon\sqrt m}
                         \le C n\log n\cdot n^{-3/32}=o(n).
$$
这证明了 (7)。

对 $Q_0$，沿用[各尺度相乘](resonance.md#各尺度相乘)中 $z_l=l/n+\log(\bar v\bar w)$ 的求和，得到
$$
  \log Q_0(1)-\log Q_0(-1)\le C n,\qquad
         \log Q_0(\cosh\theta)-\log Q_0(1)\le C n\theta^2 .
$$
有一个均值为零时两式直接成立。其余情形只需 $z_l$ 间距为 $1/n$ 且 $\log(1/\epsilon)=O(\log n)$。由 (7) 得到 $Q$ 上同样的第一式及 $|\theta|\ge1$ 时的第二式。最后 $x\mapsto\log Q(e^x)$ 凸且不减，因为是非负系数多项式的对数代入正指数。在 $x\le\log2$ 的割线斜率至多为
$(\log Q(4)-\log Q(2))/\log2\le Cn$。由此控制 $1/2\le d\le2$ 时与 $d=1$ 的差，结合其余范围即得 (1)。

## 混合导数和荷变量

将实场向量 $h$ 送到单点磁化向量 $m(h)=M(|h|)h/|h|$，零点按连续性定义。在 $h\ne0$，其导数沿场及横向的本征值分别为 $M'(|h|)$ 及 $M(|h|)/|h|$，并有
$$
          0\le t M'(t)/M(t)\le\min\{1,C_N/(1+t)\}.
$$
第一条上界由 $M(t)/t$ 不增，下文的负根逼近直接给出。后一条在 $t\ge1$ 用 $M'(t)=\operatorname{Var}_t(X)\le C_N/t^2$，由对 $1-X$ 的单点积分得出，其余由连续性。

根据[单因子矩阵计算](resonance.md#稳定性与混合协方差)，(6) 中任一 $\log F_\lambda$ 在两磁化向量上的混合二阶导数范数至多 $2\lambda/F_\lambda$，在共同垂直方向上达到该数。与上述单点导数复合，得到两组总自旋的协方差比较。打乱后的任一跨组协方差在两侧齐次场下都等于两总和的协方差除以 $S^2$，故得 (2)。

再在一张平面上写 $p=h_1+\mathrm i h_2,q=h_1-\mathrm i h_2$，则 $\chi(|h|)=\Phi(pq)$，其中
$$
               \Phi(x)=\sum_{a\ge0}\frac{(x/4)^a}{a!\,(N/2)_a}.
$$
用[负根多项式](resonance.md#稳定性与混合协方差)逼近 $\Phi$，在每个逼近上磁化向量的两个荷变量取为
$$
       2p\,\Phi'(pq)/\Phi(pq),\qquad 2q\,\Phi'(pq)/\Phi(pq).
$$
它们在 $\Re p,\Re q>0$ 时实部严格正。确实每个负根 $-\omega$ 对第一式给 $2/(q+\omega/p)$，第二式类似。这也使 $M(t)/t$ 在逼近和极限上均不增。将两端如此代入 (7) 所用的齐次因子 $F_\lambda$，其稳定性由[二阶行列式](resonance.md#稳定性与混合协方差)保持。每边的 $\Phi^S$ 清尽所有分母，因为每个因子每边只用到两次，$2|\mathcal L|\le S$。清分母后的多项式非负系数且平衡，在复紧集上一致收敛，因为可直接按 $\Phi,\Phi'$ 的乘积计算。本证法没有对任意两组不齐次荷作同样的稳定性断言。
