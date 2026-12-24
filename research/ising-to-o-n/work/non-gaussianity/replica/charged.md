# 带荷双图上的任意阶切口与跨块比较

**研究推导，待复核。** 在任意有限零场铁磁 XY 图上，平方半径 $a_i>0$，允许不均匀。采用[双图的带荷链](../../infrared/occupation.md#路径和终点读数)。本页时钟专指该链，区别于[单份普通桥](../traceaxis/active.md#普通链的绝对时间)。两者普通总质量相同，一访不同。

## 状态和有序切口

沿用所引页的 $t_i,r_i=\sqrt{t_i},F_q(t)$，初始 $t=a$。位置 $s$ 的路径局部时间以速率一扣掉 $t_s$。每个到邻点 $s'$ 的跳有两种，一种保留整数荷 $q$，另一种变成 $q+s-s'$，各付 $J_{ss'}/2$。在终点 $j$ 的剩余质量为 $F_q^2$。用 $Z=F_0(a)$，所有整条路径乘 $Z^{-2}$。记从 $i$ 到 $j$、初始 $q=0$ 的测度为 $\nu_{ij}$，$T_x$ 为在 $x$ 的总局部时间。$G_{ij}=\langle z_i\bar z_j\rangle$，$z_i=\sqrt{a_i}e^{\mathrm i\theta_i}$。总质量为 $G_{ij}$。

记 $\mathcal D$ 为该页的微分减两种跳步。对整数表 $A,B$ 各有总和一、零，并令 $u$ 为非负重数表。写
$$
      L(s)=r_s\prod_x r_x^{u_x}\,F_{q+s-A}F_{q+B}.
$$
对第一份配分取减荷微分，第二份取加荷微分，得
$$
              \mathcal D L(s)=
                          \frac{u_s+A_s+B_s}{2t_s}\,L(s).          \tag{1}
$$
这里 $u_s$ 也可取负数，只要先截断到所有 $t_x$ 有正下界。特别对任一固定零总和整数表 $p$，
$$
                   M_p(q,t)=\prod_x r_x^{-p_x} F_{q+p}/F_q
$$
在给定终点的链条件概率下是终止前的非负局部鞅。在 $\mathcal D$ 对 $P_j=r_s r_jF_{q+s-j}F_q$ 的等式中将 $P_j$ 乘 $M_p$，右边恰好是原终止项乘 $M_p$，由 (1) 即得。停在半径门槛和步数截断以前可用路径积分直接验证鞅式，放开后保留非负超鞅上界。图不连通时只在所用配分非零的状态读。

对 $x_1,\ldots,x_m$，从 $(A,B)=(j,0)$ 开始，按 $x_m,\ldots,x_1$ 的逆序每次作
$$
                          (A,B)\longleftarrow(x-B,\ x-A).
$$
令 $u=j+2\sum_l x_l$，这里位置表示其格点指示表。则
$$
 \boxed{\quad
     \int d\nu_{ij}\int_{\tau_1<\cdots<\tau_m}
                           \prod_l d\tau_l(x_l)
       \le 2^{-m}
          \frac{\sqrt{a_i}\prod_x a_x^{u_x/2}}{Z^2}
                              F_{i-A}(a) F_B(a) .
      \quad}                                                        \tag{2}
$$
其中 $d\tau(x)=\mathbf1_{\{I_\tau=x\}}d\tau$。为证，从末端退一步，原来给定一串更短的切口，以相应 $L$ 作为未归一后缀上界，先省略 $2^{-m}$。往前再添一枚 $x$，同时 $u$ 加 $2x$。在 $s=x$ 处新 $L$ 等于旧 $L$ 乘 $t_x$，两份配分恰好互换。新 $u+A+B$ 在 $x$ 处至少为四，其余处非负。确实从 $A+B=j$ 开始，每步变为 $2x-A-B$，新加入的标记贡献二，先前的标记顺次交替，终点贡献正一或负一；额外的 $u$ 覆盖所有负号。这允许标记重合。故新 $L$ 的 $\mathcal D$ 在 $s=x$ 处至少为两倍旧 $L$，其余非负。对当前点耗时积分、迭代即得 (2)。在 $m=1$ 时所有其它项为零，成立等式。

## 一访和二访

对任意非负端窗 $w,f$ 和非负函数 $v$，写 $D_v$ 为其对角阵，$T(v)=\sum_x v_x T_x$。有
$$
 \boxed{\begin{aligned}
        \int T(v)\,d\nu_{w f}&=\tfrac12 w^\top G D_v G f,\\
        \int T(v)^2\,d\nu_{w f}
               &\le\tfrac12\left[
                    w^\top G D_v G D_v G f
                    + G(w,f)\operatorname{Tr}(D_v G D_v G)\right].
 \end{aligned}}                                                     \tag{3}
$$
第二式中先到 $x$、再到 $y$ 的项按 (2) 至多
$$
                    \tfrac14 G_{xy}
                         \langle z_w z_y\bar z_x\bar z_f\rangle.
$$
由[终点 Gram 式 (3)](../../infrared/occupation.md#路径和终点读数)或普通四腿上界，得到 (3)。这同时给一份带场换端估计。令 $\nu_{wf}[v]=\int e^{-T(v)}d\nu_{wf}$，则
$$
      0\le\nu_{wf}[v]-G(w,f)+\tfrac12 w^\top G D_vG f
           \le\tfrac14\left[w^\top G D_v G D_v Gf
                              +G(w,f)\operatorname{Tr}(D_vG D_v G)\right].
                                                                    \tag{4}
$$
只用 $0\le e^{-t}-1+t\le t^2/2$。这里允许 $G(w,f)$ 很小，是否为相对估计取决于第一项。

## 修去少量位置后，任意弱端同时成立

设 $D,E$ 为两组格点，大小各至多 $n$，写 $C=D\cup E$。假设某个 $X>0$ 满足
$$
      \sum_{x\in D,y\in E}G_{xy}\ge c n X,\qquad
               \sum_{x,y\in C}G_{xy}^2\le K X^2
                                                                    \tag{5}
$$
对固定 $c,K>0$。则存在只由 $G,D,E$ 决定的子集 $D',E'$，各自大小 $\gtrsim_{c,K} n$，对所有非负 $w$ 及 $h_A=G(w,\mathbf1_A)$，
$$
  \boxed{\quad
       h_{D'}\asymp h_{E'},\qquad
       \nu_{w,\mathbf1_{D'}}\{c_1 X\le T_{E'}\le C_1 X\}
                                                  \ge c_1 h_{D'} .
        \quad}                                                     \tag{6}
$$
也可互换两组。若取 $v=\lambda\mathbf1_{E'}/X$，由 (4) 当 $\lambda$ 充分小时
$$
         c_2\lambda h_{D'}
                \le h_{D'}-\nu_{w,\mathbf1_{D'}}[v]
                \le C_2\lambda h_{D'} .                             \tag{7}
$$

先同时去掉 $C$ 内总行和超过 $A X$ 的点。由 Cauchy，所有行和的平方和至多 $2n K X^2$，故这步损失的跨项至多 $4n K X/A$。再从两组交替移除对另一组的剩余行和低于 $c X/8$ 的点，直到不能再移。此步损失至多 $cnX/4$。取 $A$ 充分大，保留至少 $cnX/2$ 的跨项，因单点至多贡献 $A X$，两组大小都有所需下界。

把 (3) 用于 $f=\mathbf1_{D'}$，$v=\mathbf1_{E'}$。两个跨行上、下界及内部行和上界给
$$
      \int T_{E'}\,d\nu_{w f}\asymp X h_{E'},\qquad
      \int T_{E'}^2\,d\nu_{w f}\lesssim X^2(h_{E'}+h_{D'}).
$$
由 Cauchy，$h_{E'}^2\lesssim h_{D'}(h_{E'}+h_{D'})$。反向同理，得首式。截去过小和过大的时间便有第二式，再由 (4) 得 (7)。这里没有用平移不变性或某一类边界条件。

若终端为 $G$ 在 $D$ 上的非负首特征向量 $f$，延零，首特征值 $X>0$，取 $v=\mathbf1_D$，则 (3) 给
$$
          \int T_D\,d\nu_{w f}=\tfrac12 X G(w,f),\qquad
          \int T_D^2\,d\nu_{w f}
             \le\tfrac12 (X^2+\operatorname{Tr}G_D^2)G(w,f).
$$
此处 $G_D$ 表子矩阵。因而只要 $G_D$ 的平方迹由首特征值平方控制，自身的一访和二访已有统一的相对估计。问题是带荷双图的后缀保留了整份 $q$，当前图单份 XY 的删圈核不能直接用于它。
