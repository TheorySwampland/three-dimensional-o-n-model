# 圈时间两档的均值估计

**三维原格条件定理，研究推导待复核。** 沿用[另一层恢复正平方](../zero/dust.md)的办法。这里允许阈值随原格四点缺损一起趋零。上界将[定量特征函数](spectral.md#实色圈的两档费用)中大圈的费用由 $t^{p+1}$ 改成 $t^{p-1}$，并将两项都改成均值上界。

取 $\beta_\chi$ 零场自由态，$V=Q_{M R}$，$N=|V|$，$X=X_R$ 为普通点积二点的盒和，固定 $M\ge1$。记 $G$ 为全格点积二点在 $V$ 上的限制，$A=G/X$，$Y=\mathbf1_V$，$D=L^0_{YY;YY}/(NX)^2$ 为[四磁缺损](background.md#状态和结论)。设固定 $3/2<d\le2$，
$$
        X_r/X_R\le C(r/R)^d\quad(1\le r\le R),\qquad 3/d<p<2 .     \tag{1}
$$
要求 $D$ 充分小。在两份原自旋的[实色共同重图](../zero/component.md#共同重图)上取 $\alpha$ 层的圈。以 $l_\Gamma$ 记它在 $V$ 中的总时间除以 $X$。则有常数 $c,C>0$，当 $t\ge1,\ t^p\le c\log(1/D)$ 时，
$$
      \boxed{\quad
       t^2\,\mathbb E\sum_{t l_\Gamma\le1}l_\Gamma^2
           +t\,\mathbb E\sum_{t l_\Gamma>1}l_\Gamma
                              \le C t^p .
          \quad}                                                  \tag{2}
$$
这里及下文涉及圈表时可取足够大有限自由盒，或在每个 $R$ 先取穷竭上极限。常数只依赖 $M$ 和 (1) 的常数。

## 只须控制一边的尾部

写 $z=x+\mathrm i y$，另一份用撇。给定两层无色圈和时间，进一步给出 $\gamma$ 层的实色及余份分配。按[两层分色](../zero/dust.md#另一层恢复正平方)，
$$
     W=X^{-1}\sum_{i\in V}(x_i x'_i-y_i y'_i),\qquad
     U_i=(N/X)(x_i x'_i+y_i y'_i)
$$
的联合律可由此表读取。$U$ 已知，$W$ 是各圈时间 $l_\Gamma$ 乘独立公平符号的和，另加独立的余份对称读数。记以上已知资料为 $\mathcal F$。

以下两节将构造只读 $U$ 的 $S$，满足 $\mathbb E S^2\le C$，并对某个 $a>0$ 有
$$
   \Pr\{S-2W\le -b\}
       \le C D^a + C\exp(C u^p-u(b-1)),
       \qquad b>0,\quad 1\le u\le\log(1/D).                       \tag{3}
$$
先据此证明 (2)。记 $k(t)=\sum_\Gamma\log\cosh(t l_\Gamma)$。若 $k(t)>H t^p$，给定 $\mathcal F$，取 $0<r<t$ 使 $k(r)=H t^p$。以 $W_*$ 表不含余份的符号和。对 $e^{r W_*}$ 用 Paley–Zygmund 得
$$
 \Pr\{W_*\ge (H t^p-\log2)/r\mid\mathcal F\}
       \ge \tfrac14 e^{2k(r)-k(2r)}
       \ge \tfrac14 e^{-2H t^p}.
$$
最后用了 $\cosh(2x)\le\cosh^4 x$。余份和以条件概率至少一半非负。因此取 $H\ge4$，在 $S\le H t^{p-1}/2$ 且 $k(t)>H t^p$ 时，$S-2W\le -H t^{p-1}$ 的条件概率至少为 $e^{-2H t^p}/8$。在 (3) 取 $u=8t$。先定充分大的 $H$，再取 (2) 中 $c$ 充分小，得
$$
        \Pr\{k(t)>H t^p\}\le C t^{2-2p}+ C e^{-H t^p}.
$$
第一项用 $S$ 的二阶矩。又 $k(t)\le (t^2/2)\mathbb E[W^2\mid\mathcal F]$，$\mathbb E W^4\le C$ 由[两份 Wick 上界](spectral.md#实色圈的两档费用)给出。用 Cauchy，得 $\mathbb E k(t)\le C(t^p+t^{3-p})\le C' t^p$，因 $p\ge3/2$。由 $\log\cosh r\gtrsim\min(r,r^2)$ 得 (2)。

## 用整数格的另一层读出谱截断平方

在 $V$ 上用测度 $\nu_i=1/N$，相对位移也按同一格点质量求和。令 $\xi=\sqrt{N/X}(x,y,x',y')$，记四个实分量的共同协方差核为 $C(v)=N G(0,v)/(2X)$。不同分量不相关。令 $P=\mathbf1_{[\mu,\infty)}(A)$，$0<\mu\le1$。取
$$
   S_\mu=\sum_{j=1}^4\big(
       \langle\xi_j,P\xi_j\rangle_\nu
            -\mathbb E\langle\xi_j,P\xi_j\rangle_\nu\big),\qquad
   W_\mu=\langle\xi_1,P\xi_3\rangle_\nu-\langle\xi_2,P\xi_4\rangle_\nu .
$$
取 $3/p<d'<d$。据[三维谱界与平移估计](spectral.md#三维原格上的一项充分条件)，
$$
  \operatorname{tr} A^p\lesssim1,\qquad
  N\,\max_i(A^2)_{ii}\lesssim1,\qquad
  C(v)\lesssim((1+|v|)/R)^{d'-3}.
$$
最后一式用最大范数，在 $|v|\le 4MR$ 成立。故 $C$ 在该处一致有界于某一 $L^{2+\eta}(\nu)$，$\eta>0$。两份独立给
$\mathbb E|W-W_\mu|^2\le C_1\mu^{2-p}$。

取小参数 $\rho>0$，大固定数 $K$ 满足 $K(2d'-3)>1$，要求 $\rho^K R\ge2$。在 $\rho^K R\le |v|\le\rho R$ 取指标 $I(v)$，置
$$
  M_\rho=\int I C^2\,d\nu,\qquad
    h(v)=I(v) C(v)/M_\rho .
$$
[滑动红外](../../infrared/scale.md#fejér-核与滑动红外界)给 $X_{\lfloor\rho R\rfloor}/X_R\gtrsim\rho^2$，故 Cauchy 给整个 $\rho R$ 盒的平方积分至少为常数乘 $\rho$。去掉小盒损失 $O(\rho^{K(2d'-3)})$，所以 $M_\rho\gtrsim\rho$。以 $D$ 的充分小正幂取 $\rho$ 即可满足格距要求，因为四腿在同点的项给 $D\ge1/(NX^2)\gtrsim R^{-7}$。

所用的 $\mathcal F$ 可测随机变量为
$$
       S=\iint_{V^2} h(i-j)
                          \big(U_i U_j-2 C(i-j)^2\big)\,d\nu_i d\nu_j.
$$
先用同协方差、四分量独立的实高斯替代。作 Wick 展开，一次收缩给四个中心化平方，其算子从 $S_\mu$ 中的 $P$ 换为 $B$，$B$ 对 $\nu$ 的核为 $h(i-j)C(i-j)$。于是这部分与 $S_\mu$ 之差的二阶矩至多为
$$
  C_1\|(B-P)A\|_{\rm HS}^2
            \lesssim \rho^{2d'-3}+\mu^{2-p}.
$$
第一步用 $\operatorname{tr}(D_1 A D_1 A)\le\|D_1 A\|_{\rm HS}^2$，$D_1=B-P$。第二步对 $I-P$ 用迹幂，对 $I-B$ 用 $hC$ 在整格上质量一及[盒内平移界](spectral.md#三维原格上的一项充分条件)。距边界不足 $\rho R$ 的行另用平方行和上界付 $O(\rho)$。

四阶部分按[只保留一次收缩](../zero/square.md#只保留一次收缩)展开，平方均值至多是常数乘
$$
      \int_{|v|\le2MR} C(v)^2
                   \iint h(r)h(s) C(v+r-s)^2\,d\nu_r d\nu_s\,d\nu_v.
$$
确实两副本的配对各横跨两组，配对不同则用两个平方和放大。$h$ 的自卷积上界为 $1/M_\rho$，支在 $2\rho R$ 盒内。任一平移的这个盒中 $C^2$ 积分至多 $O(M_\rho)$，用逐坐标不增、分盒和去掉小盒的估计即可。故内积分一致有界。在 $|v|>\rho^{1/2}R$ 处还可用点值界得到内积分 $O(\rho^3\rho^{d'-3}/M_\rho)=O(\rho^{d'-1})$。其余位置的 $C(v)^2$ 积分为 $O(\rho^{(2d'-3)/2})$。至此高斯替换下有
$$
        \mathbb E|S-S_\mu|^2\lesssim
                           \mu^{2-p}+\rho^{(2d'-3)/2}.
$$

换回真实场。每份单独的四点表与高斯值之差在 $\nu^{\otimes4}$ 下的 $L^1$ 范数为 $O(D)$。这是因为实坐标拆成 $z,\bar z$，每一种中性项取差后是同一非负四磁缺损的位置置换，非中性项为零。各表又有一致 $L^{2+\eta}$ 界，因为复配对上界只需两个分离变量对上的 $C$ 的乘积。故四点之差的 $L^2$ 范数为 $O(D^\kappa)$，某个 $\kappa>0$。展开 $\mathbb E|S-S_\mu|^2$ 时，两份各至多用到四点。用 Cauchy 比较两表乘积，剩下的权为至多两个 $h$ 或 $N P_{ij}$，两者的一致上界分别为 $O(\rho^{-1-K(3-d')})$ 及 $O(\mu^{-2})$。后者用 $P\le A^2/\mu^2$ 及投影元的 Cauchy 界。中心化常数在比较两侧相同。

现取 $\rho=\mu=D^\delta$，$\delta>0$ 对上述常数充分小，且 $\delta<1/32$，即得
$$
      \mathbb E(S-S_\mu)^2+\mathbb E(W-W_\mu)^2\le C_1 D^a .        \tag{4}
$$
同样 $\mathbb E S_\mu^2\lesssim 1$，因为高斯下有迹平方界，换回的费用由刚才证明控制。故 $\mathbb E S^2\lesssim 1$。

## 对正平方用相对磁特征误差

写 $Q=S_\mu-2W_\mu+2\operatorname{tr}(PA)$，这是两项
$\|P(\xi_1-\xi_3)\|_\nu^2+\|P(\xi_2+\xi_4)\|_\nu^2$ 之和。取两列独立标准实高斯 $g_1,g_2\in\mathbb R^V$。用高斯特征函数写 $e^{-u Q}$，先给定 $g_1,g_2$，对真实场取期望。因两份独立，结果为两份[有号磁窗](spectral.md#有号向量磁窗)的特征函数乘积，第一份的表为
$$
         b=\sqrt{2uN}\,(P g_1-\mathrm i P g_2) ,
$$
第二份为 $-\bar b$。当 $D\|b\|_\infty^4$ 充分小时，[对数级数 (4)](spectral.md#有号向量磁窗)给出**相对**高斯值的误差 $O(D\|b\|_\infty^4)$。这里不能仅使用特征函数的绝对误差，因稍后还要补回中心化。

在 $\|P g_1\|_2^2+\|P g_2\|_2^2\le D^{-1/16}\mu^{-p}$ 时，由 $P_{ii}\lesssim1/(N\mu^2)$ 有
$$
     D\|b\|_\infty^4\lesssim u^2 D^{7/8}\mu^{-4-2p}=o(1)
              \quad(1\le u\le\log(1/D)).
$$
余事件概率至多 $\exp(-c_1 D^{-1/16}\mu^{-p})$，由投影秩 $O(\mu^{-p})$ 和高斯平方的指数矩。该处特征函数模至多一。故
$$
 \begin{aligned}
   \mathbb E e^{-u(S_\mu-2W_\mu)}
    &\le e^{2u\operatorname{tr}(PA)}
         \left(2\det(I+2u P A)^{-1}
                     +e^{-c_1 D^{-1/16}\mu^{-p}}\right)
       \le C_1 e^{C_1 u^p}.
 \end{aligned}
$$
高斯主项用了 $0\le x-\log(1+x)\lesssim_p x^p$，例外项用了
$\operatorname{tr}(PA)\lesssim\mu^{1-p}$。由 Markov 和 (4) 得 (3)。

所有特征函数、谱投影和局部恢复的估计都可先在全格自旋的 $V$ 边缘上作。固定 $R$ 时，上述有限个多项式的矩、负平方指数均可沿自由穷竭任意逼近，$P,h$ 及中心化一律仍用全格值。因此 (3) 用 (4) 及指数矩得到的上界在足够大有限盒上只须放大固定常数。这就允许在第一节使用有限盒共同重图，并取得所述穷竭上极限。

## 原格删图的应用

取满足 (1) 且 $D\to0$ 的列。设 $T\supset V^c$，$U\subset T\cap V$，$\operatorname{dist}(U,T^c)\ge c_0 R$。取 $0\le f\le Y$，$|b|\le\mathbf1_U$。若[真二荷包络](../zero/exterior.md)
$B_\rho(R)$ 对某个 $3/2<\rho<3$ 满足
$$
             X_R B_\rho(R)
                  =o\big((\log(1/D))^{(2-p)/p}\big),
$$
则实际删图有
$$
             G_{-T}(f,f)\le G(f-b,f-b)+o(NX).
$$
因此包络增长次数允许到任意小于 $(2d-3)/3$ 的数。这里 $\rho$ 与上文局部积分半径无关。

若结论失败，由[出界圈同时下尾](crossing.md#同时的下尾)取 $v=\mathbf1_U$，$\lambda=c_2\log(1/D)$，$\epsilon_*\lesssim\sqrt D$ 如[谱估计](spectral.md#有号预测允许增长的外部费用)。在足够大自由盒上用[外部半径费用](../zero/exterior.md#两图与有向核)，$w$ 可取支在 $V\setminus T$ 上的常数 $O(B_\rho(R))$。则有 $\mathbb E Z_\lambda\gtrsim\lambda$。另一方面，取 $t=(c\log(1/D))^{1/p}$，用 (2) 得
$$
          \mathbb E Z_\lambda
              \lesssim t^{p-1}+\lambda X_R B_\rho(R)t^{p-2}
              =o(\lambda),
$$
矛盾。这里仍未得到一般 Wick 列的包络上界，也未从 (2) 得出任一正时间都计一次的触面概率。
