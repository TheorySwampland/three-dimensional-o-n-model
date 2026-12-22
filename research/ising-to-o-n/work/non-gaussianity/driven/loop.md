# 三色的余圈展开与单臂时间系数相消

**研究推导，待复核。** 取[零场接近](fuse.md)的 $N=3$、W、$1<\rho<3/2$、$A,B,H$、$D,D'$、$v_R$。所有量先固定 $\epsilon$ 取热力学及格距极限，再送 $\epsilon\downarrow0$。在当前半径平方表 $p$，记 $d\Gamma_p[H,H]$ 为 $H^2$ 的普通桥展开，先作 $A^2-2AB+B^2$ 三项，**不**将它当作正测度。所有外腿均含当前实际半径。每项各有一条指定 $Y$ 路，其余的 $X$ 磁腿在本色内任意配对。记 $L=L_Y$ 为这一条 $Y$ 路对 $v_R$ 的时间。主结论是
$$
       \boxed{\qquad
              \int L^n\, d\Gamma_1[H,H]\longrightarrow0
                                  \qquad(n\ge0).
              \qquad}                                               \tag{1}
$$
更强地，在下述任意固定的加权余圈上也成立。并有把一端 $H$ 换成普通 $Y(g)$ 的结论，见末节。这里只做各固定次系数，不用纯张量的指数可积性。

## 指定圈

