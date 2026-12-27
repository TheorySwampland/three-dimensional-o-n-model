# 用远处的一份有界读数提取固定球谱

**研究推导，待复核。** 取三维自由 XY 的任一伸缩不动磁聚点，在[完整物理共形群](../fixed/group.md)上记 $M_r$ 为半径 $r$ 的水平盘发展代数，$D_{\rm p}$ 为径向能量，$E_L$ 为其 $[0,L]$ 谱投影。以下比较只在一只固定外包内作，可先将它放进单位盘。所有固定能带的常数对这些聚点统一。

## 补片相对熵的对称估计

令 $\Omega$ 为真空，$\Delta$ 为 $M_1$ 的模算子，$Y=Y^*\in M_1'$，$\omega(Y)=0$。对实数 $|s|\|Y\|<1$，写
$$
       \omega_s(X)=\omega((1+sY)X)\quad(X\in M_1).
$$
则
$$
    \boxed{\qquad D(\omega_s|_{M_1}\Vert\omega|_{M_1})
                               \le s^2\|\Delta^{-1/4}Y\Omega\|^2 .
           \qquad}                                                  \tag{1}
$$
右端是对易侧的四分之一次幂读数。它在选择低能量时能抵消外部读数的放大。

取任一保幺完全正矩阵试验 $\Phi$，输出原态 $p$ 和扰动态 $p+sb$。先限制于 $p$ 的支撑，因真空分离及 Schwarz，核投影的像为零，两种状态仍为原来的读数。写 $\Delta_p$ 为矩阵标准表示的模算子。映射
$$
              V(Z\sqrt p)=\Phi(Z)\Omega
$$
是收缩，且 $\|\Delta^{1/2}V u\|\le\|\Delta_p^{1/2}u\|$，由 $Z,Z^*$ 两次 Schwarz 即得。故 $\|\Delta^{1/4}V u\|\le\|\Delta_p^{1/4}u\|$。可对 $\Delta^z V\Delta_p^{-z}$ 先在左边乘紧正谱段的正交投影，在 $0\le\Re z\le1/2$ 上用三线式，再放开谱段。于是
$$
     |\operatorname{Tr} b Z|
             \le\|\Delta^{-1/4}Y\Omega\|
                    \,\|p^{1/4}Zp^{1/4}\|_2 .
$$
取二范对偶，得到 $\|p^{-1/4}bp^{-1/4}\|_2\le\|\Delta^{-1/4}Y\Omega\|$。

为说明端点常数，取 $p_u=p+us b$，$0\le u<1$。相对熵关于 $u$ 的二阶导为
$$
          s^2\int_0^\infty
                 \operatorname{Tr}\big[b(p_u+t)^{-1}
                                        b(p_u+t)^{-1}\big]dt .
