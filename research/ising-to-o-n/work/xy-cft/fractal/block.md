# 有旧磁窗时直接稀释整张真壁

**条件推导，待复核。** 三维零场自由 XY 取 $\beta_\chi$，[W](../normalization.md) 及 [H](../../os/vector/twist.md)。将[整盒的磁窗替换](../transmission/magnetic.md)与[有壁缓冲估计](buffer.md)合用，允许此前留下的弱磁窗进入两壁之间，且长度比可以小于任意固定格距幂。写 $q=2\Delta,\ e=D_2-\Delta$。

## 两个大参数

用 $R$ 为全局半径，$N=R/r$ 为从初始格盒尺度到全局的比，$r\ge1$ 为整数。要求
$$
       \log N\ge A_0\sqrt{\log(2+R)} .                              \tag{1}
$$
$A_0$ 取足够大的固定数，允许依赖下文有限多个严格不等式的余量。下文各个固定阶矩的次数也可先固定。若取 $\log N/\sqrt{\log R}\to\infty$，则每个固定阶的一切次幂损失均为 $N^{o(1)}$。若只用 (1)，对任意预先指定的 $\eta>0$，增大 $A_0$ 可使这些损失至多 $N^\eta$。

令 $T$ 是 $Q_R$ 内全部真角或其私有读数。把全部新旧观测、内外壁及历史的支撑限在 $U=Q_{\lfloor7R/2\rfloor}\setminus Q_{\lfloor3R/2\rfloor}$。历史可以用其中任意私有随机数，但不能与 $T$ 共享噪声。$U$ 的真角也简记为 $U$。由[真实边缘下的可积性 (2)](../../ising-ii/compact.md#真实边缘下的可积性)，
$$
                    \int D^{3/2}\,d\mu_T d\mu_U\le C,\qquad
           D=\frac{d\mu_{T,U}}{d\mu_T\,d\mu_U}.
$$
两处读数都可保留整张原角，由固定比例切口和 H 即够。任取由 $U$ 及私有随机数生成的事件 $E$ 和报告 $F,G$，则
$$
      \boxed{\qquad
        \Pr(E) I(T:F\mid G,E=1)\le C\Pr(E)^{1/2}.
            \qquad}                                                \tag{2}
$$
事实上先把 $G$ 一起加入第二端，再把报告换为全部 $U$ 及其随机数，以 $\mu_T$ 代替 $E$ 内的第一边缘只会多付相对熵。因而左边至多 $\mathbb E[\mathbf1_E\log D(T,U)]$，由正部的二阶矩及 Cauchy 得到 (2)。这一步避免用 $R^3$ 估坏输入通道的容量。

## 一次替换

用[一步几何](relay.md#一步的几何和历史)的内壁 $X$、外壁 $Z$、参考点 $o$、旧报告 $Y$。改成以下尺度
$$
 s\asymp rN^x,\qquad D_0\asymp rN^{x+h-\sigma},\qquad
 l\asymp rN^{x+\epsilon h},\qquad
 \omega_*=N^{-\Delta\epsilon h/2},\qquad 0<x+h\le1 .
$$
内壁在 $o+Q_s$ 中，外壁距 $o$ 至少 $2D_0$，$h>0$，$0\le\sigma<(1-\epsilon)h$，$0<\epsilon<1$。仍用试读线性窗 $B$ 和以前的 $Y$，唯一的变化是[有壁估计 (1)、(6)](buffer.md#条件与结论)的幂和窗数上界都改用 $N$。算截断误差时，$\lambda_i$ 可增至 $R$ 的固定幂。确实该证明中每个越界指标付的多项式改为 $\exp(O(\log R))$，由 (1) 仍被 $\exp(-cN^{b^\prime/2})$ 吸收。各旧窗在 $X$ 的一侧，旧报告不碰两壁。

令 $V$ 是外壁 $Z$ 及其外部在 $U$ 中的任意历史，令 $A$ 是 $X$ 内部及其真壁的任意报告，可以就是内盒全部真角。各自可使用 $Y$。只要
$$
                 \kappa h<\min\{2e((1-\epsilon)h-\sigma),\, b/2\},
                                                                    \tag{3}
$$
就对预定的任意 $K>0$ 有
$$
 \boxed{\quad
  I(T:A\mid V,Y)
    \le (1-\rho) I(T:B\mid V,Y)+\rho I(T:Z\mid V,Y)+C_K N^{-K},
               \qquad \rho=N^{-\kappa h}.
        \quad}                                                     \tag{4}
$$
旧报告为空时 (3) 中可去掉 $b/2$。即独立地按 $\rho$ 给整壁，否则只给磁窗。这里不用对 $A$ 假定密度界。第一项系数还可缩小到 $N^{-\Delta\epsilon h+o(1)}$ 乘 $N^\eta$，$\eta>0$ 任意预定，另取 $A_0$。

## 检查长度比的限制

[整盒的核估计 (2)–(3)](../transmission/magnetic.md#外壁的一阶响应)原取长度比至少为外半径的固定正幂。下面直接核算这里需要的版本。用 $o+Q_l$ 的真角表 $C$ 和 $\partial(o+Q_{D_0})$ 的真角表 $H_0$，暂令 $M=D_0/l$。取 $h_l$ 为把 $H_0$ 接成一枚自由角后的一荷向量密度。对任一固定 $p<\infty$ 和 $\eta>0$，(1) 中 $A_0$ 充分大时，存在 $|g|\le1$ 的二维外表函数，使
$$
 \begin{gathered}
   \left\|H^2\big(\mathcal L(C\mid H_0),
        (1+2 h_l^{\mathsf T}g(H_0))\mu_C\big)\right\|_p
                           \le N^\eta M^{-2e},\\
   \|h_l\|_\infty\le N^\eta M^{-\Delta},\qquad
   \|E[h_l\mid Q_s]\|_\infty\le N^\eta(s/D_0)^\Delta .
 \end{gathered}                                                     \tag{5}
$$
$\mu_C$ 为原真边缘，$H^2$ 为平方根密度差的二阶积分。$E[h_l\mid Q_s]$ 表向内盒真角投影。这里及以下 $N^\eta$ 可吸收固定倍数。

* 由[接线谐波 (1)](../channel/mesoscopic.md#接线的二次谐波)，所需 $u=s,l$ 均有
$$
 c\,\frac{a_{D_0}}{a_u}\le\tau_1(u,D_0)
    \le L(u)\frac{a_{D_0}}{a_u},\qquad
 \tau_2(u,D_0)\le L(u)\frac{b_{D_0}}{b_u},\qquad
                         L(u)=\exp(C\sqrt{\log(2+u)}).
$$
两单位正规变化，故右侧比值为 $(u/D_0)^\Delta N^{o(1)}$ 和 $(u/D_0)^{D_2}N^{o(1)}$。这里须先取**两尺度比**，不能用单个半径上的 $R^{o(1)}$。由 (1)，$L(u)$ 至多 $N^{\eta'}$，$\eta'>0$ 可预先任取，第二行的两个界遂由接线首荷上界及投影相容性得到。
* 在[首荷主积 (4)](../replica/block.md#逐外表控制首荷主积)中，用稍大的 $u'=l M^\theta$，先按 $\eta$ 取固定小的 $\theta>0$。因为 $M\asymp N^{(1-\epsilon)h-\sigma}$ 是 $N$ 的固定正幂，$\tau_1(l,u')\to0$，只须 $\eta'$ 远小于 $\theta((1-\epsilon)h-\sigma)\Delta$。所以该文的接线密度仍可用二上界。由[完整外部高矩 (4)](../channel/mesoscopic.md#完整真角外部的任意阶)及 $1\le K_0\le1+C\tau_2(l,D_0)$，以该文 $v_0$ 和模板常数 $K_0$ 有
$$
              \|1-v_0/K_0\|_p
                  \le C_p N^{\eta'+o(1)} M^{-D_2(1-\theta)} .
$$
* 按[完整首荷的平方根比较 (4)](../replica/entropy.md#先保留完整首荷再对字母取条件)，零频用该文 (3) 的 $C_p M^{-2}$，这个界只需 H 和固定比例以上的分离。首荷误差用
$$
 C_p\frac{\tau_2(l,D_0)}{\tau_1(l,D_0)^2}\|1-v_0/K_0\|_p
          \le C'_p N^{2\eta'+o(1)} M^{-2e+D_2\theta}.
$$
高次项用 $C\tau_2(l,D_0)^2$。先固定 $\theta$ 充分小，再固定 $\eta'$ 更小，因 $e<1$，即得 (5) 第一行。此处使用的是[有密度分母的逐模板行列式](../report/wire.md#两种频率在同一实内积表中)，没有用一阶变差去估首荷的平方根损失。

## 增加旧回答

给定 $H_0$ 后 $Z$ 在其外侧。将 (5) 第一行按原律从 $H_0$ 再条件到 $Z$，用平方 Hellinger 距离的联合凸性，令 $g_0(Z)=E[g(H_0)\mid Z]$。把内端投到 $X$，主密度变为
$$
             1+2 h_X^{\mathsf T} g_0(Z),\qquad h_X=E[h_l\mid X].
$$
$X$ 在 $Q_s$ 内，所以 $h_X$ 也有 (5) 的较小上界。由[内壁估计 (5)](buffer.md#新壁可以在观测后使用)，再给 $Y$ 后，除去任意负幂小的 $(Z,Y)$，真实内壁律的变差改动至多 $4N^{-b/2}$。这也上界平方 Hellinger 距离。由 (3) 先选 $\kappa'>\kappa$ 仍满足 (3)，再取 $\eta$ 足够小和 $p$ 足够大，则除去概率至多 $C_K N^{-3K-6}$ 的坏集，
$$
 H^2\big(\mathcal L(X\mid Z,Y),
          (1+2h_X^{\mathsf T}g_0(Z))\mu_X\big)
                            \le N^{-\kappa'h}.
                                                                    \tag{6}
$$
可预先在 (3) 再留小的余量，以吸收固定常数。(5) 所用的 $p$ 此时已经固定，故可以回选 $A_0$。

对试读输出 $B$ 取统计量 $y_B/\sqrt2$，其模为一，记
$$
           M_*=\sqrt2\,\mu([U_*]h_l^{\mathsf T}).
$$
同样从 (5) 投影，未给 $Y$ 时统计量的条件均值与 $M_*g_0(Z)$ 之差至多两倍 Hellinger 距离。再用[试读估计 (7)](buffer.md#同时试读一枚较大的磁窗)，因此在相同精度的好集上，给 $Z,Y$ 后的均值与此主项相差至多 $C N^{-\kappa'h/2}$。由[正常磁窗计算 (4)](relay.md#一阶的共同系数)，
$$
  \|M_*^{-1}\|_{\rm op}\le C a_l/(\omega_*a_{D_0}),\qquad
   \|h_X\|_\infty\,\|M_*^{-1}\|_{\rm op}
           \le C N^{\eta+o(1)}(s/l)^\Delta/\omega_*
           =C N^{-\Delta\epsilon h/2+\eta+o(1)} .
$$
截断误差仍为 $N$ 的任意负幂。将 $\eta$ 再取小确保最后一式趋零。

在每个给定的 $Y$ 下用[平方响应比较 (3)](../transmission/compare.md#平方响应比较)，小端为 $X$，参考为 $\mu_X$，向量为 $2h_X$，取该文的 $\delta=1/16$。由 (6)，好输入上 $B$ 的系数为 $o(1)$，$Z$ 的系数为 $O(N^{-\kappa'h})$。先加好坏位，再去掉它至多另付常数倍二元熵，按 $Y$ 平均后由熵的凹性计。坏分支本身用 (2)。于是两系数分别可取 $1-\rho,\rho$，加法误差至多 $C_K N^{-K}$。给定 $X,Y$ 后内盒全部真角与外端独立，因为既有报告没有跨 $X$，故 $A$ 的费用由 $X$ 支配，得 (4)。这一处不要求 $A$ 自己的密度有正下界。

## 从格盒开始的稀释

取[逐档稀释](thin.md)的 $d,\kappa,x_f,x_j,h_j$，仍记 $a=1-d/3$。在 $Q_{3R}\setminus Q_{2R}$ 取初始中心，间距至少 $c rN^a$。第 $j\ge1$ 档格网改用边长 $2^{\lfloor\log_2(rN^{x_j})\rfloor}$，各中心离相应真壁至少 $rN^{x_j-\sigma}$。初始报告 $A_S$ 可在每个中心取半径 $r$ 的全真盒。对各初始中心独立逐档保留，成功率 $N^{-\kappa h_j}$，第一次失败时只给出一枚上述磁窗，$l_j\asymp r N^{x_j+\epsilon h_j}$。记全表为 $\mathcal B$，含独立公开计划。对不进入所用最大档盒的旧历史 $V$，在本页 (1) 的范围，
$$
       \boxed{\qquad
       I(T:A_S\mid V)\le I(T:\mathcal B\mid V)+C N^{-\zeta},
           \qquad \zeta>0 .
         \qquad}                                                   \tag{7}
$$
可预先给每座初始盒取任意私有报告，再由数据处理即得同一上界。

说明全部尺度的改变。几何中的半径 $R^t$ 换为 $rN^t$，各计数界只涉及半径比，故[计划中的局部计数](thin.md#计划中的局部计数)逐式换底为 $N$。要在所有位置验证计数时，用步长 $r$ 格网作中心即可，半径至少 $r$，任意所需盒都可放大常数倍移到这张格网。于是只须按 $C N^3$ 个中心取并。各线性窗系数有
$$
         a_r\lambda_i\le N^{\Delta x_j+O(\epsilon)+o(1)}
$$
于第 $j$ 档。给壁后的均值上界、窗间二点分别多一份、两份 $a_r$，所以[旧磁窗的计数 (5)–(6)](thin.md#当前墙内的旧磁窗)仍成立，因子 $a_r$ 全消去。用同文选出的 $b>0$，再减小 $j\ge1$ 的步宽使 $\kappa h_j<b/2$，最后减小 $\sigma$。每档 (3) 可行。取 $K>d+3$，预先选好各步的误差矩和共同的 $A_0$。

现在每次 (4) 在成功时只给出整座母盒的真壁，等待下一次替换，失败时只留磁窗。其余[逐项相加和坏计划](thin.md#在同一张表上迭代)的证明不变，最后保留任一活跃壁的概率至多 $C N^{d-\kappa x_f}$。在这些坏分支上可直接用 $I(T:U)\le C$。这证明 (7)。
