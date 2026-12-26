# 每一步配分密度的阻尼比较

**研究推导，待复核。** [逐站解除](release.md)能跨整数周期比较，但在每层重作会让常数依赖最细高度 $N$。以下保留 GG 原来的站点密度。只用块比较来传递这个密度的**值差**，并用五倍细化补回指数率的损失。

## 输入和密度

沿用[带孔积分](../current/patch.md#结论)的高层参数和[真实高层标签](release.md#真实高层标签满足块比较)的输入。选定 $B$ 及充分大的 $K'$，停止高度 $h$ 充分大，$h<i\le N$。令 $a_i=d5^{-i}$，$g_i=e\sqrt{a_i}$，$\ell_i=-\log g_i$，$P_i=9(K')^2\ell_i^8/8$。距离 $d_i$ 按第 $i$ 层的格步计。以下 $C,c$ 与 $i,N$、体积、孔形及保留数据无关。环面边长在 $h$ 层已充分大，所需下界只依赖 $h$ 及先选常数。

给定第 $i-1$ 层输入和保留数据，真实单步由[未移心标签](history.md#保留一步读数) $l$ 生成。补虚设标签，记 $\eta=l-s$，$s=\mathrm{shf}$ 在虚设坐标上取零。实际乘积窗在 $\eta$ 中包含半径 $P_i/3$ 的立方体，包含于半径 $P_i$ 的立方体。令 $\mathbb E_\tau$ 用全窗和负对数
$$
 V(l)+\frac{\tau}{2}|\eta|^2,\qquad
 V(l)=\mathrm{const}+\frac12(\eta,H\eta)+R(\eta),\qquad \tau\ge0 .
$$
$H$ 的正谱下界、矩阵元指数尾及 $R$ 的一站、二站振幅用[式 (4)](release.md#真实高层标签满足块比较)。取 $m_x\le5$ 为站 $x$ 的实标签数，$\eta_x$ 收集这些分量。按 [dnS](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperRegF.lean#L104-L124) 和 [densF](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperEni.lean#L135-L140)，该步加到父站上的细站密度就是
$$
 D_i(x)=\frac12\int_0^\infty f_x(\tau)\,d\tau,\qquad
 f_x(\tau)=\frac{m_x}{1+\tau}-\mathbb E_\tau|\eta_x|^2 .             \tag{1}
$$
下面的比较全在实正密度上进行。

## 大阻尼尾

有
$$
                |f_x(\tau)|\le C(1+\ell_i)^C(1+\tau)^{-3/2}.        \tag{2}
$$
要点是[原点混合差分](history.md#高度增大时的单步误差)中有标签振幅。具体说，把 $R$ 展成原点 $q$ 与非空集 $A$ 的项，每项绝对值至多
$$
 C g_i^{|A|/4} e^{-c\,\mathrm{net}(q,A)}
                       P_i^{-1}\sum_{z\in A}|\eta_z|.
$$
置 $\eta_x=0$ 时恰删去含 $x$ 的项。留一半网络长度给 $d_i(x,z)$，按从 $x$ 开始的遍历次序对 $q$ 及其余站求和，每个大小的计数至多指数增长。因此置零前后余项差的绝对值同时有上界
$$
                 Cg_i^{1/4},\qquad
                 C\sum_z e^{-c d_i(x,z)}|\eta_z| .                 \tag{3}
$$

只需证 $\tau\ge C(1+P_i)^2$ 的情形，其余由窗口直接得。给定 $x$ 外部，以 $m_x$ 维高斯 $G_\tau$，协方差 $\tau^{-1}I$，作条件参考。记 $u=\eta_x$，$L(u)=V(l)-V(l|_{\eta_x=0})$。窗内由二次型的行和界及 (3) 的第一界，
$$
         |L(u)|\le C\big(|u|^2+P_i|u|+1\big).
$$
缩放 $u$ 后，条件归一因子 $\mathbb E_{G_\tau}[\mathbf1_{\mathrm{窗}}e^{-L}]$ 有正的统一下界，且条件各阶绝对矩至多 $C_k\tau^{-k/2}$。故无条件也有同样的矩界。再比较二阶矩，用
$$
 |e^{-L(u)}-1|
   \le C e^{C(|u|^2+P_i|u|)}
       \left(|u|^2+P_i|u|+
                   \sum_{z\ne x}e^{-c d_i(x,z)}|\eta_z|\right),
$$
这里改用 (3) 的第二界。乘 $||u|^2-m_x/\tau|$ 后对 $G_\tau$ 积分，窗外只丢一个高斯尾，最后对外部取真实平均。上式的和由外部一阶矩付出 $C\tau^{-1/2}$，总差至多 $C(1+P_i)\tau^{-3/2}$。把 $m_x/\tau$ 换为 $m_x/(1+\tau)$ 即得 (2)。

## 两份背景

取
$$
 \beta_i=b(1+\log(2+\ell_i))^{-6},\qquad
                         \beta_i\ge0.95\beta_{i-1}.                 \tag{4}
$$
$b>0$ 充分小，$h$ 充分大。对同一保留站集和相同未移心窗的两份背景，设 $E$ 为一批站，$s=s'$ 在 $E$ 外成立，且对所有站 $z$ 有
$$
 \min\{1,\operatorname{osc}_z(V-V')\}
                    \le C e^{8\ell_i} e^{-0.9\beta_i d_i(z,E)}.     \tag{5}
$$
振幅按未移心坐标比较。则
$$
 \boxed{\quad |D_i(x)-D'_i(x)|
       \le C(1+\ell_i)^C e^{8\ell_i/3}
                              e^{-0.30\beta_i d_i(x,E)} .\quad}     \tag{6}
$$

确实，[块比较](bath.md#引理)可取权速率 $2\beta_i$、前因子 $C(1+\log(2+\ell_i))^{18}$。按该证明取缓冲宽度 $r$ 为常数倍 $1+\log(2+P_i)$，块半径 $(r+1)^6$，前因子至多常数倍块体积。所需环面边长条件在所有 $i$ 同时成立。加阻尼不减强凸下界，不改异站 Hessian 和余项，故对 $\tau$ 一致。该证明末步的块核总变差至多一，亦至多常数倍块内逐站振幅和，故右边各振幅均可截于一。这样 $E$ 上的额外阻尼差无需另估。

若 $x\notin E$，两份读数 $|\eta_x|^2$ 相同，只有一站振幅 $O(P_i^2)$。由 (5) 和块比较，
$$
 |f_x-f'_x|\le C(1+\ell_i)^C e^{8\ell_i}e^{-0.9\beta_i d_i(x,E)} .
$$
权的卷积只耗 $C\beta_i^{-3}$。$x\in E$ 时由窗界同样成立。最后与 (2) 取小并积分，用
$\int_0^\infty\min\{u,(1+\tau)^{-3/2}\}\,d\tau\le3u^{1/3}$
即证 (6)。[下一步](cascade.md)会对 (5) 作从细到粗的归纳。