$$
由 $p_u\ge(1-u)p$，上盖为在 $u=0$ 时的二阶导除以 $1-u$。事实上对 $0\le R\le R_0$，有
$\|R^{1/2}bR^{1/2}\|_2\le\|R_0^{1/2}bR_0^{1/2}\|_2$，再换元即可。在 $p$ 的本征基中用
$(\log x-\log y)/(x-y)\le1/\sqrt{xy}$，得零点二阶导至多 $s^2\|p^{-1/4}bp^{-1/4}\|_2^2$。零点值和一次导为零，按 $1-u$ 权积分后即得 (1) 在全部有限输出上的版本。最后按[固定表上的相对熵逼近](effect.md#同时实现有限张状态表)取上确界。

特别对 $T=DAB\subset M_1$，有 $\delta=\delta_D(A:B)<\infty$ 时，[一阶泛函 (2)](effect.md#共同补片上的一阶泛函)满足
$$
       |g(Y)|\le 2\sqrt\delta\|\Delta^{-1/4}Y\Omega\|
                                       +\delta\|Y\| .                \tag{2}
$$
这是对 $\delta/|s|+|s|\|\Delta^{-1/4}Y\Omega\|^2$ 在允许范围内优化。等号处可按极限取值。只有末项还要用算子范数。

## 远端低能表

置 $J(X)=\Delta^{1/4}X\Omega$，$J'(Y)=\Delta^{-1/4}Y\Omega$。这些记号也用于相应的向量。对 $X=X^*\in M_1$ 有 $\|J(X)\|\le\|X\Omega\|$，由 Tomita 两端及谱 Cauchy 即得。因此 $J$ 在自伴真空向量的实闭包上连续，对补片同理。两者在其各自实闭包上的值都由模共轭 $\mathfrak j$ 固定。

给 $\xi$ 为 $E_l$ 中 $\mathfrak j$ 不动的单位向量，$\xi\perp\Omega$。给 $L>l,\ R\ge2$，存在 $Y=Y^*\in M_R'$，$\omega(Y)=0$，且
$$
       \boxed{\begin{aligned}
          E_L J'(Y)&=\xi,\qquad
          \|Y\|\le C_L R^l,\\
          \|J'(Y)-\xi\|&\le C_L R^{l-L},
                         \qquad C_L\le e^{C(1+L)^2}.
        \end{aligned}}                                              \tag{3}
$$
确实[盘读数的伸缩 (5)](../copy/frame.md#较小的盘)在实闭包上为 $J(S_{-u}X S_u)=e^{-uD_{\rm p}}J(X)$，$u\ge0$，$S_u$ 将长度乘 $e^u$。$\mathfrak j J(X)=J(X^*)$，故由 $J$ 像的稠密性，$\mathfrak j$ 同 $e^{-uD_{\rm p}}$ 及 $E_L$ 对易。由[低能带的满球 (1)](../copy/frame.md#结论)，对易侧的 $E_L J'$ 也有同一上盖的右逆。只须把原读数经 $\mathfrak j$ 共轭，$J'(\mathfrak j X\mathfrak j)=\mathfrak j J(X)$。给定 $\mathfrak j$ 实向量时可以在算子上取自伴部分。

对 $\xi$ 先读 $R^{D_{\rm p}}\xi$，得 $Y_0\in M_1'$，$\|Y_0\|\le C_L R^l$，$E_L J'(Y_0)=R^{D_{\rm p}}\xi$。置 $Y=S_{\log R}Y_0 S_{-\log R}$。对 $X\in M_1$，
$$
    \langle J'(Y),J(X)\rangle
        =\langle Y\Omega,X\Omega\rangle
        =\langle J'(Y_0),R^{-D_{\rm p}}J(X)\rangle ,
$$
故 $J'(Y)=R^{-D_{\rm p}}J'(Y_0)$。高带受 $R^{-L}$ 控制，给 (3)。这里选择的是 $Y$ 在**单位盘对易侧**的能带权重，$Y$ 的实际支撑已移到更远处。

## 一项开口误差的传递

设 $F_s$ 为中心化的自伴真空向量实闭包中的向量，全部支在 $M_1$ 中。对 $s\downarrow0$，若
$$
     \|F_s\|\le A s^{-p},\qquad
     |\langle Y\Omega,F_s\rangle|
       \le A\big(\sqrt{\eta_s}\|J'(Y)\|+\eta_s\|Y\|\big)
                          \quad (Y=Y^*\in M_1',\ \omega(Y)=0)
$$
则任给固定 $l$ 和 $L>l$，
$$
       \|E_l J(F_s)\|
          \le C A\sqrt{\eta_s}
             + C_L A\big[(s^{-p}+\sqrt{\eta_s})R^{l-L}
                                               +\eta_s R^l\big]       \tag{4}
$$
对 $R\ge2$ 成立。用 $E_l J(F_s)$ 的单位方向取 (3) 中的 $\xi$，将真实配对写成 $\langle J'(Y),J(F_s)\rangle$ 即可。特别当 $\eta_s\le C s^\beta$，$\beta>0$，有
$$
                       \boxed{\quad
                        \|E_l J(F_s)\|\lesssim_{l,\beta,p,A}
                                                     s^{\beta/2}.
                            \quad}                                   \tag{5}
$$
取 $R=s^{-b}$，$b>0,\ bl<\beta/2$，再取固定 $L$ 使 $b(L-l)>p+\beta/2$。幂次没有再作折扣。若 $\eta_s\le1$，也可令 $z=1+\log(1/s)$，$L=l+z^{1/3}$，$\log R=C_p z^{2/3}$。由 (4)，$C_p$ 取得充分大，得到
$$
      \|E_l J(F_s)\|\lesssim_{l,p,A}
                \sqrt{\eta_s}+\eta_s e^{C_{l,p} z^{2/3}}+s .
                                                                    \tag{6}
$$

## 在真实有隙条件信息上的量词

对[开缝的四个正距量](cut.md#所用的普通读数)，固定有正间隔的 $A,B$ 与切口，令 $W_s$ 为删去的中间缝，$M_s=D\setminus W_s$，$G_s$ 是相应四个[物理一阶向量](score.md)的有号和。各端均留在单位盘紧内，普通互信息两侧之间的间隙至少为 $c s$。对 $0<t\le s$，有
$$
  |\langle Y\Omega,G_s-G_t\rangle|
       \le C\big(\sqrt{\eta_s+\eta_t}\|J'(Y)\|
                                   +(\eta_s+\eta_t)\|Y\|\big),\qquad
          \eta_s=\delta_{M_s}(AB:W_s).                             \tag{7}
$$
确实对真空及任一共同补片扰动态，按[去缝后的四项公式 (4)](conditional.md#有隙条件信息)读 $M_s$ 的条件信息。扰动态仍受真空固定倍支配，四个正距项有限；同一证明只用有限测量的共同逼近及链式，故仍成立。对 $\sqrt{1+uY}\Omega$ 在 $u=0$ 求导，由[真实响应 (5)](score.md#一阶响应和空间平均)得到 $\operatorname{Re}\langle Y\Omega,G_s\rangle$，配对本为实数。另一面，$M_s$ 及 $D$ 下的条件信息之差按两种次序添加 $W_s$，写成
$$
       \delta_{M_s}(A:W_s)-\delta_{M_s B}(A:W_s).
$$
两项的真空值都不超过 $\eta_s$，第二项用对 $AB$ 的条件链式。这两份的一阶读数用 (2)，相减即得 (7)。

若有 $\eta_s\lesssim s^\beta$，则 $G_s-G_t$ 在 $s/2\le t\le s$ 上满足 (5)，因为[产品上盖 (5)](first.md#正离物理片给出统一产品上盖)和[一阶范数 (1)](score.md#同一线性读数)给出的粗上界为 $C_p s^{-p}$，任一固定 $p>2$ 即可。二进求和后 $E_l J(G_s)$ 便有极限，余项 $O(s^{\beta/2})$。两个切口选取所得值相同，因为各自同未开缝的条件信息比较，(7) 仍适用。由 (6) 还可用足够快的 $\exp[-c(\log(1/s))^{2/3}]$ 上盖，要求 $c$ 大于该式增长常数。这里只需**真空的缝费用**，不再要求外部试验后逐态的上盖。[原格开缝](cut.md#端点在曲边内部)当前给出的定性趋零单独不足以推出这项速率。
