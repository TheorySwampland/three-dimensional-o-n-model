# 保留同号切片的宽纪录初值

**研究推导，待复核。** 取[分离磁腿](spaced.md#结论)的三维最近邻零场球面、固定有限 $N\ge3$、偶周期磁化率端点先取周期热力学极限及 W。沿 $3/2<\rho<2$ 宽二荷纪录。以下给出一个适用于普通二点平方谱和发散的标记估计。先保留一张四阶切片，以便把对它的额外幂和其他估计分开。

## 结论

记 $Y,K,v,\eta,n$ 如[主窗单位](spaced.md#结论)，空间立方盒记作 $D$。取固定内闭盒 $\Omega\Subset D$ 作自由磁腿区域。取时间方向 $e$，
$$
   U=(-\mathrm iY^e,Y^\perp),\qquad A=\pi UU^\top,\qquad
                   X=F^\top U .
$$
$\pi$ 为原场期望。标记 $F$ 在每一处可取任意复色，$|F_i|\le C/\sqrt n$。在 $\Omega$ 的某个固定邻域上要求[各阶差分界 (1)](many.md#结论)。取
$$
       D_F=\eta^{-2}\kappa(U_\Omega,U_\Omega,X,X),\qquad
       \ell(u)=\pi\exp\{u X/\eta-u^2 F^\top A F/(2\eta^2)\}.
$$
$D_F$ 含两根自由腿，用 $|\cdot|$ 取逐项模。则有 $\sigma>0$ 使
$$
            \|D_F\|_{\rm HS}\lesssim1,\qquad
            \||D_F|\|_{\rm op}\lesssim\eta^\sigma .
                                                                    \tag{1}
$$
取任意列 $z$ 支在 $\Omega$，在全盒上延零，令
$$
 \begin{aligned}
   \mathcal T(u,z)&=\pi\exp\{w^\top U-w^\top A w/2\},
                                   &w&=uF/\eta+z,\\
   \mathcal R(u,z)&=\ell(u)\exp\{u^2 z^\top D_F z/4\}.
 \end{aligned}
$$
写 $J=\log(1/\eta)$。则有 $r>0$，对所有固定非负整数 $k$ 和任意 $M>0$，
$$
 \boxed{\quad
   \left(\sum_{j\ge0}\frac{r^j}{j!}
      \left\|\left.\partial_u^k\partial_z^{\otimes j}
               (\mathcal T-\mathcal R)\right|_{0,0}\right\|_{\rm HS}^2
               \right)^{1/2}=O_{k,M}(J^{-M}) .
      \quad}                                                       \tag{2}
$$
$r$ 可独立于 $k,M$ 和标记的差分常数选择。前 $k$ 枚标记可由极化分开。先证明保留切片的 (2)。再由[整盒四阶切片 (2)](erase.md#结论)，所有固定 $N$ 都有 $\|D_F\|_{\rm HS}\lesssim\eta^\sigma$，故在同一精度上 $\mathcal R$ 可直接换成 $\ell$。确实固定 $k$ 次 $u$ 导数只会产生有限个含 $D_F$ 的有界次数张量。

## 四阶切片的两种行和

写 $k_0(i,j)=d_{ij}^{-\rho}$，$d_{ij}=(1+|i-j|_\infty)/R$，实际点量换成密度时对每个自由标号乘 $\sqrt n$，以每点 $1/n$ 的测度 $\mu$ 求和。给定任意小 $\epsilon>0$。取非负窗 $f\asymp v$ 在 $\Omega$ 的邻域满足相同差分界。对 $i\in\Omega$，
$$
         0\le S(i,f;f,f)\lesssim_\epsilon
                           n^{-1/2}\eta^{4-\epsilon}.                \tag{3}
$$
这是[单个自由点 (1)](spaced.md#结论)用于 $\kappa(Y_i^1,Y_f^1,Y_f^1,Y_f^1)=-3 S(i,f;f,f)$。标记各色分量可用正窗相加减，例如将 $F$ 的实部或虚部加到足够大的常数窗 $C/\sqrt n$ 上。故在四阶式中作分拆及极化后，两根标记可以分别用这样的正窗，并在同一对内取成相同窗。

对 $B_f(i,j)=S(i,j;f,f)$ 有 $0\le n B_f(i,j)\lesssim1$，且 $n B_f$ 的行积分由 (3) 至多 $C_\epsilon\eta^{4-\epsilon}$。对另一种排列用[交错排列的半正定切片](crossed.md#任意有限分量数)，
$$
     |S(i,f;j,h)|^2\le S(i,i;j,h)S(f,f;j,h)
            \lesssim K_{ij} n^{-1/2} S(f,f;j,f)
            \lesssim_\epsilon n^{-2} k_0(i,j)\eta^{4-\epsilon}.
$$
由[同对及交错排列的平方和](crossed.md#任意有限分量数)知 (1) 的第一式。交错项的算子范数即使取逐项模也由其 Hilbert–Schmidt 额外幂控制。同对项用刚才的行积分作 Schur 估计，故 (1) 第二式亦成立。令 $M_{ij}=n|(D_F)_{ij}|$，不同颜色可先求和。由上述逐项及行界，
$$
                    \sup_i\int M_{ij}^2\,d\mu_j
                                    \lesssim_\epsilon \eta^{-\epsilon}.
                                                                    \tag{4}
$$

## 极点实锥场

先设 $F$ 是实闭锥方向且在各处离锥壁有 $c/\sqrt n$ 的余量，$|F_i|\lesssim1/\sqrt n$。取一组固定的闭锥基来读 $\Omega$ 中的磁腿。对 $|u|\le c_1$ 的实数，以 $\exp(uX/\eta)$ 归一，$c_1$ 是充分小的固定常数。新表有实稳定性。其均值 $m(u)$ 和协方差 $\Sigma(u)$ 以下只读 $\Omega$ 的部分。令
$$
           R(u)=\Sigma(u)-A_{\Omega\Omega}-u^2 D_F/2 .
$$
由[复锥场 (4)](crossed.md#在原点附近用复锥场)知 $\|R(u)\|_{\rm HS}\lesssim1$。单腿的 $q_i=-\kappa(U_i,X,X,X)/6$ 为非负数，按[单个自由点](spaced.md#结论)有 $q_i\lesssim_\epsilon v_i\eta^{4-\epsilon}$。$l_i=-\kappa(U_i,X)\lesssim v_i$。由[单腿交错 (3)](palette.md#同一根场的全部次数)，
$$
        \sqrt n\,|m_i(u)-(u/\eta)(A F)_i|
                             \lesssim_\epsilon\eta^{1-\epsilon}.
                                                                    \tag{5}
$$
另有 $\sup_i\sum_j|\Sigma_{ij}(u)|\lesssim1$。确实锥基下协方差逐项非正，而 $-\kappa_{u}(U_i,X)\lesssim v_i$ 由同一交错式求导即得。$X$ 可扣去固定小倍数的全部基读数乘 $1/\sqrt n$，所余仍在锥内，故有行和界。

为使近碰撞可控，需在[两份实平方 (2)](factor.md#高阶变分)中扣掉二次项再估计。令 $s=u/\eta$，取该处向量 $w+s b+s^2 h(s)$。在原点还有
$$
   |h(s)-h(0)|\le 2|s|\sum_\lambda \lambda^2
                                  \sqrt{r_i(\lambda)r_j(\lambda)}
                        \le 2|s|\sqrt{q_iq_j}.
$$
把平方展开，扣掉至二次的各项，绝对余量至多
$$
      C |s|^3\big(|w|\sqrt{q_iq_j}+|b|P_{ij}\big)
                          +C|s|^4P_{ij}^2 .
$$
其中 $|w|\lesssim\sqrt{k_0(i,j)/n}$，
$P_{ij}\lesssim_\epsilon\eta^{2-\epsilon/2}/n$，
$|b|^2\lesssim \eta^2 M_{ij}/n+C|w|P_{ij}$，都是所引证明中的界。零场反射使一次项为零。合并得
$$
     n |R_{ij}(u)|\lesssim_\epsilon
            \eta^{-\epsilon}\big(1+\sqrt{k_0(i,j)}+\sqrt{M_{ij}}\big).
                                                                    \tag{6}
$$
所有这些估计先对逼近式再过极限，式中只保留原点导数。特别即使 $M$ 的平方集中，也只需其一次积分来估算 (6) 的平方。

## 去掉微观近对

以
$$
   \widehat{\mathcal T}(u,z)=\mathcal T(u,z)
                      \exp\{-u^2 z^\top D_F z/4\}
$$
为母函数，记 $\widehat T_j(u)$ 为在 $z=0$ 的 $j$ 阶张量。对 $j\ge1$，它在实区间是 $\ell(u)$ 乘以按均值 $(u/\eta)AF$ 和协方差 $A_{\Omega\Omega}+u^2D_F/2$ 作排序的矩张量。固定[多点分离 (2)](many.md#结论)允许的 $\gamma$，$\delta=\eta^\gamma$，$\mathcal A_j$ 为到最近一对的距离不超过 $\delta$ 的位置表。则
$$
 \begin{aligned}
   \|\widehat T_j(u)\|_{\rm HS}&\le \sqrt{j!}\,C^{j+1},\\
   \|\mathbf1_{\mathcal A_j}\widehat T_j(u)\|_{\rm HS}
                           &\le \sqrt{j!}\,C^{j+1}\eta^{a_0},
                            \qquad |u|\le c_1,\quad u\in\mathbb R ,
 \end{aligned}                                                       \tag{7}
$$
其中 $a_0>0$。第一项由[稳定矩的全阶界](weight.md#结论)及补回参考修正。第二项用[近碰撞估计 (1)](collision.md#结论)，取
$$
          E=n|\Sigma(u)-A_{\Omega\Omega}|,\qquad L=nR(u).
$$
二者平方积分有界，$E$ 的一次行和由真实协方差及零场协方差控制。所需的逐行平方积分界来自 (4)、(6)，只花 $\eta^{-3\epsilon}$。在 $d\le\delta$ 进一步积分 (6) 的平方，以 Cauchy 估算 $M$ 的一次积分，上界为
$$
                 C_\epsilon \eta^{-2\epsilon}
                        (\delta^{3-\rho}+\delta^{3/2}).
$$
故按 $\rho,\gamma$ 把 $\epsilon$ 取得充分小即可。

复盘上用[允许二点平方和发散的大圆](dense.md#结论)，再乘所扣的二次指数，得
$\|\widehat T_j(u)\|_{\rm HS}\le \sqrt{j!} C^{j+1}\eta^{-j}$。这是在 $s=u/\eta$ 上应用该页，$h=(AF)_\Omega$。因此[实区间取系数](interlace.md#从实区间取固定系数)把 (7) 传到 $u=0$ 的任意固定 $k$ 次导数，右端分别多付 $C_k J^{2k}$，允许统一增大基数 $C$。第二项直接对受限张量取系数即可。

## 全部自由次数

在 (2) 型的加权平方和中先考虑 $\widehat{\mathcal T}-\ell$。取 $r>0$ 足够小，使 $r C^2<1/2$。刚得到的第一项足以将 $j>A_*\log J$ 的平方和开根后压到 $O(J^{-M})$，只需把 $A_*$ 按 $k,M$ 取得充分大。第二项使全部 $\mathcal A_j$ 上的费用满足同一要求。

剩下 $1\le j\le A_*\log J$ 的分离区，每一项直接展开
$\partial_u^k\widehat T_j(0)$。从所扣指数取 $l$ 对，有 $2l\le\min(k,j)$，这些对各付 $M_{ij}$，余下是在 $k-2l$ 个标记上除以 $\eta^{k-2l}$ 的原始 Wick 张量，余 $j-2l$ 枚自由腿。对每对按[分离估计 (2)](many.md#结论)取 $k=j=2$ 给 $M_{ij}\le C\eta$。若 $j-2l>0$，其余张量在每根自由腿乘 $\sqrt n$ 后逐项至多 $C^{j+1}\eta^{(j-2l)/2}$，用同一分离估计。若无自由腿则用 $\ell$ 的固定阶导数有界。全部组合数至多 $C_k(1+j)^k$，故此区总费用也是任意对数负幂。零自由腿已精确扣掉。

最后乘回 $\exp(u^2 z^\top D_F z/4)$，固定 $k$ 下只增加有限多个阶的有界张量外积，至多损失半个半径。极化时围绕常数窗 $e/\sqrt n$ 作小实扰动，在锥内保留固定余量，故上述结论传到所有题设的复标记。所需固定几何基数只来自 (7) 第一项及其中的大圆，可以先将标记归一至统一的逐点界，差分常数只用于第二项和低次分离区。这证明 (2) 的半径声明。
