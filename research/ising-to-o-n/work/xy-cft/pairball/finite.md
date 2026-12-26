# 有限自旋只剩二及临界负矩

**条件推导，待复核。** 沿用[轴值公式](bridge.md)的 W、H、单盒 (P)、磁四点共形和 $B_{\rm mag}=0$。若真实应力的螺旋度二与磁对之间只有有限种三维初级自旋 $j$ 有非零配对，则它们只能有 $j=2$。每个自旋上允许无穷多个维数。以下还给出留在二时的额外约束，未从实际模型证明自旋种数有限。

## 有界性排除高次多项式

假定最大的活跃自旋为 $J$。记 $\beta=\sqrt{1-z^2}$，在[光面密度](profile.md)上取
$$
            L(z,t)=\beta\,\rho_z(\beta t),\qquad t>0 .
$$
令 $D_t=t\partial_t$，$P_j$ 表 Legendre 多项式，$w_{\lambda j},L_\lambda(a)$ 用[轴上公式](../pairsector/slope.md#满足的方程)的记号，$\lambda$ 是三维初级维数。置
$$
 \begin{aligned}
       B_j(a)&=\sum_\lambda w_{\lambda j}L_\lambda''(a),
                \qquad A=\sqrt{1+t^2},\\
       \mathcal B(z,t)&=\sum_{j\le J}
             \int_A^\infty B_j(a)\,
             \Re P_j''\!\left(az+i\beta\sqrt{a^2-A^2}\right)
                                  \frac{da}{\sqrt{a^2-A^2}} .
 \end{aligned}
$$
则
$$
              L(z,t)=-\tfrac1{16}(D_t+1)(D_t+3)\mathcal B(z,t).
                                                                    \tag{1}
$$
因此对每个 $t>0$，$L$ 是 $z$ 的次数至多 $J-2$ 的偶多项式。

确实，用[七维方程 (4)](../pairsector/slope.md#满足的方程)，在[光线积分的坐标](abel.md#沿零向量取旋度)中
$$
    \frac{P}{R^4}
        =-\tfrac14\left(-4\partial_u\partial_v+
                        \partial_y^2+\frac4y\partial_y\right)
                     \frac{\sum_j B_j(a)P_j''(c)}{a^2-c^2}.
$$
对[两条复曲线 (5)](abel.md#两条复曲线)作 $v$ 积分。该处的延拓论证对有限自旋和照用，因为 $c$ 只出现在多项式及 $a^2-c^2$ 分母中，而 $a>1$ 上各径向和绝对局部一致。每个活跃 $j$ 的最小活跃维数 $\lambda_j>j+1$，在无穷远
$$
     B_j(a)=c_j a^{-\lambda_j-1}(1+o(1)),\qquad c_j\ne0 ,
$$
使得曲线尾端上被微分的分式为 $O(|a|^{j-5-\lambda_j})$，可取固定阶导数。相同渐近来自[径向积分 (2)](axis.md#固定自旋)。因此积分对 $\partial_v$ 项为零，对分式本身为 $4i\mathcal B(z,t)/\beta$。由[光线上的旋度 (4)、(6)](abel.md#沿零向量取旋度)消去 $i$ 及 $\beta$ 得
$$
       \partial_t L=-\frac{t}{16}(D_t+3)
                              (\partial_t^2+4t^{-1}\partial_t)\mathcal B .
$$
用 $(\partial_t^2+4t^{-1}\partial_t)=t^{-2}D_t(D_t+3)$ 即得 (1)。积分常数由 $L$ 可积和 $\mathcal B$ 在无穷远的衰减给出。后者按 $a=A\cosh s$ 换元为 $O(A^{j-3-\lambda_j})$ 的有限和，固定阶 $D_t$ 导数同样成立。

另一方面，(1) 的多项式必须为常数。写[磁一次密度 (2)](profile.md#正剖面及恢复)的两正参数为 $r,r'>0$，以区别于几何 $a$。固定 $1/r+1/r'$ 后，按该文的[相似换元 (4)](profile.md#正剖面及恢复)，
$$
           (rr')^\Delta \rho(r,r',V;0,0;y)
$$
关于 $z=(r'-r)/(r+r')$ 也是次数至多 $J-2$ 的多项式。具体在该处将 $\rho_z(y_0)$ 换成 $\beta^{-1}L(z,y_0/\beta)$，$y_0/\beta=y\sqrt{(1/r+1/r')/V}$，其余因子不再依赖 $z$。对 $V$ 作 Laplace 恢复，对 $y$ 作 Fourier 恢复，得
$$
              \langle g_{x'},M(h)g_x\rangle
$$
在 $x+x'$ 固定时是 $(x-x')/(x+x')$ 的同阶多项式，适用于每个有界连续 $h$。这里两次恢复可逐一应用于多项式插值的有限线性关系，因而无须对反演过程求导。沿 $x=s+i\theta,\ x'=s-i\theta$ 的延拓应取
$\langle g_{\overline{x'}},M(h)g_x\rangle$，积分对 $x,x'$ 在右半面全纯。两高斯范数始终等于 $\|g_s\|$，所以该多项式在虚轴有界，只能为常数。于是[一次压缩的等价条件](profile.md#自相似横向剖面)给 (5)，即 $L(z,t)$ 不依赖 $z$。

若 $J>2$，取 (1) 中 $z^{J-2}$ 的系数。$\mathcal B$ 的此系数只能是 $t^{-1}$ 和 $t^{-3}$ 的线性组合，由此前的大 $t$ 衰减必须为零。但其积分中除 $B_J(a)$ 外的角因子为一份正常数乘
$$
       \tfrac12\left[(a+\sqrt{a^2-A^2})^{J-2}
                       +(a-\sqrt{a^2-A^2})^{J-2}\right] .
$$
它严格正，而 $B_J(a)$ 在充分大 $a$ 上严格同号。取 $A$ 大即矛盾。故得所称有限自旋结论。

## 一份负矩必须有限

此时用[纯自旋二的 Abel 公式](abel.md#结论)的 $f$ 和[对角概率](profile.md#自相似横向剖面) $\nu$。记 $\mathcal Q=4\Delta/\pi$，$d=\Delta-1/2$。有
$$
 \boxed{\qquad
     N:=\int |\sigma|^{-2d}\,d\nu(\sigma)<\infty,\qquad
     \frac{f(0)}{\mathcal Q}=\frac{\cos(\pi d)}{1+2d}\,N .
 \qquad}                                                           \tag{2}
$$
$f(0)$ 是从右半面取得的极限。先对 $a>1$ 取 $\ell_0$ 的[超几何表示 (8)](profile.md#自相似横向剖面)，置 $\lambda=\sigma^2/(1+\sigma^2)$，以 $\theta$ 表参数 $(d,1/2-d)$ 的 Beta 随机变量。由 Euler 积分式及 Abel 逆式，
$$
    \frac{f(a)}{\mathcal Q}=
         \int \frac{d\nu(\sigma)}{(1+\sigma^2)^d}
        \mathbb E_\theta\left[
          \frac{a^3}{(1-\lambda\theta)^{1/2}
                     [a^2(1-\lambda\theta)+\lambda\theta]^{3/2+d}}
                         \right].                                  \tag{3}
$$
确实，对 $x>a^2-1$ 积分时，含 $x$ 的两项为
$(1+x(1-\lambda\theta))^{-2-d}(x+1-a^2)^{-1/2}$，积分给
$\mathrm{Beta}(1/2,3/2+d)$ 乘式中两项分母的倒数。代入常数即得 (3)。

(3) 右侧在 $\Re a>0$ 全纯，分支取在正实轴为正。任一内紧片上方括号中的复二次因子一致远离零，且
$$
        \mathbb E_\theta(1-\lambda\theta)^{-1/2}
                         =(1-\lambda)^{-d}=(1+\sigma^2)^d
$$
由二项式和 Beta 矩即得。因此 (3) 也是从 $a>1$ 到右半面的解析延拓。在上半部它与[固定自旋零端界 (4)](axis.md#自旋二的一个标量)所用延拓一致。沿 $a$ 逼近零时可取第一象限中一条固定射线，例如 $\arg a=\pi/4$。也可直接在正虚轴 $a=i\sinh u$，$u>0$，用该页上盖取得连续的边值。

这里需从复向的有界性得到正实方向的控制。取充分小的固定 $0<\vartheta<\pi/(6+4d)$。沿 $a=\epsilon e^{i\vartheta}$，(3) 方括号内的相位介于 $-2d\vartheta$ 与 $3\vartheta$ 之间，实部至少为模的固定正比例。模又不小于把 $a$ 换成实数 $\epsilon$ 时的实值。由[固定角域的零端上盖](axis.md#固定自旋)知 $f(\epsilon)$ 一致有界。

对实 $a\downarrow0$ 和 $\lambda>0$，在 (3) 的 $\theta\le1/2$ 部分换元 $\theta=a^2 t/\lambda$，按 $t^{d-1}(1+t)^{-3/2-d}$ 支配，极限为
$$
              |\sigma|^{-2d}\,
                 \frac{\mathrm{Beta}(d,3/2)}
                      {\mathrm{Beta}(d,1/2-d)} .
$$
这里已包括外面 $(1+\sigma^2)^{-d}$。$\theta>1/2$ 部分对固定 $\lambda>0$ 极限为零，且由上述 Beta 矩上盖为 $C a^3(a^2+\lambda)^{-3/2-d}\lesssim\lambda^{-d}$。在 $\sigma=0$，积分核为 $a^{-2d}$。先用 Fatou 得 $N<\infty$，再由这两份可积支配取极限，Beta 比为 $\cos(\pi d)/(1+2d)$。同一支配在任何闭含角域 $|\arg a|\le\pi/2-\epsilon_0$ 内只付固定常数，故与前述复向零端值一致。由此证明 (2)。

## 对实际半径的限制

用 $J$ 表[对数半径的等距嵌入](../atlas/causal.md#有方向的嵌入)，可将 (2) 用于全光面测度本身，
$$
      \|\widehat R^{-d}Jv\|^2
                    \le N\|R_1^{-d}v\|^2,\qquad
       \mathbf1_{\{\widehat R=0\}}J=0 .                             \tag{4}
$$
确实，在每个光面谱点上对中心化概率 $d\mu/p$ 的平方位置用 $x^{-d}$ 的凸性，再取 (6) 的压缩即可，先用 $(x+\epsilon)^{-d}$ 后送 $\epsilon\to0$。右端有限的输入稠密，故第二式对全一次空间成立。于是 $u(z)$ 有到 $\Im z>-d$ 的有界全纯延拓，上盖 $\sqrt N$。具体对 $e^{-dx}Je^{dx}$ 使用同一半轴因果嵌入证明，其实轴以上的乘子为 $u(z-id)$。原来的谱序及缩放交织在共轭后保持，(4) 保证它为有界算子。又 $N\ge1$ 由 $\int\sigma^2d\nu\le1$ 和 Jensen 得到。本结论本身没有证明 $u$ 为常数。
