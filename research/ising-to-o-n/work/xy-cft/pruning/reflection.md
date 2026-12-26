# 两份端角的共同转动及全部正弦

**有限图推导，待复核。** 在[单角正弦打包](sine.md)中按任意多项式权保留全部端荷。单角和[双角实验](posterior.md#两种实验)通过精确规范变换衔接。以下的正整数阶数先固定，常数可以依赖该阶数。

## 记号和结论

取两个不同的自由端点，$X$ 为相应的一正一负整数荷表。令 $\alpha,\beta$ 为双角实验中的两份角，写 $A=X\cdot\alpha$、$B=X\cdot\beta$ 为端角差，$\delta=\alpha-\beta$。双角读数改记为
$$
       Z_e=a_e[z_e(\alpha)+z_e(\beta)]+\xi_e,\qquad a_e=\sqrt{J_e/2}.
$$
对边集 $D\subset E$，定义
$$
      b_D(m,n)=E[e^{\mathrm i(mA+nB)}\mid Z_D],
      \qquad m,n\in\mathbb Z.
$$
单角实验的读数 $W_e=a_e(1+z_e(\delta))+\xi_e$。写
$$
      S_k(D)= E\left(E[\sin(k X\cdot\delta)\mid W_D]\right)^2 .
$$
两端同时固定同向时相对角曲率为 $\mathcal T_E\le C_0$。则对任一 $p\ge0$、$w_D\ge0$ 且 $\sum_{D\ni e}w_D\le1$ 对每条边成立，有
$$
 \boxed{\begin{aligned}
  \sum_D w_D\sum_{k\ge1} (1+k)^p S_k(D)&\le C_{p,C_0},\\
  \sum_D w_D\sum_{m+n\ne0}
                  (1+|m|+|n|)^p E|b_D(m,n)|^2&\le C_{p,C_0}.
 \end{aligned}}                                                     \tag{1}
$$
第二式不控制 $m+n=0$。这时端荷是 $\delta$ 的可观测量。

## 条件反射

给定 $\beta$ 时把每个 $Z_e$ 乘以 $\overline{z_e(\beta)}$。这使双角读数变成单角实验，且 $\delta$ 及转过的单角读数一起独立于 $\beta$。因此
$$
 \begin{aligned}
    E|b_D(m,n)-b_D(-m,n+2m)|^2&\le 4 S_{|m|}(D),\\
    E|b_D(m,n)-b_D(m+2n,-n)|^2&\le 4 S_{|n|}(D).
 \end{aligned}                                                      \tag{2}
$$
第一行两字符之差为 $2\mathrm i e^{\mathrm i(m+n)B}\sin(m(A-B))$，先给 $\beta,Z_D$ 再只给 $Z_D$，按条件 Jensen 即得。交换两份角得第二行。这里 $S_0=0$。同一论证允许在第一行的字符差里再乘任意模不超过一的 $\beta,Z_D$ 可测函数，在第二行可乘 $\alpha,Z_D$ 的函数。

用 $p_k$ 表接线两端固定同向后的净荷概率，$p_k=p_0 C_E(kX)$。由[相对角零点](../../lee/phase/angle.md#相对转角的零点)，
$$
          \sum_k p_k e^{t k}\le \exp\{C_0(\cosh t-1)\}
                                      \quad(t\in\mathbb R).
$$
若两端之间有直接边，直接计其指数因子即可，曲率含该项。又 $1/p_0\le C(1+\sqrt{C_0})$，见[全部端荷求和](../comparison/phase.md#由全部端荷求和)。故 $C_E(kX)$ 随 $|k|$ 有一致的任意固定指数衰减。按[单角正弦 (1)](sine.md#无需角曲率上界的估计)逐阶求和，得 (1) 第一行。

为证第二行，给定非零总荷 $m+n$，总在 (2) 中改变绝对值较大的一个荷的符号，相等时任意选。每步以后两个绝对值的较大者严格增加。确实若 $|m|\ge|n|$，有 $|n+2m|>|m|$，唯一可能等号为 $m+n=0$。故使用的阶数逐步严格增加。沿这条序列 $b_D$ 在平方均值趋零，因为给出全表 $Z$ 后两份角独立，条件期望为两个后验磁矩的乘积，而每一项的平方均值为相应的 $C_E(kX)$。条件 Jensen 即给
$$
       E|b_D(m,n)|^2\le\min(C_E(mX),C_E(nX)).
$$
以 $M=\max(|m|,|n|)$，由 (2) 和三角不等式，
$$
    E|b_D(m,n)|^2
       \le 4\left(\sum_{k\ge M}\sqrt{S_k(D)}\right)^2
       \le C\sum_{k\ge M}(1+k)^2 S_k(D).
$$
固定 $M$ 有至多 $8M$ 个格点。用 (1) 第一行的阶数 $p+4$ 即得第二行。还可把 $k$ 的任意固定指数权通过同一证明传到 $|m|+|n|$，先适当放大该指数。

## 指定端角

取 $Z_D$ 的任一后验双角密度 $f_D(a,b)$，参考为两角的 Haar 概率。取 $W_D$ 的单角后验端差密度 $q_D(t)$，同用 Haar 概率。有限图上都可按连续密度比选取光滑版本。定义
$$
     \bar f_D(a,b)=\int f_D(a+u,b+u)\,\frac{du}{2\pi},
       \qquad q_D^-(t)=\tfrac12(q_D(t)-q_D(-t)).
$$
由 (1) 及 Fourier 求和，对任一固定 $j\ge0$，
$$
     \sum_D w_D\left[
       E\|f_D-\bar f_D\|_{C^j}^2+E\|q_D^-\|_{C^j}^2\right]\le C_{j,C_0}.
                                                                    \tag{3}
$$
例如两角情形用系数的 $j$ 次幂加权绝对和，再用 Cauchy 以 $(1+|m|+|n|)^{-4}$ 求和。$q_D^-$ 重复同一论证即可。

若三维 W、H 成立而 U 失效，则可取[稀疏诱导环](dilute.md)的整环 $E$ 和子图 $D$，使 $C_D(X)$ 有固定正下界，(3) 方括号对每个固定 $j$ 同时趋零。确实按入图概率上界 $\rho_*\to0$ 取 $w_D=\Pr(\mathscr D=D)/\rho_*$，于是对应均值至多 $C_{j,C_0}\rho_*$。可用一列可和的固定正权再对 $j$ 求和，权按常数缩小，最后选一份实现。

在这列图上，更具体有
$$
 \begin{aligned}
   \sup_{a,b,u}\big\|\mathcal L(Z_D\mid A=a,B=b)
          -\mathcal L(Z_D\mid A=a+u,B=b+u)\big\|_{\rm TV} &\longrightarrow0,\\
   \sup_t\big\|\mathcal L(W_D\mid X\cdot\delta=t)
               -\mathcal L(W_D\mid X\cdot\delta=-t)\big\|_{\rm TV}
                &\longrightarrow0 .
 \end{aligned}                                                       \tag{4}
$$
此处上确界可先限在端角差与 $\pi$ 保持固定正距离处。确实两角先验密度只依赖角差，恰为单角先验密度 $q(t)$。由角配分及零点乘积，$q(t)$ 在该范围一致远离零。例如双角实验固定角后的读数律对原读数律的密度是 $f_D(a,b)/q(a-b)$。直接由 (3) 得去掉邻域后的结论。

为包含相反端角，给出一致下界的补充。取 $\tau=\mathcal T_E$。若只知道 $\tau$ 有界，角配分的单个零点可以从左侧靠近 $-1$，上引乘积本身未给 $q(\pi)$ 的一致下界。以下在当前的完整环中用两段接线。以中间壳为一枚自由角，壳内增边至锁定，按[相位比较](../../lee/phase/rayleigh.md#任意偏移的比较)，固定角差的配分与同向配分之比只减。锁定后两段条件独立，每段两端的相对角曲率由 H 一致上盖，因两段厚度仍有固定正比例。分别写两段的角配分除以各自同向值为 $\phi_1,\phi_2$，均至多一。对任一 $|t|\le\pi$，取中间角在 $t/2$ 附近固定小区间，每段角差离 $\pi$ 均有固定距离，故
$$
    \frac{\int\phi_1(u)\phi_2(t-u)\,du}
         {\int\phi_1(u)\phi_2(-u)\,du}\ge c>0 .
$$
因此原环的配分比在所有角差上也有该下界。归一后 $q(t)$ 只增，证得 (4)。这只比较角度指定时的**观测律**。没有证明它们能对原环与稀疏子图的真实端间二点给出足够的反向区别。