设图有限，$N=3$，$B(p)$ 为方向配分乘 $\prod_i p_i^{N/2-1}$，向边界外零延拓。令 $R_{ii}$ 为[裸路径测度](../twoplane/tilt.md#负二次势和两条路)在时间表的像，含零步。定义正测度
$$
       \mathcal L(dT)=\frac{\sum_i R_{ii}(dT)}{\sum_i T_i},
                         \qquad \ell(T)=v_R T.
$$
它在零点附近可以有无限质量，只使用带正次 $\ell$ 的积分。取大的 Laplace 参数 $s$，$C=(\operatorname{diag}s-J/2)^{-1}$。有
$$
          \int e^{-sT}\ell(T)^r\,\mathcal L(dT)
                  =(r-1)!\operatorname{tr}[(C\operatorname{diag}v_R)^r]
                         \qquad (r\ge1).                            \tag{2}
$$
确实将分母写成 $\int_0^\infty e^{-a\sum T_i}da$，积分前先按 $s\mapsto s-u v_R$ 取 $u$ 的 $r$ 次导数。对 $C_a=(\operatorname{diag}s+a I-J/2)^{-1}$，所得为 $r!\operatorname{tr}[(C_a\operatorname{diag}v_R)^r C_a]$，正是 $-(r-1)!\partial_a\operatorname{tr}[(C_a\operatorname{diag}v_R)^r]$。

若在 $Y,X,Z$ 的次序分别放二次系数 $u,w,-u-w$，即 $uD(v)+wD'(v)$，则 $Y$ 臂给 $e^{uL}$，$X$ 臂组给 $e^{w L_X}$。余下指定圈的每一枚给测度
$$
          \frac12\sum_{r\ge2}
                  \frac{u^r+w^r+(-u-w)^r}{r!}
                           \ell(T)^r\,\mathcal L(dT).                \tag{3}
$$
对 $j$ 枚有编号的圈取积再除以 $j!$，在读普通磁路以前从 $p$ 中扣除这些圈的总时间 $T_\circ$，乘 $B(p-T_\circ)/B(p)$。这里全是形式级数，任意固定阶只需有限项。证明对 $p$ 作 Laplace 变换，给定二次源，各实色的裸磁路径用相应对角改过的逆阵，按步列的停留时间即得上面两份指数。真空行列式之比的对数为
$$
        \frac12\sum_{r\ge1}\frac{u^r+w^r+(-u-w)^r}{r}
                              \operatorname{tr}[(C\operatorname{diag}v_R)^r] .
$$
一次项为零，用 (2) 反变换即证。对固定阶的绝对收敛及连续性，用每条圈拿出一枚 $\ell(T)/\sum_i T_i\le\|v_R\|_\infty$，余下同[单纯形积分界](../twoplane/tilt.md#负二次势和两条路)。这说明 (3) 也适用于相同格点的多枚标记及任意重合的普通端。

## 有界权和统一控制

对固定列表 $\mathbf r=(r_1,\ldots,r_j)$，$r_i\ge2$，取
$$
  \int_{\mathbf r,F} M(p)=
      \int F(T_1,\ldots,T_j)\prod_i
                \left[\ell(T_i)^{r_i}\mathcal L(dT_i)\right]
                 \frac{B(p)}{B(1)}\, M(p),
                     \qquad p=1-\sum_iT_i .
$$
只在 $p>0$ 上取值。空表表示未加任何圈。$0\le F\le1$ 可随图及 $\epsilon$ 改变，只读所选圈；不得读取随后给定的磁路。定义
$$
       a_{\mathbf r,F;n}=
         \int_{\mathbf r,F}\int L^n\,d\Gamma_p[H,H] .
$$
这些量的绝对积分，即将磁路部分换成 $\Gamma_p[A+B,A+B]$ 的积分，有全部固定阶的一致上界。若另含至少一次 $L_X$ 的幂，则相应绝对积分趋零。

具体地，遇到奇 $r_i$，逐圈用
$$
              \ell^{r_i}\le\ell^{r_i-1}+\ell^{r_i+1} .
$$
这两个次数都是至少二的偶数。对所有 $r_i$ 偶，从 (3) 只取 $w=0$，带 $L^n$ 的这些量是 $\langle(A+B)^2D(v)^{n+\sum r_i}\rangle$ 中固定正系数的项，故一致有界。只带 $L_X$ 的各次绝对积分同理用 $u=0$。还有更强的消失。用 $u=0$，取 $m=1+\sum r_i$。把所有 $X$ 臂的实际时间乘一份后，其积分由 $\langle(A+B)^2 D'(v)^m\rangle$ 控制。该物理矩**趋零**。由[接近论证](fuse.md#磁窗的接近)，接近的各 $X$ 端都只能接回自有标记，之后余端为 $Y$，$D'$ 消去 $Y$；纯 $D'$ 奇数矩为零，因原图交换 $X,Z$。任意更高次的 $L_X$ 再用插值，有混合的 $L$ 幂用同一正积分下的 Hölder。这一步避免从未加圈的单一小量直接换到加圈的图。

## 正性只用于整个平方

对任意 $p>0$、$a\ge0$，
$$
            \int e^{-aL}\,d\Gamma_p[H,H]\ge0 .                      \tag{4}
$$
在当前图只给 $Y$ 轴加负二次势 $-a v_R Y^2/2$，对[单轴删圈](../twoplane/tilt.md#历史的正核)取平均。因 $H$ 每一项只含一枚 $Y$，另外全部为 $X$，$Y$ 两端只能互连。故上述式子等于删圈后物理 $H^2$ 期望的平均，即非负。$H$ 的确定性系数包括 $I_\epsilon$ 不作任何变动，只有所插自旋始终带实际半径。

归纳证明每个 $n$ 及任意 $\mathbf r,F$ 有
$$
                       a_{\mathbf r,F;n}\longrightarrow0 .          \tag{5}
$$
假设小于 $n$ 各阶已证，$n=0$ 时为空假设。由 (4) 和指数的有限 Taylor 余项，对每个固定 $a>0$，
$$
     0\le\sum_{k=0}^n\frac{(-a)^k}{k!}\,a_{\mathbf r,F;k}
                           + C_{\mathbf r,n}a^{n+1}
$$
在极限上成立。准确地说，最后一项可在有限图用绝对积分的下一阶乘 $a^{n+1}/(n+1)!$，再用上一节的界。先取两重下极限，再送 $a\downarrow0$，有
$$
                      \liminf (-1)^n a_{\mathbf r,F;n}\ge0 .       \tag{6}
$$

固定任一偶数 $m\ge0$。在[接近平方 (2)](fuse.md#磁窗的接近)读 $\langle H^2 D(v)^n D'(v)^m\rangle$ 的 (3) 展开。

* 凡有 $D'$ 落在 $X$ 臂上，绝对值积分由上一节趋零。
* $Y$ 臂上所取次数若小于 $n$，用 (5) 的低阶归纳，不论同一圈上两种标记的混合次数及系数符号如何。
* 余下恰有 $n$ 个 $D$ 都在 $Y$ 路上，全部 $m$ 枚 $D'$ 在圈上。每个圈长度为偶数，系数严格正。每个偶列表 $\mathbf r$、$\sum r_i=m$ 的 $a_{\mathbf r,1;n}$ 都以正系数出现，包括 $m=0$ 的空表。

所以最后这组有限和趋零。由 (6) 所有这些量渐近同号，故逐项趋零。以 $F$ 和 $1-F$ 在 (6) 分别使用，得到对每个偶列表、任意所述权的 (5)。对有奇次的表，用
$$
           \ell^{r_i}=
                 \frac{\ell}{1+\ell^2}\big(\ell^{r_i-1}+\ell^{r_i+1}\big)
$$
逐项化为带有界权的偶列表。这样完成归纳并证明 (1)。

## 一端换成普通磁窗

令 $g$ 为任意固定光滑实窗。以 $H+zY(g)$ 代 $H$，$z$ 实，(4) 仍成立。对空圈表，$(H,H)$ 读数的 $n$ 阶 Taylor 截断因 (1) 而消失，故对每个固定 $a>0$，其上极限至多 $C_n a^{n+1}$。$(Y(g),Y(g))$ 项的绝对值至多固定常数。由整个平方对 $z$ 的判别式，混合项的上极限至多 $C_n a^{(n+1)/2}$。取 $n$ 足够大，逐个低阶 Taylor 系数比较即得
$$
           \int L^k\,d\Gamma_1[H,Y(g)]\longrightarrow0
                                                     \qquad(k\ge0).
                                                                    \tag{7}
$$
这里对混合项的绝对矩上界可把 $H$ 换成 $A+B$，$g$ 换成光滑非负上包络，在 (3) 只取 $D$ 的固定幂求得。更一般地，同样的判别式在 $\int_{\mathbf r,F}$ 后使用，给出带任意指定圈权的 (7)。

写回原桥，(7) 在不另加圈时为
$$
     \lim_{\epsilon\downarrow0}\limsup_R
       \left|
          \frac{1}{I_\epsilon}\sum_x\frac{h(x/R)}{m_R}
            \int d\mu_{g,\kappa_{\epsilon,x/R}}
                   \int_{I_s=x} T_{<s}(v_R)^k\,ds
                -\alpha\int T(v_R)^k\,d\mu_{gh}
       \right|=0 .                                                  \tag{8}
$$
真实路径中 $s$ 用未定标的实际时间，$I_s$ 为格点。因切点的一侧是 $X$ 另一侧是 $Y$，实际时间拆成两份且各自保留原半径因子，系数见[矩阵切口](../tensor/cut.md#原格点恒等式)。这给出一枚切点旁边的缩近补偿，在其以前可以保留任意固定次全程时间标记。这里尚未把任一给定宏观 $X$ 端的后臂换成它和当前切点之间的原图普通二点。
