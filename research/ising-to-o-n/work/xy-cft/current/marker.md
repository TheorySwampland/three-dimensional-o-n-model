# 四点亏损的三副本标边

**研究推导，待复核。** 在有限零场铁磁 XY 上，把四点亏损的逐边单调性化为一个带三种颜色的计数问题。以下恒等式无条件，所需的符号尚未对任意图证明。格点可以重合，外腿带标签。

## 带标边的分割

沿用[双副本定向数 (1)–(3)](../../switch/identity.md)的 $Z,C,G,N_q,W_i$。三种端点分割为 $1=ab|cd,2=ac|bd,3=ad|bc$，相应电荷 $P_1=a+b-c-d$，另两种依次类推。写 $F_i=C(P_i)$，$K_1=G_{ab}G_{cd}$ 等。设 $i,j,k$ 遍历 $1,2,3$，则
$$
 L_i=K_j+K_k-F_i,\qquad \sum_i L_i=-8\kappa_4(X_a,X_b,X_c,X_d),\qquad X_x=\cos\theta_x.
$$
各边的重数副本均编号。记 $m$ 为编号边表，$A\subseteq m$ 按编号取子集，$w(m)=\prod_f(J_f/2)^{m_f}/m_f!$。对计数 $B$ 写
$$
  \mathcal T(B)=\sum_m w(m)B(m),\qquad
  (B*H)(m)=\sum_{A\subseteq m}B(A)H(m\setminus A).
$$
于是 $\mathcal T(B*H)=\mathcal T(B)\mathcal T(H)$。双层定向给 $N_q*N_r=N_{q+r}N_{q-r}$，特别有
$$
 n_i=N_{P_i}=W_j+W_k,\qquad
 Z^2L_i=2\mathcal T(B_i),\qquad
 B_i=n_iW_i .
$$
给定要微分的边 $uv$，写 $e=u-v$，$E$ 为一枚新编号的 $uv$ 边。定义
$$
 d_q=(N_{q+e}-N_{q-e})^2,\qquad
 \mathcal R_1=d_{a-c}*N_{b-d}+d_{b-d}*N_{a-c}
                +d_{a-d}*N_{b-c}+d_{b-c}*N_{a-d}-d_{P_1}*N_0 .
$$
因为 $N_q(m+E)=N_{q+e}(m)+N_{q-e}(m)$，有 $2 Z^2\partial_{J_{uv}}C(q)=\mathcal T(d_q)$。故
$$
       2Z^3\partial_{J_{uv}}L_i=\mathcal T(\mathcal R_i).
$$
改为微分 $2\mathcal T(B_i)/Z^2$ 并在分子、分母中分别添 $E$，逐个 Taylor 系数得到
$$
 \boxed{\displaystyle
 \mathcal R_i(m)=
  2\sum_{A\sqcup D=m+E} B_i(A)N_0(D)
                  \big(1-3\mathbf1_{\{E\in D\}}\big).}               \tag{1}
$$
这里 $\mathcal R_2,\mathcal R_3$ 按相应标签置换。所有展开由指数级的定向数上界绝对收敛，耦合可为零。

因此逐系数 $\mathcal R_i\ge0$ 等价于按 $B_i(A)N_0(D)$ 加权时，标边落在真空部分 $D$ 的概率至多 $1/3$，总重为零的表自动成立。若把 $B_i$ 换成 $N_0^2$，三个独立真空副本交换给等号。若只要实分量负四阶累积量的逐系数比较，则可在 (1) 中把 $B_i$ 换成 $\sum_{i<j}W_iW_j$。把它换成任意一个 $W_iW_j$ 的三条比较一起成立则更强，因为 $B_i=W_iW_j+W_iW_k$。这些单项对应[异色负协方差](../../switch/identity.md#四个外腿)。在归一化关联下有
$$
 4\mathcal T(W_2W_3)/Z^2
 =F_1-2\operatorname{Cov}\big(\cos(\theta_a-\theta_b),\cos(\theta_c-\theta_d)\big).
$$
这可由 $4W_2W_3=n_1^2-(n_2-n_3)^2$ 看出。因此该单项的导数比较还要求两个点积与标边点积的三阶累积量至多为 $\partial_{J_{uv}}F_1/2$。

## 三次单位根

对 $M=m+E$ 连同外腿在各点作无色半边配对 $\pi$。固定 $i$，只保留两条开放迹各接一正一负外腿的 $\pi$，正负按 $P_i$ 给定。把两条开放迹及各闭圈分别染为颜色 $0,1,2$，用 $s,t$ 表两条开放迹的颜色，$r$ 表含 $E$ 的迹的颜色。若 $v$ 处颜色 $h$ 有 $b_{v,h}$ 对半边，置
$$
  H(\pi,\sigma)=\frac{2^{\#\mathrm{圈}}}
                         {\prod_{v,h} b_{v,h}!},\qquad
  \omega=\exp(2\pi\mathrm i/3).
$$
这里不限制闭圈是否经过外腿所在的顶点。则
$$
 \boxed{\displaystyle
 \mathcal R_i(m)=-\frac13\sum_{\pi,\sigma}H(\pi,\sigma)
                                   \Re\big(\omega^{s+t+r}\big).}     \tag{2}
$$

证明时在 $2Z^3\partial_{J_{uv}}(K_j+K_k-F_i)$ 上先不作双层变换。每个颜色是一份有向流。每点、每色把进入半边与出去半边全配对，再除以对应阶乘。给定 $\pi,\sigma$，每圈有两个定向，每条开放迹的方向唯一，这给出 $H$。

* 对 $F_i$，两条开放迹在同一色。在三个颜色间平均，再平均两个真空色，带负号的商求导系数为 $-1/3$ 当 $r=s=t$，为 $1/6$ 当 $r\ne s=t$。
* 对 $K_j+K_k$，两条开放迹在不同色，端点接法指定了是哪一项。把两个有源色的有序选择平均，标边在其中任一色给 $1/6$，在真空色给 $-2/6$。

这正是 (2)。当只求三个 $\mathcal R_i$ 之和，每种无色配对都相容于两种 $i$，故可取消端点限制，并把式中系数改为 $-2/3$。

## 两种条件化的障碍

* 在 (1) 中把 $n_i(A)N_0(D)$ 合成 $M$ 上的一份总定向 $\alpha$，要求 $\partial\alpha=P_i$ 且 $\partial\alpha_D=0$。固定 $\alpha$ 后，剩余的 $W_i(A)$ 并不总能给 (1) 的非负性。令 $a=b=d=x,c=y,i=1$。取 $M$ 为三枚 $xy$ 边，只让 $E$ 指向 $x$。此时 $D$ 可为空或含 $E$ 及另一枚边。前者 $W_1=3/2$，后两种各有 $W_1=1/2$。带符号和为 $3/2-2(1/2+1/2)<0$。
* 在 (2) 固定 $\pi$ 后也可能给负贡献。令 $a=c=x,b=d=y,i=1$，两条开放迹均零长，两枚 $xy$ 边构成一条闭圈。此时 $H=2/[(1+\mathbf1_{\{s=r\}})(1+\mathbf1_{\{t=r\}})]$。固定 $r$ 时有 $\sum_s \omega^s/(1+\mathbf1_{\{s=r\}})=-\omega^r/2$。故 $\sum_\sigma H\Re(\omega^{s+t+r})=3/2>0$。必须计入在同一顶点把闭圈改接至开放迹的贡献。

这两例的完整边表都没有给出所需单调性的反例。
